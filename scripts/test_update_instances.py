"""Tests for scripts/update_instances (run with: python -m unittest discover -s scripts -p 'test_*.py')."""

import csv
import json
import shutil
import sys
import tempfile
import threading
import unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).with_name("update_instances")))

import common  # noqa: E402
import designations  # noqa: E402
import status  # noqa: E402
import update_instances  # noqa: E402
import yaml_format  # noqa: E402

NOW = datetime(2026, 12, 14, 2, 0, tzinfo=timezone.utc)
RELEASES_PAYLOAD = [
    {"tag_name": "v25.0.0", "published_at": "2025-06-01T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v25.0.4", "published_at": "2025-10-01T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v25.1.0", "published_at": "2025-12-15T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v26.0.0", "published_at": "2026-06-20T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v26.1.0", "published_at": "2026-11-01T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v27.0.0rc1", "published_at": "2026-12-01T00:00:00Z", "draft": False, "prerelease": True},
]


class YamlFormatTests(unittest.TestCase):
    def test_layout_matches_existing_domains_files(self):
        text = (
            "domains:\n"
            "    - platform_url: https://usegalaxy.eu\n"
            "      ip: 132.230.103.37\n"
            "      release:\n"
            '          version_major: "25.0"\n'
            "          version_minor: 4.dev0\n"
            "      location:\n"
            '          region_code: "ON"\n'
            '          postal: "79104"\n'
            "          latitude: 48.0089\n"
            "      response:\n"
            '          time: "2025-11-25T21:23:08Z"\n'
            "          status_code: 200\n"
            "          reason: OK\n"
        )
        self.assertEqual(yaml_format.dumps(yaml.safe_load(text)), text)

    def test_round_trip_keeps_data(self):
        data = {"tools": [{"name": "Step 8: x", "version": "1.0", "link": None, "description": ""}]}
        self.assertEqual(yaml.safe_load(yaml_format.dumps(data)), data)


class StatusTests(unittest.TestCase):
    def run_requests(self, results, start=NOW, previous=None):
        doc = previous
        for day, ok in enumerate(results):
            doc = status.update_status(
                doc,
                now=start + timedelta(days=day),
                platform_url="https://galaxy.example",
                request_ok=ok,
                request={"ok": ok, "error": None if ok else "Timeout after 30s"},
                step_results={"version": {"ok": ok, "error": None if ok else "Timeout after 30s"}},
                counts={"tools": 10 if ok else None, "genomes": None},
                current_release=True if ok else None,
            )
        return doc

    def test_single_failure_does_not_change_public_icon_to_down(self):
        doc = self.run_requests([True, False])
        self.assertEqual(doc["public"]["status"], "checking")
        self.assertEqual(doc["consecutive_failures"], 1)
        self.assertEqual(doc["counts"]["tools"], 10)  # last good count kept

    def test_down_only_after_three_failures_and_grace_period(self):
        doc = self.run_requests([True, False, False, False])
        self.assertEqual(doc["observed"]["status"], "down")
        self.assertEqual(doc["public"]["status"], "checking")
        doc = self.run_requests([True] + [False] * 9)  # 3rd failure on day 3, +7 days = day 10
        self.assertEqual(doc["public"]["status"], "checking")
        doc = self.run_requests([True] + [False] * 10)
        self.assertEqual(doc["public"]["status"], "down")
        self.assertEqual(doc["transitions"][0]["to"], "down")

    def test_recovery_is_immediate_and_logged(self):
        doc = self.run_requests([True] + [False] * 10 + [True])
        self.assertEqual(doc["public"]["status"], "up")
        self.assertEqual(doc["consecutive_failures"], 0)
        self.assertEqual(doc["transitions"][0], {"time": status.iso(NOW + timedelta(days=11)), "from": "down", "to": "up"})
        self.assertEqual(len(doc["failures"]), 10)
        self.assertEqual(doc["failures"][0]["error"], "Timeout after 30s")

    def test_dispute_block_is_preserved(self):
        doc = self.run_requests([True])
        doc["dispute"] = {"issue": "https://github.com/galaxyproject/galaxy-hub/issues/1"}
        doc = self.run_requests([False], start=NOW + timedelta(days=1), previous=doc)
        self.assertEqual(doc["dispute"]["issue"], "https://github.com/galaxyproject/galaxy-hub/issues/1")

    def test_failure_log_is_capped(self):
        doc = self.run_requests([False] * (status.MAX_FAILURES_KEPT + 5))
        self.assertEqual(len(doc["failures"]), status.MAX_FAILURES_KEPT)


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.releases = common.releases_from_api_payload(RELEASES_PAYLOAD)

    def test_prereleases_skipped_and_first_date_used(self):
        self.assertEqual([r.label for r in self.releases], ["25.0", "25.1", "26.0", "26.1"])
        self.assertEqual(self.releases[0].published.month, 6)

    def test_current_rules(self):
        self.assertTrue(common.evaluate_release("26.1", self.releases, NOW).current)
        self.assertTrue(common.evaluate_release("26.0", self.releases, NOW).current)  # 26.1 is 43 days old
        lagging = common.evaluate_release("25.0", self.releases, NOW)
        self.assertFalse(lagging.current)
        self.assertEqual(lagging.releases_behind, 3)
        self.assertTrue(common.evaluate_release("27.0", self.releases, NOW).current)  # dev build ahead
        self.assertIsNone(common.evaluate_release(None, self.releases, NOW).current)
        self.assertIsNone(common.evaluate_release("26.0", [], NOW).current)


