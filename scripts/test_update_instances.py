"""Tests for scripts/update_instances (run with: python -m unittest discover -s scripts -p 'test_*.py')."""

import csv
import json
import shutil
import sys
import tempfile
import threading
import time
import unittest
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

import yaml

sys.path.insert(0, str(Path(__file__).with_name("update_instances")))

import api_requests  # noqa: E402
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
    {"tag_name": "v26.1.2", "published_at": "2026-12-01T00:00:00Z", "draft": False, "prerelease": False},
    {"tag_name": "v27.0.0rc1", "published_at": "2026-12-01T00:00:00Z", "draft": False, "prerelease": True},
    {"tag_name": "v27.0.0rc2", "published_at": "2026-12-02T00:00:00Z", "draft": False, "prerelease": False},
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

    def test_reference_outage_preserves_previous_current_release_flag(self):
        doc = self.run_requests([True])
        doc = status.update_status(
            doc, now=NOW + timedelta(days=1), platform_url="https://galaxy.example",
            request_ok=True, request={"ok": True}, step_results={"version": {"ok": True}},
            counts={"tools": None, "genomes": None}, current_release=None,
        )
        self.assertTrue(doc["current_release"])


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.releases = common.releases_from_api_payload(RELEASES_PAYLOAD)

    def test_only_published_stable_tags_count_and_latest_is_highest_version(self):
        self.assertEqual([r.label for r in self.releases],
                         ["v25.0.0", "v25.0.4", "v25.1.0", "v26.0.0", "v26.1.0", "v26.1.2"])
        newer = {"tag_name": "v26.2.0", "published_at": None, "draft": False, "prerelease": False}
        self.assertEqual(common.releases_from_api_payload([newer]), [])
        older_published_later = {"tag_name": "v25.0.5", "published_at": "2026-12-14T00:00:00Z", "draft": False, "prerelease": False}
        self.assertEqual(common.releases_from_api_payload([*RELEASES_PAYLOAD, older_published_later])[-1].label, "v26.1.2")

    def test_current_rules(self):
        self.assertTrue(common.evaluate_release("26.1", self.releases).current)
        self.assertEqual(common.evaluate_release("26.1", self.releases).latest, "v26.1.2")
        self.assertFalse(common.evaluate_release("26.0", self.releases).current)
        self.assertFalse(common.evaluate_release("27.0", self.releases).current)  # preview line ahead
        self.assertIsNone(common.evaluate_release("26.1rc1", self.releases).current)
        self.assertIsNone(common.evaluate_release(None, self.releases).current)
        self.assertIsNone(common.evaluate_release("26.1", []).current)


class VersionResponseTests(unittest.TestCase):
    def test_http_404_is_a_failed_check(self):
        with patch.object(api_requests, "fetch_json", return_value=common.FetchResult(False, status_code=404, error="HTTP 404")):
            result = api_requests.fetch_version(None, "https://example.org", 5)
        self.assertFalse(result.ok)
        self.assertEqual(result.status_code, 404)

    def test_missing_or_invalid_version_is_a_failed_check(self):
        for data in ({"version_major": "undefined"}, {"version_major": "26.1", "version_minor": "undefined"},
                     {"version_major": "26.1rc1"}, {}, None):
            with self.subTest(data=data), patch.object(api_requests, "fetch_json", return_value=common.FetchResult(True, data=data)):
                result = api_requests.fetch_version(None, "https://example.org", 5)
                self.assertFalse(result.ok)
                self.assertIsNone(result.data)

    def test_valid_release_and_preview_versions_are_accepted(self):
        for minor in ("2", "2.dev0", "rc1", None):
            with self.subTest(minor=minor), patch.object(api_requests, "fetch_json", return_value=common.FetchResult(True, data={"version_major": "26.1", "version_minor": minor})):
                self.assertTrue(api_requests.fetch_version(None, "https://example.org", 5).ok)


class DesignationTests(unittest.TestCase):
    def test_longest_path_wins_and_boundaries_respected(self):
        rows = [
            designations.Designation("ab-openlab.csir.res.in", "1", "3", ""),
            designations.Designation("ab-openlab.csir.res.in/frog", "0", "3", ""),
        ]
        self.assertEqual(designations.match_designation(rows, ["http://ab-openlab.csir.res.in/frog/"]).url, "ab-openlab.csir.res.in/frog")
        self.assertEqual(designations.match_designation(rows, ["http://ab-openlab.csir.res.in/frogger"]).url, "ab-openlab.csir.res.in")
        self.assertTrue(designations.is_operative(None))


