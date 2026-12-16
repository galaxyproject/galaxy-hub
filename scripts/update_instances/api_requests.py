"""Galaxy API requests (version, tools, genomes), DNS and IP geolocation.

Tool and genome parsing is unchanged from generate_tools_yml.py and
generate_references_yml.py, so tools.yml and references.yml keep their structure.
"""

from __future__ import annotations

import ipaddress
import os
import re
import socket
import threading
import time
from urllib.parse import urlparse

import requests

from common import MAX_TOOLS_RESPONSE_BYTES, FetchResult, api_url, fetch_json, parse_major

# Limits on what one instance can put into the Hub. Real instances stay far below them;
# an answer over a count limit is treated as a failed step, so the last good file is kept
# rather than a cut-down list being published.
MAX_TOOLS = 25_000
MAX_GENOMES = 25_000
MAX_NAME_CHARS = 300
MAX_VERSION_CHARS = 100
MAX_LINK_CHARS = 2_000
MAX_DESCRIPTION_CHARS = 1_000
_VERSION_MINOR = re.compile(r"^(?:\d+(?:[._+-][A-Za-z0-9]+)*|(?:dev|rc|a|b)\d+)$")


def clean_text(value, limit: int):
    """A string (or number) from an instance, cut to `limit` characters. Anything else
    (lists, dicts) becomes None, so the YAML files keep their simple structure."""
    if value is None or isinstance(value, bool):
        return None if value is None else value
    if isinstance(value, (int, float)):
        return value
    if not isinstance(value, str):
        return None
    return value if len(value) <= limit else value[: limit - 1] + "…"


# --------------------------------------------------------------------------- Galaxy API


def fetch_version(session: requests.Session, base_url: str, timeout: float) -> FetchResult:
    """GET /api/version. Success means the instance answered with Galaxy version JSON."""
    result = fetch_json(session, api_url(base_url, "api/version"), timeout)
    if result.ok:
        data = result.data
        major = data.get("version_major") if isinstance(data, dict) else None
        minor = data.get("version_minor") if isinstance(data, dict) else None
        if not parse_major(major) or (minor is not None and not _VERSION_MINOR.fullmatch(str(minor))):
            result.ok = False
            result.error = "Invalid Galaxy version in /api/version response"
            result.data = None
            return result
        # Keep only the two fields the Hub uses, each cut to a sane length.
        result.data = {
            "version_major": major,
            "version_minor": clean_text(minor, MAX_VERSION_CHARS),
        }
    return result


def fetch_tools(session: requests.Session, base_url: str, timeout: float) -> FetchResult:
    result = fetch_json(session, api_url(base_url, "api/tools"), timeout, max_bytes=MAX_TOOLS_RESPONSE_BYTES)
    if result.ok:
        data = result.data
        # The API returns a top-level list, but support wrapped format too
        if isinstance(data, dict) and "elems" in data:
            data = data["elems"]
        if not isinstance(data, list):
            result.ok, result.error = False, "Unexpected /api/tools response"
        result.data = data
    return result


def extract_tools_from_elements(elems: list) -> list[dict]:
    """Same rules as the original script: tools inside sections and top-level tools,
    only those with a name and a version or link."""
    tools = []

    def add(tool: dict) -> None:
        if tool.get("name") and (tool.get("version") or tool.get("link")):
            tools.append(
                {
                    "name": clean_text(tool.get("name"), MAX_NAME_CHARS),
                    "version": clean_text(tool.get("version"), MAX_VERSION_CHARS),
                    "link": clean_text(tool.get("link"), MAX_LINK_CHARS),
                    "description": clean_text(tool.get("description"), MAX_DESCRIPTION_CHARS),
                }
            )

    for elem in elems:
        if not isinstance(elem, dict):
            continue
        if elem.get("model_class") in ["ToolSection", "ToolSectionLabel"]:
            for tool in elem.get("elems") or []:
                if isinstance(tool, dict):
                    add(tool)
        else:
            add(elem)
    return tools


