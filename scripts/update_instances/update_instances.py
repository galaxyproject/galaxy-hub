#!/usr/bin/env python3
"""Galaxy Hub Use page instance update.

Updates the data for every Galaxy instance listed on /use/. It runs the same way on a
laptop and in the nightly GitHub Action (.github/workflows/update-use-instances.yml).

For each instance folder in content/use/<slug>/ it:
  1. requests GET /api/version (the status request),
  2. rewrites tools.yml and references.yml (same structure as before),
  3. rewrites domains.yml (same structure; IP geolocation only when the IP changed),
  4. updates status.yml (new): last_checked, last_success, smoothing, failure log.

An instance that fails never fails the run, and never overwrites its last good data.
content/usegalaxy/designations.csv is only read, never modified.

Examples:
  python scripts/update_instances/update_instances.py                    # all operative instances, all steps
  python scripts/update_instances/update_instances.py --steps tools      # one step
  python scripts/update_instances/update_instances.py --range 6:169      # folders 6 to 169 in sorted order
  python scripts/update_instances/update_instances.py --only usegalaxy-eu,usegalaxy-org
  python scripts/update_instances/update_instances.py --report-dir /tmp/report   # run evidence files
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

import api_requests
import status as st
import yaml_format
from common import (
    DEFAULT_HUB_PATH,
    UseDir,
    apply_range,
    evaluate_release,
    fetch_page,
    fetch_releases,
    find_use_directories,
    iso,
    make_session,
    parse_iso,
    parse_range,
    releases_from_api_payload,
    utcnow,
)
from designations import instance_key, is_operative, load_designations, match_designation

STEPS = ["domains", "tools", "references", "status"]
FAILURE_COLUMNS = ["time_utc", "slug", "instance_url", "platform_url", "step", "error"]

_print_lock = threading.Lock()


@dataclass
class Outcome:
    slug: str
    lines: list[str] = field(default_factory=list)
    requested: bool = False
    request_ok: bool = False
    tracked: bool = False
    skipped: str | None = None
    failures: list[dict] = field(default_factory=list)
    wrote: list[str] = field(default_factory=list)


@dataclass
class Context:
    hub: Path
    steps: set
    timeout: float
    tools_timeout: float
    session: object
    geo: api_requests.GeoLocator
    designations: list
    releases: list
    now: object


def version_string(data: dict | None) -> str:
    """'25.0.4.dev0' style text from /api/version (version_major + version_minor)."""
    data = data or {}
    return ".".join(str(v) for v in (data.get("version_major"), data.get("version_minor")) if v not in (None, ""))


def seed_status_from_domains(ud: UseDir) -> dict | None:
    """First run for an instance: count the request already recorded in domains.yml (which
    only exists when /api/version answered) as its last success, so "data as of" is
    honest from day one instead of blank."""
    entry = ((yaml_format.load(ud.path / "domains.yml") or {}).get("domains") or [None])[0] or {}
    when = (entry.get("response") or {}).get("time")
    if not entry.get("release") or not when:
        return None
    return {
        "last_success": when,
        "consecutive_failures": 0,
        "observed": {"status": "up", "since": when},
        "public": {"status": "up", "since": when},
        "steps": {"version": {"last_success": when}},
    }


def update_instance(ud: UseDir, index: int, total: int, ctx: Context) -> Outcome:
    out = Outcome(ud.slug)
    say = out.lines.append
    say(f"\n[{index}/{total}] Processing: {ud.slug}")
    if not ud.platform_url:
        say(f"  ⚠️  No platform_url found in {ud.path / 'index.md'}")
        out.skipped = "no platform_url"
        return out
    say(f"  Platform URL: {ud.platform_url}")

    designation = match_designation(ctx.designations, [ud.platform_url, ud.frontmatter.get("url")])
    key = instance_key(designation, ud.platform_url)
    status_path = ud.path / "status.yml"
    previous_status = yaml_format.load(status_path)
    if previous_status is None:
        previous_status = seed_status_from_domains(ud)
    track_status = ud.galaxy_api_expected or previous_status is not None

    # 1. status request: GET /api/version
    version = api_requests.fetch_version(ctx.session, ud.platform_url, ctx.timeout)
    out.requested = True
    out.request_ok = version.ok
    if version.ok:
        track_status = True  # answers the Galaxy API, so it is a Galaxy instance
    out.tracked = track_status
    if version.ok:
        say(f"  Version: {version_string(version.data)}")
    elif track_status:
        say(f"  ⚠️  Version request failed: {version.error}")
    else:
        say(f"  ℹ️  Not a Galaxy API endpoint ({version.error}); location data only")

    step_results: dict[str, dict] = {"version": {"ok": version.ok, "error": version.error}}
    counts: dict[str, int | None] = {"tools": None, "genomes": None}

    # 2. tools.yml / references.yml (only from an instance that answered)
    if version.ok and "tools" in ctx.steps:
        result = api_requests.fetch_tools(ctx.session, ud.platform_url, ctx.tools_timeout)
        tools = api_requests.extract_tools_from_elements(result.data) if result.ok else []
        if len(tools) > api_requests.MAX_TOOLS:
            result.ok, result.error = False, f"Too many tools ({len(tools)} > {api_requests.MAX_TOOLS})"
            tools = []
        if result.ok and tools:
            if yaml_format.write(ud.path / "tools.yml", {"tools": tools}):
                out.wrote.append("tools.yml")
            counts["tools"] = len(tools)
            say(f"  ✓ {len(tools)} tools")
            step_results["tools"] = {"ok": True, "count": len(tools)}
        else:
            error = result.error or "No tools found"
            say(f"  ⚠️  Tools: {error} (kept previous tools.yml)")
            step_results["tools"] = {"ok": False, "error": error}

    if version.ok and "references" in ctx.steps:
        result = api_requests.fetch_genomes(ctx.session, ud.platform_url, ctx.timeout)
        refs = api_requests.format_genome_references(result.data) if result.ok and result.data else None
        n = len(refs["references"][0]["items"]) if refs else 0
        if n > api_requests.MAX_GENOMES:
            result.ok, result.error = False, f"Too many genomes ({n} > {api_requests.MAX_GENOMES})"
            refs, n = None, 0
        if refs and n:
            if yaml_format.write(ud.path / "references.yml", refs):
                out.wrote.append("references.yml")
            counts["genomes"] = n
            say(f"  ✓ {n} genomes")
            step_results["references"] = {"ok": True, "count": n}
        else:
            # Many instances have no built-in genomes; that is not a failure.
            say("  ℹ️  No genomes listed (kept previous references.yml)" if result.ok else f"  ⚠️  Genomes: {result.error}")
            step_results["references"] = {
                "ok": result.ok,
                "error": None if result.ok else result.error,
                "count": 0 if result.ok else None,
            }
            if result.ok:
                counts["genomes"] = 0

    # 3. domains.yml
    if "domains" in ctx.steps:
        ip, dns_error = api_requests.get_ip_from_hostname(ud.platform_url)
        if not ip:
            say(f"  ⚠️  {dns_error} (kept previous domains.yml)")
            step_results["dns"] = {"ok": False, "error": dns_error}
        elif track_status and not version.ok:
            say("  ℹ️  Instance did not answer; kept previous domains.yml")
        else:
            say(f"  IP Address: {ip}")
            existing = (yaml_format.load(ud.path / "domains.yml") or {}).get("domains") or []
            existing_entry = next(
                (d for d in existing if d.get("platform_url") == ud.platform_url), existing[0] if existing else None
            )
            geo = api_requests.geo_from_existing(existing_entry, ip)
            if geo is None and api_requests.is_private_ip(ip):
                say(f"  ⚠️  Private IP detected: {ip} - skipping geolocation")
            elif geo is None:
                geo, geo_error = ctx.geo.lookup(ip)
                if geo:
                    say(f"  Location (new lookup): {geo.get('city', 'Unknown')}, {geo.get('country_name') or geo.get('country', 'Unknown')}")
                else:
                    say(f"  ⚠️  {geo_error}")
                    # keep the stored location rather than lose it
                    geo = api_requests.geo_from_existing({**(existing_entry or {}), "ip": ip}, ip)
            fetch = version if version.ok else fetch_page(ctx.session, ud.platform_url, ctx.timeout)
            response = {
                "time": iso(ctx.now),
                "status_code": fetch.status_code,
                "response_time_ms": fetch.response_time_ms,
                "reason": fetch.reason or fetch.error,
            }
            entry = api_requests.build_domain_entry(ud.platform_url, ip, version.data if version.ok else None, geo, response)
            if not version.ok and existing_entry and existing_entry.get("release"):
                entry = {**entry, "release": existing_entry["release"]}
                order = ["platform_url", "ip", "network", "version", "asn", "org", "release", "location", "response"]
                entry = {k: entry[k] for k in order if k in entry}
            # keep any extra domains entries (only the first platform_url is updated)
            others = [d for d in existing if d is not existing_entry]
            if yaml_format.write(ud.path / "domains.yml", {"domains": [entry] + others}):
                out.wrote.append("domains.yml")

    # 4. status.yml
    if "status" in ctx.steps and track_status:
        stored_domains = (yaml_format.load(ud.path / "domains.yml") or {}).get("domains") or []
        stored_release = next(
            (d.get("release") for d in stored_domains if d.get("platform_url") == ud.platform_url),
            stored_domains[0].get("release") if stored_domains else None,
        )
        release_major = version.data.get("version_major") if version.ok else (stored_release or {}).get("version_major")
        currency = evaluate_release(release_major, ctx.releases)
        new_status = st.update_status(
            previous_status,
            now=ctx.now,
            platform_url=ud.platform_url,
            request_ok=version.ok,
            request={
                "ok": version.ok,
                "http_status": version.status_code,
                "response_time_ms": version.response_time_ms,
                "error": version.error,
            },
            step_results=step_results,
            counts=counts,
            current_release=currency.current if currency.current is not None else (False if ctx.releases else None),
        )
        if yaml_format.write(status_path, new_status):
            out.wrote.append("status.yml")
        say(f"  Status: {new_status['public']['status']} (failures in a row: {new_status['consecutive_failures']})")

    if track_status:
        for step, result in step_results.items():
            if not result.get("ok") and result.get("error"):
                out.failures.append({
                    "time_utc": iso(ctx.now),
                    "slug": ud.slug,
                    "instance_url": key,
                    "platform_url": ud.platform_url,
                    "step": step,
                    "error": result["error"],
                })  # fmt: skip

    if out.wrote:
        say(f"  ✓ Wrote {', '.join(out.wrote)}")
    return out


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Update Galaxy instance data for the Galaxy Hub Use page.")
    parser.add_argument("--galaxy-hub-path", default=str(DEFAULT_HUB_PATH),
                        help=f"Path to galaxy-hub repository (default: this checkout, {DEFAULT_HUB_PATH})")
    parser.add_argument("--steps", default=",".join(STEPS),
                        help=f"Comma-separated steps: {', '.join(STEPS)} (default: all)")
    parser.add_argument("--range", dest="range_", help="Only folders START:END in sorted order, 1-based")
    parser.add_argument("--only", help="Only these folder slugs, comma-separated")
    parser.add_argument("--include-inactive", action="store_true", help="Also request instances with Operative=0")
    parser.add_argument("--workers", type=int, default=8, help="Instances requested in parallel (default 8)")
    parser.add_argument("--timeout", type=float, default=30, help="Total seconds per API request, body included (default 30)")
    parser.add_argument("--tools-timeout", type=float, default=180, help="Total seconds for /api/tools (default 180)")
    parser.add_argument("--geo-provider", default=os.environ.get("GEO_PROVIDER", "ip-api.com"),
                        choices=["ip-api.com", "ipinfo.io", "ipapi.co"])
    parser.add_argument("--geo-delay", type=float, default=1.5, help="Seconds between geolocation requests (default 1.5)")
    parser.add_argument("--report-dir", help="Write update-report.json and update-failures.csv here (run evidence)")
    parser.add_argument("--releases-file", help="Read Galaxy releases from a saved GitHub API JSON file (offline runs, tests)")
    parser.add_argument("--fail-on-error", action="store_true", help="Exit 1 if any instance failed")
    parser.add_argument("--now", help=argparse.SUPPRESS)  # fixed clock for tests
    return parser.parse_args(argv)  # fmt: skip


def main(argv=None) -> int:
    args = parse_args(argv)
    hub = Path(args.galaxy_hub_path).resolve()
    if not hub.exists():
        print(f"Error: Galaxy Hub path does not exist: {hub}")
        return 1
    steps = {s.strip() for s in args.steps.split(",") if s.strip()}
    unknown = steps - set(STEPS)
    if unknown:
        print(f"Error: unknown step(s): {', '.join(sorted(unknown))}")
        return 1
    now = parse_iso(args.now) if args.now else utcnow()
    started = now

    print(f"Scanning for instance directories in: {hub / 'content' / 'use'}")
    all_dirs = find_use_directories(hub)
    if not all_dirs:
        print("No instance directories found.")
        return 1
    print(f"Found {len(all_dirs)} instance directories")

    designations = load_designations(hub)
    numbered = apply_range(all_dirs, parse_range(args.range_))
    if args.only:
        wanted = {s.strip() for s in args.only.split(",")}
        numbered = [(i, d) for i, d in numbered if d.slug in wanted]
    if not args.include_inactive:
        before = len(numbered)
        numbered = [
            (i, d) for i, d in numbered
            if is_operative(match_designation(designations, [d.platform_url, d.frontmatter.get("url")]))
        ]  # fmt: skip
        if before != len(numbered):
            print(f"Skipping {before - len(numbered)} instances marked Operative=0 (use --include-inactive to request them)")

    session = make_session()
    if args.releases_file:
        release_list, release_error = releases_from_api_payload(json.loads(Path(args.releases_file).read_text())), None
    else:
        release_list, release_error = fetch_releases(session)
    if release_error:
        print(f"⚠️  {release_error}. The Current release badge will be left as it was.")
    elif release_list:
        print(f"Galaxy releases known: {len(release_list)} (latest {release_list[-1].label})")
    else:
        print("⚠️  No published stable Galaxy release found. The Current release badge will be left as it was.")

    ctx = Context(
        hub=hub,
        steps=steps,
        timeout=args.timeout,
        tools_timeout=args.tools_timeout,
        session=session,
        geo=api_requests.GeoLocator(args.geo_provider, args.geo_delay),
        designations=designations,
        releases=release_list,
        now=now,
    )

    def run(item):
        index, ud = item
        try:
            outcome = update_instance(ud, index, len(all_dirs), ctx)
        except Exception as exc:  # noqa: BLE001 - one instance must never stop the run
            outcome = Outcome(ud.slug, [f"\n[{index}/{len(all_dirs)}] Processing: {ud.slug}", f"  ❌ Unexpected error: {exc}"])
            outcome.requested, outcome.tracked = True, True
        with _print_lock:
            print("\n".join(outcome.lines), flush=True)
        return outcome

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        outcomes = list(pool.map(run, numbered))

    requested = [o for o in outcomes if o.requested and o.tracked]
    location_only = [o for o in outcomes if o.requested and not o.tracked]
    ok = [o for o in requested if o.request_ok]
    failed = [o for o in requested if not o.request_ok]
    skipped = [o for o in outcomes if o.skipped]
    failures = [f for o in outcomes for f in o.failures]
    finished = utcnow() if not args.now else now

    print(f"\n{'=' * 60}")
    print("Summary:")
    print(f"  ✓ Successful: {len(ok)}")
    print(f"  ❌ Failed: {len(failed)}")
    print(f"  ℹ️  Not Galaxy instances (location only): {len(location_only)}")
    print(f"  ⚠️  Skipped (no platform_url): {len(skipped)}")
    print(f"  Total processed: {len(outcomes)}")
    print(f"  Geolocation lookups: {ctx.geo.lookups}" + (" (rate limit hit)" if ctx.geo.rate_limit_hit else ""))
    print("=" * 60)

    if args.report_dir:
        report_dir = Path(args.report_dir)
        report_dir.mkdir(parents=True, exist_ok=True)
        run = {
            "started_utc": iso(started),
            "finished_utc": iso(finished),
            "instances_requested": len(requested),
            "requests_ok": len(ok),
            "requests_failed": len(failed),
            "geolocation_lookups": ctx.geo.lookups,
            "trigger": os.environ.get("GITHUB_EVENT_NAME", "local"),
            "git_sha": os.environ.get("GITHUB_SHA", ""),
        }
        (report_dir / "update-report.json").write_text(
            json.dumps({"run": run, "failed": [o.slug for o in failed], "failures": failures}, indent=2),
            encoding="utf-8",
        )
        with (report_dir / "update-failures.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=FAILURE_COLUMNS)
            writer.writeheader()
            writer.writerows(failures)
        print(f"Run evidence written to {report_dir}")

    return 1 if (args.fail_on_error and failed) else 0


if __name__ == "__main__":
    sys.exit(main())