class LimitServer(BaseHTTPRequestHandler):
    """Hostile or broken answers: too big, too slow, too long."""

    def do_GET(self):  # noqa: N802
        if self.path == "/big-declared":
            body = b"[" + b"1," * 2000 + b"1]"
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/big-undeclared":
            self.send_response(200)
            self.end_headers()  # no Content-Length: the size is only known while reading
            self.wfile.write(b"[" + b"1," * 2000 + b"1]")
        elif self.path == "/drip":
            self.send_response(200)
            self.end_headers()
            try:
                for _ in range(20):  # one byte at a time, never long enough for a read timeout
                    self.wfile.write(b" ")
                    self.wfile.flush()
                    time.sleep(0.2)
                self.wfile.write(b"[]")
            except (BrokenPipeError, ConnectionResetError):
                pass
        elif self.path == "/gzip-chunked":
            import gzip

            body = gzip.compress(json.dumps(list(range(5000))).encode())
            self.protocol_version = "HTTP/1.1"
            self.send_response(200)
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Transfer-Encoding", "chunked")
            self.send_header("Connection", "close")
            self.end_headers()
            for i in range(0, len(body), 1000):
                part = body[i : i + 1000]
                self.wfile.write(f"{len(part):x}\r\n".encode() + part + b"\r\n")
            self.wfile.write(b"0\r\n\r\n")
        elif self.path == "/cut-off":
            self.send_response(200)
            self.send_header("Content-Length", "1000")
            self.end_headers()
            self.wfile.write(b"[1,2,")  # connection closes before the promised 1000 bytes
        elif self.path == "/stall":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"[")
            self.wfile.flush()
            time.sleep(3)  # silent: the per-read timeout fires while the body is being read
        elif self.path == "/api/version":
            body = json.dumps({"version_major": "25.0", "version_minor": "1" * 500, "extra": {"a": 1}}).encode()
            self.send_response(200)
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, *args):
        pass


class LimitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), LimitServer)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"
        cls.session = common.make_session()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def test_response_over_size_limit_fails(self):
        for path in ("/big-declared", "/big-undeclared"):
            result = common.fetch_json(self.session, self.url + path, 5, max_bytes=1024)
            self.assertFalse(result.ok, path)
            self.assertIn("larger than", result.error, path)

    def test_response_within_size_limit_is_read(self):
        result = common.fetch_json(self.session, self.url + "/big-declared", 5)
        self.assertTrue(result.ok)
        self.assertEqual(len(result.data), 2001)

    def test_gzip_and_chunked_answers_are_read(self):
        result = common.fetch_json(self.session, self.url + "/gzip-chunked", 5)
        self.assertTrue(result.ok, result.error)
        self.assertEqual(result.data, list(range(5000)))

    def test_broken_body_is_a_failure_not_a_crash(self):
        result = common.fetch_json(self.session, self.url + "/cut-off", 5)
        self.assertFalse(result.ok)
        self.assertTrue(result.error.startswith("Connection error"), result.error)
        result = common.fetch_json(self.session, self.url + "/stall", 1)
        self.assertFalse(result.ok)
        self.assertTrue(result.error.startswith("Timeout"), result.error)

    def test_slow_drip_hits_total_timeout(self):
        started = time.monotonic()
        result = common.fetch_json(self.session, self.url + "/drip", 1)
        self.assertFalse(result.ok)
        self.assertTrue(result.error.startswith("Timeout"), result.error)
        self.assertLess(time.monotonic() - started, 3)

    def test_version_keeps_only_two_short_fields(self):
        result = api_requests.fetch_version(self.session, self.url, 5)
        self.assertTrue(result.ok)
        self.assertEqual(list(result.data.keys()), ["version_major", "version_minor"])
        self.assertEqual(len(result.data["version_minor"]), api_requests.MAX_VERSION_CHARS)

    def test_tool_text_is_cut_and_non_text_dropped(self):
        tools = api_requests.extract_tools_from_elements(
            [{"name": "n" * 5000, "version": "1", "link": {"evil": 1}, "description": "d" * 5000}]
        )
        self.assertEqual(len(tools[0]["name"]), api_requests.MAX_NAME_CHARS)
        self.assertIsNone(tools[0]["link"])
        self.assertEqual(len(tools[0]["description"]), api_requests.MAX_DESCRIPTION_CHARS)

    def test_normal_tool_text_is_unchanged(self):
        tool = {"name": "FastQC", "version": "0.73", "link": "/tool_runner?tool_id=fastqc", "description": "QC"}
        self.assertEqual(api_requests.extract_tools_from_elements([tool]), [tool])