def fetch_genomes(session: requests.Session, base_url: str, timeout: float) -> FetchResult:
    result = fetch_json(session, api_url(base_url, "api/genomes"), timeout)
    if result.ok:
        data = result.data
        if isinstance(data, dict):
            data = data.get("genomes", data.get("data", []))
        if not isinstance(data, list):
            result.ok, result.error = False, "Unexpected /api/genomes response"
        result.data = data
    return result


def format_genome_references(genomes_data: list) -> dict:
    items = []
    for genome in genomes_data:
        if isinstance(genome, str):
            items.append({"name": clean_text(genome, MAX_NAME_CHARS)})
        elif isinstance(genome, list) and len(genome) >= 2:
            if not genome[1] == "?":  # Skip 'unspecified' entries
                items.append({"name": clean_text(genome[0], MAX_NAME_CHARS)})
        elif isinstance(genome, dict):
            name = genome.get("name") or genome.get("id") or genome.get("dbkey")
            if name:
                items.append({"name": clean_text(name, MAX_NAME_CHARS)})
    return {"references": [{"type": "genomes", "items": items}]}


# --------------------------------------------------------------------------- DNS


def hostname_of(platform_url: str) -> str:
    parsed = urlparse(platform_url if "://" in platform_url else "//" + platform_url)
    return (parsed.netloc or parsed.path).split("@")[-1].split(":")[0]


def get_ip_from_hostname(platform_url: str) -> tuple[str | None, str | None]:
    """Return (ip, error)."""
    try:
        return socket.gethostbyname(hostname_of(platform_url)), None
    except socket.gaierror as exc:
        return None, f"DNS lookup failed: {exc}"
    except Exception as exc:  # noqa: BLE001 - report, never crash the run
        return None, f"Error resolving IP: {exc}"


def is_private_ip(ip_address: str) -> bool:
    """Private, loopback and link-local addresses have no meaningful location."""
    try:
        addr = ipaddress.ip_address(ip_address)
    except ValueError:
        return False
    return addr.is_private or addr.is_loopback or addr.is_link_local


# --------------------------------------------------------------------------- geolocation

LOCATION_FIELDS = [
    "city", "region", "region_code", "country", "country_name", "country_code",
    "country_code_iso3", "country_capital", "continent_code", "in_eu", "postal",
    "latitude", "longitude", "timezone", "utc_offset", "country_calling_code",
    "currency", "currency_name", "languages", "country_area", "country_population",
]  # fmt: skip


