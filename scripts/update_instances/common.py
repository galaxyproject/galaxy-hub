"""Shared helpers for the Use page instance update: finding instance folders, reading
front matter, HTTP requests with timing, timestamps, and the Galaxy release rule."""

from __future__ import annotations

import json
import os
import re
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
import urllib3
import yaml

# The repository root, so the scripts work from any folder without --galaxy-hub-path.
DEFAULT_HUB_PATH = Path(__file__).resolve().parents[2]
USER_AGENT = "galaxy-hub-update-instances/1.0 (+https://github.com/galaxyproject/galaxy-hub)"
HUB_REPO_BLOB = "https://github.com/galaxyproject/galaxy-hub/blob/main"


def utcnow() -> datetime:
    return datetime.now(timezone.utc).replace(microsecond=0)


def iso(dt: datetime | None) -> str | None:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if dt else None


def parse_iso(value: Any) -> datetime | None:
    if not value:
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None


@dataclass
class UseDir:
    """One instance folder under content/use/<slug>/."""

    slug: str
    path: Path
    frontmatter: dict = field(default_factory=dict)
    platform_url: str | None = None

    @property
    def title(self) -> str:
        return str(self.frontmatter.get("title") or self.slug)

    @property
    def platform_groups(self) -> list[str]:
        groups = []
        for entry in self.frontmatter.get("platforms") or []:
            group = (entry or {}).get("platform_group")
            if group and group not in groups:
                groups.append(group)
        return groups

    @property
    def galaxy_api_expected(self) -> bool:
        """Listings in the "public-server" platform group are expected to answer the Galaxy API.
        Containers, VMs and cloud images point at download pages, so a failed API call there
        is not an outage."""
        return "public-server" in self.platform_groups

    @property
    def country(self) -> str | None:
        for entry in self.frontmatter.get("platforms") or []:
            if (entry or {}).get("platform_url") == self.platform_url and entry.get("platform_location"):
                return entry["platform_location"]
        for entry in self.frontmatter.get("platforms") or []:
            if (entry or {}).get("platform_location"):
                return entry["platform_location"]
        return None


def read_frontmatter(md_path: Path) -> tuple[dict, str]:
    """Return (front matter dict, full text). A malformed block gives {}."""
    text = md_path.read_text(encoding="utf-8")
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            try:
                data = yaml.safe_load("\n".join(lines[1:end])) or {}
                return (data if isinstance(data, dict) else {}), text
            except yaml.YAMLError:
                return {}, text
    return {}, text


def extract_platform_url(frontmatter: dict, text: str) -> str | None:
    """First platform_url of the page (same rule as the original scripts), read from the
    parsed front matter, with the original line scan as a fallback."""
    for entry in frontmatter.get("platforms") or []:
        url = (entry or {}).get("platform_url")
        if url:
            return str(url).strip()
    # Fallback: the original scripts' line scan inside the front matter.
    in_frontmatter = False
    for line in text.split("\n"):
        if line.strip() == "---":
            in_frontmatter = not in_frontmatter
            continue
        if in_frontmatter and "platform_url:" in line:
            return line.split("platform_url:")[1].strip().strip("\"'")
    return None


def find_use_directories(galaxy_hub_path: Path) -> list[UseDir]:
    content_use_path = Path(galaxy_hub_path) / "content" / "use"
    if not content_use_path.exists():
        print(f"Error: Directory not found: {content_use_path}")
        return []
    dirs = []
    for item in sorted(content_use_path.iterdir()):
        index_md = item / "index.md"
        if item.is_dir() and index_md.exists():
            frontmatter, text = read_frontmatter(index_md)
            dirs.append(
                UseDir(
                    slug=item.name,
                    path=item,
                    frontmatter=frontmatter,
                    platform_url=extract_platform_url(frontmatter, text),
                )
            )
    return dirs


def parse_range(value: str | None) -> tuple[int, int] | None:
    """'6:169' -> (6, 169); '22' -> (22, 22). 1-based and inclusive, like DEBUG_MODE was."""
    if not value:
        return None
    if ":" in value:
        start, end = value.split(":", 1)
        return int(start or 1), int(end or 10**9)
    return int(value), int(value)