class IpinfoKeyTests(unittest.TestCase):
    def test_key_is_sent_in_header_not_url(self):
        calls = []

        class FakeResponse:
            status_code = 200

            def raise_for_status(self):
                pass

            def json(self):
                return {"city": "Freiburg", "country": "DE", "loc": "48.0,7.8"}

        class FakeSession:
            def get(self, url, **kwargs):
                calls.append((url, kwargs))
                return FakeResponse()

        locator = api_requests.GeoLocator("ipinfo.io", delay=0)
        locator.ipinfo_key = "secret-key-123"
        locator._session = FakeSession()
        _geo, error = locator.lookup("1.2.3.4")
        self.assertIsNone(error)
        url, kwargs = calls[0]
        self.assertNotIn("secret-key-123", url)
        self.assertEqual(kwargs["headers"]["Authorization"], "Bearer secret-key-123")


class FakeGalaxy(BaseHTTPRequestHandler):
    up = True
    version_payload = None

    def do_GET(self):  # noqa: N802
        if not FakeGalaxy.up:
            self.send_response(503)
            self.end_headers()
            return
        payloads = {
            "/api/version": FakeGalaxy.version_payload if FakeGalaxy.version_payload is not None else {"version_major": "25.0", "version_minor": "4.dev0"},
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
        FakeGalaxy.version_payload = None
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
        self.assertFalse(state["current_release"])  # 25.0 does not match the stable 26.1 line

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

    def test_failed_version_retains_stored_version_but_reevaluates_release_line(self):
        self.releases_file.write_text(json.dumps(RELEASES_PAYLOAD[:2]))  # stable 25.0 line
        self.update()
        instance = self.tmp / "content" / "use" / "fake-instance"
        domains_before = (instance / "domains.yml").read_text()
        self.assertTrue(yaml.safe_load((instance / "status.yml").read_text())["current_release"])

        self.releases_file.write_text(json.dumps(RELEASES_PAYLOAD[:3]))  # stable 25.1 line
        FakeGalaxy.version_payload = {"version_major": "undefined"}
        self.update(now="2026-12-15T02:00:00Z")
        self.assertEqual((instance / "domains.yml").read_text(), domains_before)
        state = yaml.safe_load((instance / "status.yml").read_text())
        self.assertFalse(state["last_request"]["ok"])
        self.assertFalse(state["current_release"])

    def test_github_release_outage_retains_previous_badge(self):
        self.releases_file.write_text(json.dumps(RELEASES_PAYLOAD[:2]))
        self.update()
        self.releases_file.write_text("[]")
        self.update(now="2026-12-15T02:00:00Z")
        instance = self.tmp / "content" / "use" / "fake-instance"
        self.assertTrue(yaml.safe_load((instance / "status.yml").read_text())["current_release"])

    def test_inactive_instances_are_skipped_by_default(self):
        (self.tmp / "content" / "usegalaxy" / "designations.csv").write_text("Operative,Tier,URL,Referenced_Directory\n0,2,127.0.0.1,\n")
        self.update()
        self.assertFalse((self.tmp / "content" / "use" / "fake-instance" / "status.yml").exists())

    def test_too_many_tools_keeps_previous_file(self):
        self.update()
        tools_file = self.tmp / "content" / "use" / "fake-instance" / "tools.yml"
        before = tools_file.read_text()
        original = api_requests.MAX_TOOLS
        api_requests.MAX_TOOLS = 1
        try:
            report = self.tmp / "report"
            self.update("--report-dir", str(report), now="2026-12-15T02:00:00Z")
        finally:
            api_requests.MAX_TOOLS = original
        self.assertEqual(tools_file.read_text(), before)
        failures = json.loads((report / "update-report.json").read_text())["failures"]
        self.assertTrue(any(f["step"] == "tools" and f["error"].startswith("Too many tools") for f in failures))


if __name__ == "__main__":
    unittest.main()