class DesignationTests(unittest.TestCase):
    def test_longest_path_wins_and_boundaries_respected(self):
        rows = [
            designations.Designation("ab-openlab.csir.res.in", "1", "3", ""),
            designations.Designation("ab-openlab.csir.res.in/frog", "0", "3", ""),
        ]
        self.assertEqual(designations.match_designation(rows, ["http://ab-openlab.csir.res.in/frog/"]).url, "ab-openlab.csir.res.in/frog")
        self.assertEqual(designations.match_designation(rows, ["http://ab-openlab.csir.res.in/frogger"]).url, "ab-openlab.csir.res.in")
        self.assertTrue(designations.is_operative(None))


class FakeGalaxy(BaseHTTPRequestHandler):
    up = True

    def do_GET(self):  # noqa: N802
        if not FakeGalaxy.up:
            self.send_response(503)
            self.end_headers()
            return
        payloads = {
            "/api/version": {"version_major": "25.0", "version_minor": "4.dev0"},
            "/api/tools": [
                {"model_class": "ToolSection", "elems": [{"name": "FastQC", "version": "0.73", "link": "/tool_runner?tool_id=fastqc", "description": "QC"}]},
                {"model_class": "Tool", "name": "Upload File", "version": "1.1.7", "link": "/upload", "description": ""},
            ],
            "/api/genomes": [["Human (hg38)", "hg38"], ["unspecified (?)", "?"]],
        }
        body = json.dumps(payloads.get(self.path, {})).encode()
        self.send_response(200 if self.path in payloads else 404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


class EndToEndTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), FakeGalaxy)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def setUp(self):
        FakeGalaxy.up = True
        self.tmp = Path(tempfile.mkdtemp())
        use = self.tmp / "content" / "use"
        for slug, group in [("fake-instance", "public-server"), ("fake-container", "container")]:
            (use / slug).mkdir(parents=True)
            (use / slug / "index.md").write_text(
                f'---\ntitle: "{slug}"\nplatforms:\n  - platform_group: "{group}"\n    platform_url: "{self.url}"\n'
                '    platform_location: DE\ncontacts:\n  - name: "Should Never Appear"\n    email: "nobody@example.org"\n---\n'
            )
        (self.tmp / "content" / "usegalaxy").mkdir(parents=True)
        (self.tmp / "content" / "usegalaxy" / "designations.csv").write_text("Operative,Tier,URL,Referenced_Directory\n1,2,127.0.0.1,\n")
        self.releases_file = self.tmp / "releases.json"
        self.releases_file.write_text(json.dumps(RELEASES_PAYLOAD))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def update(self, *extra, now="2026-12-14T02:00:00Z"):
        return update_instances.main([
            "--galaxy-hub-path", str(self.tmp), "--releases-file", str(self.releases_file),
            "--now", now, "--workers", "2", "--timeout", "5", *extra,
        ])  # fmt: skip

    def test_update_writes_same_structures_plus_status(self):
        designations_path = self.tmp / "content" / "usegalaxy" / "designations.csv"
        designations_before = designations_path.read_bytes()
        report = self.tmp / "report"
        self.assertEqual(self.update("--report-dir", str(report)), 0)
        instance = self.tmp / "content" / "use" / "fake-instance"
        tools = yaml.safe_load((instance / "tools.yml").read_text())
        self.assertEqual(list(tools["tools"][0].keys()), ["name", "version", "link", "description"])
        refs = yaml.safe_load((instance / "references.yml").read_text())
        self.assertEqual(refs, {"references": [{"type": "genomes", "items": [{"name": "Human (hg38)"}]}]})
        domain = yaml.safe_load((instance / "domains.yml").read_text())["domains"][0]
        self.assertEqual(list(domain.keys()), ["platform_url", "ip", "release", "response"])
        self.assertEqual(domain["release"], {"version_major": "25.0", "version_minor": "4.dev0"})
        self.assertEqual(domain["response"]["status_code"], 200)
        state = yaml.safe_load((instance / "status.yml").read_text())
        self.assertEqual(state["public"]["status"], "up")
        self.assertEqual(state["last_success"], "2026-12-14T02:00:00Z")
        self.assertTrue(state["last_request"]["ok"])
        self.assertFalse(state["current_release"])  # 25.0 is 3 releases behind 26.1

        # The container answers the fake API too, so it is treated as a Galaxy instance.
        self.assertTrue((self.tmp / "content" / "use" / "fake-container" / "status.yml").exists())

        # designations.csv is never modified, and no contact data reaches any output
        self.assertEqual(designations_path.read_bytes(), designations_before)
        written = "".join(p.read_text() for p in (self.tmp / "content" / "use").glob("*/*.yml"))
        written += "".join(p.read_text() for p in report.glob("*"))
        self.assertNotIn("Should Never Appear", written)
        self.assertNotIn("nobody@example.org", written)
        report_json = json.loads((report / "update-report.json").read_text())
        self.assertEqual(report_json["run"]["requests_ok"], 2)

    def test_failed_instance_keeps_last_good_data_and_logs_failure(self):
        self.update()
        instance = self.tmp / "content" / "use" / "fake-instance"
        before = {name: (instance / name).read_text() for name in ("tools.yml", "references.yml", "domains.yml")}
        FakeGalaxy.up = False
        report = self.tmp / "report"
        for day in (15, 16, 17):
            self.assertEqual(self.update("--report-dir", str(report), now=f"2026-12-{day}T02:00:00Z"), 0)
        for name, text in before.items():
            self.assertEqual((instance / name).read_text(), text, name)
        state = yaml.safe_load((instance / "status.yml").read_text())
        self.assertEqual(state["consecutive_failures"], 3)
        self.assertEqual(state["observed"]["status"], "down")
        self.assertEqual(state["public"]["status"], "checking")
        self.assertEqual(len(state["failures"]), 3)
        self.assertTrue(state["failures"][0]["error"].startswith("HTTP 503"))
        with (report / "update-failures.csv").open() as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 2)  # last night: 2 instances failed
        self.assertEqual(rows[0]["time_utc"], "2026-12-17T02:00:00Z")

    def test_inactive_instances_are_skipped_by_default(self):
        (self.tmp / "content" / "usegalaxy" / "designations.csv").write_text("Operative,Tier,URL,Referenced_Directory\n0,2,127.0.0.1,\n")
        self.update()
        self.assertFalse((self.tmp / "content" / "use" / "fake-instance" / "status.yml").exists())

if __name__ == "__main__":
    unittest.main()