def apply_range(items: list, selected: tuple[int, int] | None) -> list[tuple[int, Any]]:
    """Return (1-based index, item) pairs inside the range."""
    numbered = list(enumerate(items, start=1))
    if not selected:
        return numbered
    start, end = selected
    return [(i, item) for i, item in numbered if start <= i <= end]


def make_session() -> requests.Session:
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})
    adapter = requests.adapters.HTTPAdapter(pool_connections=32, pool_maxsize=32, max_retries=1)
    session.mount("https://", adapter)
    session.mount("http://", adapter)
    return session


@dataclass
class FetchResult:
    ok: bool
    data: Any = None
    status_code: int | None = None
    response_time_ms: int | None = None
    error: str | None = None
    reason: str | None = None


def api_url(base_url: str, path: str) -> str:
    return urljoin(base_url.rstrip("/") + "/", path)


# Limits for answers from Galaxy instances. Every listed instance answers with data we do not
# control (and a lapsed domain can be re-registered by anyone), so no single answer may hold
# the run for long, use much memory, or put a huge file into the nightly pull request.
MAX_RESPONSE_BYTES = 10 * 1024 * 1024  # 10 MB for /api/version, /api/genomes and pages
MAX_TOOLS_RESPONSE_BYTES = 50 * 1024 * 1024  # 50 MB for /api/tools (large instances send ~10-20 MB)
CONNECT_TIMEOUT = 10  # seconds to open a connection


class ResponseTooLarge(Exception):
    pass


class DeadlineExceeded(Exception):
    pass


def _read_limited(response: requests.Response, max_bytes: int, deadline: float) -> bytes:
    """Read the body in chunks; stop when it passes `max_bytes` or the overall deadline.
    The read timeout alone is not enough: it restarts with every byte a slow server sends."""
    declared = response.headers.get("Content-Length")
    if declared and declared.isdigit() and int(declared) > max_bytes:
        raise ResponseTooLarge(f"Response larger than {max_bytes // (1024 * 1024)} MB")
    chunks, size = [], 0
    while True:
        # read1 returns as soon as any data has arrived, so the deadline is checked after
        # every network read, even when a server sends one byte at a time.
        chunk = response.raw.read1(64 * 1024, decode_content=True)
        if not chunk:
            break
        size += len(chunk)
        if size > max_bytes:
            raise ResponseTooLarge(f"Response larger than {max_bytes // (1024 * 1024)} MB")
        if time.monotonic() > deadline:
            raise DeadlineExceeded()
        chunks.append(chunk)
    return b"".join(chunks)


def fetch_json(
    session: requests.Session, url: str, timeout: float, max_bytes: int = MAX_RESPONSE_BYTES
) -> FetchResult:
    """GET `url` and parse JSON. `timeout` is the total time allowed for the whole request,
    including reading the body; the body may be at most `max_bytes`."""
    started = time.monotonic()
    deadline = started + timeout
    try:
        with session.get(url, timeout=(min(CONNECT_TIMEOUT, timeout), timeout), stream=True) as response:
            if response.status_code >= 400:
                return FetchResult(
                    False,
                    status_code=response.status_code,
                    response_time_ms=int((time.monotonic() - started) * 1000),
                    error=f"HTTP {response.status_code}",
                    reason=response.reason,
                )
            body = _read_limited(response, max_bytes, deadline)
            elapsed = int((time.monotonic() - started) * 1000)
            try:
                data = json.loads(body)
            except ValueError:
                return FetchResult(
                    False,
                    status_code=response.status_code,
                    response_time_ms=elapsed,
                    error="Response was not JSON",
                    reason=response.reason,
                )
            return FetchResult(True, data, response.status_code, elapsed, None, response.reason)
    except ResponseTooLarge as exc:
        return FetchResult(False, error=str(exc))
    except DeadlineExceeded:
        return FetchResult(False, error=f"Timeout after {timeout:g}s")
    # The body is read through urllib3 directly, so its errors are not wrapped by requests.
    except urllib3.exceptions.ReadTimeoutError:
        return FetchResult(False, error=f"Timeout after {timeout:g}s")
    except urllib3.exceptions.HTTPError as exc:
        return FetchResult(False, error=f"Connection error: {_short(exc)}")
    except requests.exceptions.Timeout:
        return FetchResult(False, error=f"Timeout after {timeout:g}s")
    except requests.exceptions.SSLError as exc:
        return FetchResult(False, error=f"TLS error: {_short(exc)}")
    except requests.exceptions.ConnectionError as exc:
        return FetchResult(False, error=f"Connection error: {_short(exc)}")
    except requests.exceptions.RequestException as exc:
        return FetchResult(False, error=f"Request error: {_short(exc)}")


