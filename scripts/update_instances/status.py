"""Per-instance status file (content/use/<slug>/status.yml): request history, smoothing,
grace period and a failure log kept as evidence (BRD-001, BRD-043).

Rules (drafts, documented on the methodology page):
- Every nightly run requests GET /api/version. Success resets the failure count.
- After DOWN_AFTER_FAILURES failed runs in a row the instance is *observed* down.
- The public status only becomes "down" once it has been observed down for
  GRACE_DAYS. Until then the Hub shows a neutral "being rechecked" status.
- Recovery is public at once, because good news needs no grace period.
- A `dispute` block added by hand (issue URL) is kept across runs.
"""

from __future__ import annotations

from datetime import datetime, timedelta

from common import iso, parse_iso

SCHEMA_VERSION = 1
DOWN_AFTER_FAILURES = 3
GRACE_DAYS = 7
STALE_DAYS = 30
MAX_FAILURES_KEPT = 60
MAX_TRANSITIONS_KEPT = 20

PUBLIC_UP = "up"
PUBLIC_CHECKING = "checking"
PUBLIC_DOWN = "down"
PUBLIC_UNKNOWN = "unknown"


def update_status(
    previous: dict | None,
    *,
    now: datetime,
    platform_url: str,
    request_ok: bool,
    request: dict,
    step_results: dict[str, dict],
    counts: dict[str, int | None],
    current_release: bool | None,
) -> dict:
    """Return the new status document. `step_results` maps a step name to
    {"ok": bool, "error": str|None, "count": int|None} for the steps that ran."""
    prev = previous or {}
    prev_public = (prev.get("public") or {}).get("status")
    prev_observed = prev.get("observed") or {}

    failures = int(prev.get("consecutive_failures") or 0)
    last_success = prev.get("last_success")
    if request_ok:
        failures = 0
        last_success = iso(now)
    else:
        failures += 1

    # Observed (smoothed) state
    if request_ok:
        observed = {"status": "up", "since": prev_observed.get("since") if prev_observed.get("status") == "up" else iso(now)}
    elif failures >= DOWN_AFTER_FAILURES:
        since = prev_observed.get("since") if prev_observed.get("status") == "down" else iso(now)
        observed = {"status": "down", "since": since}
    else:
        observed = dict(prev_observed) if prev_observed else {"status": "unknown", "since": iso(now)}

    # Public state, after the grace period
    if request_ok:
        public_status = PUBLIC_UP
    elif observed["status"] == "down" and now - (parse_iso(observed["since"]) or now) >= timedelta(days=GRACE_DAYS):
        public_status = PUBLIC_DOWN
    elif last_success:
        public_status = PUBLIC_CHECKING
    else:
        public_status = PUBLIC_UNKNOWN

    prev_since = (prev.get("public") or {}).get("since")
    public = {"status": public_status, "since": prev_since if prev_public == public_status and prev_since else iso(now)}

    transitions = list(prev.get("transitions") or [])
    if prev_public and prev_public != public_status:
        transitions.insert(0, {"time": iso(now), "from": prev_public, "to": public_status})
    transitions = transitions[:MAX_TRANSITIONS_KEPT]

    # Failure log (evidence): one row per failed step per run, newest first
    log = list(prev.get("failures") or [])
    new_rows = []
    if not request_ok:
        new_rows.append({"time": iso(now), "step": "version", "error": request.get("error") or "Request failed"})
    for step, result in step_results.items():
        if step != "version" and not result.get("ok") and result.get("error"):
            new_rows.append({"time": iso(now), "step": step, "error": result["error"]})
    log = (new_rows + log)[:MAX_FAILURES_KEPT]

    steps = dict(prev.get("steps") or {})
    for step, result in step_results.items():
        entry = dict(steps.get(step) or {})
        entry["last_checked"] = iso(now)
        if result.get("ok"):
            entry["last_success"] = iso(now)
            if result.get("count") is not None:
                entry["count"] = result["count"]
        steps[step] = entry

    doc = {
        "schema_version": SCHEMA_VERSION,
        "platform_url": platform_url,
        "last_checked": iso(now),
        "last_success": last_success,
        "consecutive_failures": failures,
        "last_request": request,
        "observed": observed,
        "public": public,
        "current_release": current_release if current_release is not None else prev.get("current_release"),
        "counts": {
            "tools": counts.get("tools") if counts.get("tools") is not None else (prev.get("counts") or {}).get("tools"),
            "genomes": counts.get("genomes") if counts.get("genomes") is not None else (prev.get("counts") or {}).get("genomes"),
        },
        "steps": steps,
        "transitions": transitions,
        "failures": log,
    }
    if prev.get("dispute"):
        doc["dispute"] = prev["dispute"]
    return doc


def data_age_days(status: dict | None, now: datetime) -> int | None:
    last = parse_iso((status or {}).get("last_success"))
    return None if not last else max(0, (now - last).days)