class GeoLocator:
    """IP geolocation with the original providers and rate-limit handling.

    Thread-safe: lookups are serialised and spaced by `delay` seconds, and once a
    provider answers 429 no more lookups are made in this run. The update only
    calls this when an instance's IP is new or has changed, so a normal nightly run
    makes few or no lookups.
    """

    def __init__(self, provider: str = "ip-api.com", delay: float = 1.5, timeout: float = 10):
        self.provider = provider
        self.delay = delay
        self.timeout = timeout
        self.rate_limit_hit = False
        self.lookups = 0
        self._lock = threading.Lock()
        self._session = requests.Session()
        self.ipinfo_key = os.environ.get("IPINFO_API_KEY")

    def lookup(self, ip_address: str) -> tuple[dict | None, str | None]:
        with self._lock:
            if self.rate_limit_hit:
                return None, "Skipped: geolocation rate limit hit earlier in this run"
            time.sleep(self.delay)
            self.lookups += 1
            try:
                if self.provider == "ip-api.com":
                    return self._ip_api_com(ip_address)
                if self.provider == "ipinfo.io":
                    return self._ipinfo(ip_address)
                if self.provider == "ipapi.co":
                    return self._ipapi_co(ip_address)
                return None, f"Unknown provider: {self.provider}"
            except requests.exceptions.RequestException as exc:
                return None, f"Geolocation error: {exc}"
            except ValueError as exc:
                return None, f"Invalid geolocation response: {exc}"

    def _rate_limited(self, response: requests.Response) -> bool:
        if response.status_code == 429:
            self.rate_limit_hit = True
            return True
        return False

    def _ip_api_com(self, ip_address: str):
        # Free tier is HTTP only, 45 requests a minute, no key.
        response = self._session.get(f"http://ip-api.com/json/{ip_address}?fields=66846719", timeout=self.timeout)
        if self._rate_limited(response):
            return None, "Rate limit hit on ip-api.com"
        response.raise_for_status()
        data = response.json()
        if data.get("status") == "fail":
            return None, f"ip-api.com error: {data.get('message', 'Unknown error')}"
        return {
            "city": data.get("city"),
            "region": data.get("regionName"),
            "region_code": data.get("region"),
            "country": data.get("countryCode"),
            "country_name": data.get("country"),
            "country_code": data.get("countryCode"),
            "continent_code": data.get("continentCode"),
            "postal": data.get("zip"),
            "latitude": data.get("lat"),
            "longitude": data.get("lon"),
            "timezone": data.get("timezone"),
            "currency": data.get("currency"),
            "asn": data.get("as"),
            "org": data.get("org"),
            "version": "IPv6" if ":" in ip_address else "IPv4",
        }, None

    def _ipinfo(self, ip_address: str):
        if not self.ipinfo_key:
            return None, "IPINFO_API_KEY not configured"
        # The key goes in a header, never in the URL: request errors quote the URL, and the run
        # log is kept as a downloadable artifact where GitHub does not mask secrets.
        response = self._session.get(
            f"https://ipinfo.io/{ip_address}/json",
            headers={"Authorization": f"Bearer {self.ipinfo_key}"},
            timeout=self.timeout,
        )
        if self._rate_limited(response):
            return None, "Rate limit hit on ipinfo.io"
        response.raise_for_status()
        data = response.json()
        loc = (data.get("loc") or ",").split(",")
        return {
            "city": data.get("city"),
            "region": data.get("region"),
            "country": data.get("country"),
            "country_code": data.get("country"),
            "postal": data.get("postal"),
            "latitude": float(loc[0]) if loc[0] else None,
            "longitude": float(loc[1]) if len(loc) > 1 and loc[1] else None,
            "timezone": data.get("timezone"),
            "org": data.get("org"),
            "version": "IPv6" if ":" in ip_address else "IPv4",
        }, None

    def _ipapi_co(self, ip_address: str):
        response = self._session.get(f"https://ipapi.co/{ip_address}/json/", timeout=self.timeout)
        if self._rate_limited(response):
            return None, "Rate limit hit on ipapi.co"
        response.raise_for_status()
        data = response.json()
        if data.get("error"):
            return None, f"ipapi.co error: {data.get('reason', 'Unknown error')}"
        return data, None


# --------------------------------------------------------------------------- domains.yml


def build_domain_entry(
    platform_url: str,
    ip_address: str,
    version_data: dict | None,
    geo_data: dict | None,
    response: dict,
) -> dict:
    """Same keys and order as generate_domains_yml.py wrote, so domains.yml keeps its structure.
    `response` now carries the real status code and timing of the request."""
    entry: dict = {"platform_url": platform_url, "ip": ip_address}
    if geo_data:
        for key in ("network", "version", "asn", "org"):
            if geo_data.get(key):
                entry[key] = geo_data[key]
    if version_data:
        entry["release"] = {
            "version_major": version_data.get("version_major"),
            "version_minor": version_data.get("version_minor"),
        }
    if geo_data:
        location = {f: geo_data[f] for f in LOCATION_FIELDS if geo_data.get(f) is not None}
        if location:
            entry["location"] = location
    entry["response"] = response
    return entry


def geo_from_existing(existing_entry: dict | None, ip_address: str) -> dict | None:
    """Reuse the stored network and location when the IP has not changed."""
    if not existing_entry or existing_entry.get("ip") != ip_address or not existing_entry.get("location"):
        return None
    geo = dict(existing_entry["location"])
    for key in ("network", "version", "asn", "org"):
        if existing_entry.get(key):
            geo[key] = existing_entry[key]
    return geo