def fetch_page(session: requests.Session, url: str, timeout: float) -> FetchResult:
    """GET a non-API page (containers, VMs) and record only status and timing.
    The body is never read."""
    started = time.monotonic()
    try:
        with session.get(
            url, timeout=(min(CONNECT_TIMEOUT, timeout), timeout), headers={"Accept": "text/html,*/*"}, stream=True
        ) as response:
            elapsed = int((time.monotonic() - started) * 1000)
            return FetchResult(
                response.status_code < 400,
                None,
                response.status_code,
                elapsed,
                None if response.status_code < 400 else f"HTTP {response.status_code}",
                response.reason,
            )
    except requests.exceptions.RequestException as exc:
        return FetchResult(False, error=_short(exc))


def _short(exc: Exception, limit: int = 160) -> str:
    text = str(exc).replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 1] + "…"


# --------------------------------------------------------------------------- Galaxy releases
# Galaxy release list and the "Current release" rule.
#
# Draft rule (see the methodology page, BRD-042, and section 9 of the BRD):
# an instance is on a current release when it runs the newest Galaxy release, or when it
# is at most MAX_RELEASES_BEHIND releases behind and the first newer release came out
# less than UPGRADE_WINDOW_DAYS ago (about 90 business days). Thresholds are first
# drafts and should be tuned after the first month of nightly updates.

RELEASES_API = "https://api.github.com/repos/galaxyproject/galaxy/releases"
UPGRADE_WINDOW_DAYS = 126  # ~90 business days
MAX_RELEASES_BEHIND = 2
_MAJOR = re.compile(r"^v?(\d+)\.(\d+)")


@dataclass
class Release:
    major: tuple[int, int]
    label: str
    published: datetime


def parse_major(value) -> tuple[int, int] | None:
    match = _MAJOR.match(str(value or "").strip())
    return (int(match.group(1)), int(match.group(2))) if match else None


def releases_from_api_payload(payload: list[dict]) -> list[Release]:
    """First publication date per X.Y release line, oldest first. Drafts and pre-releases are skipped."""
    first: dict[tuple[int, int], Release] = {}
    for item in payload:
        if item.get("draft") or item.get("prerelease"):
            continue
        major = parse_major(item.get("tag_name"))
        published = parse_iso(item.get("published_at"))
        if not major or not published:
            continue
        if major not in first or published < first[major].published:
            first[major] = Release(major, f"{major[0]}.{major[1]}", published)
    return sorted(first.values(), key=lambda r: r.major)


def fetch_releases(session: requests.Session, max_pages: int = 5) -> tuple[list[Release], str | None]:
    """Read releases from the GitHub API. Uses GITHUB_TOKEN when set (higher rate limit)."""
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    payload: list[dict] = []
    try:
        for page in range(1, max_pages + 1):
            response = session.get(
                RELEASES_API, params={"per_page": 100, "page": page}, headers=headers, timeout=30
            )
            response.raise_for_status()
            batch = response.json()
            if not isinstance(batch, list) or not batch:
                break
            payload.extend(batch)
    except (requests.exceptions.RequestException, ValueError) as exc:
        return [], f"Could not read Galaxy releases: {exc}"
    return releases_from_api_payload(payload), None


@dataclass
class Currency:
    current: bool | None
    releases_behind: int | None
    days_behind: int | None
    latest: str | None


def evaluate_release(version_major, releases: list[Release], now: datetime) -> Currency:
    """`None` values mean "unknown": no badge is shown and no flag is raised."""
    if not releases:
        return Currency(None, None, None, None)
    latest = releases[-1].label
    major = parse_major(version_major)
    if not major:
        return Currency(None, None, None, latest)
    newer = [r for r in releases if r.major > major]
    if not newer:
        return Currency(True, 0, 0, latest)
    days = max(0, (now - newer[0].published).days)
    current = len(newer) <= MAX_RELEASES_BEHIND and days <= UPGRADE_WINDOW_DAYS
    return Currency(current, len(newer), days, latest)
