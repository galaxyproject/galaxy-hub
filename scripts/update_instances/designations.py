"""Read content/usegalaxy/designations.csv and match instances to its rows.

This module only reads the file. designations.csv is never modified by this code.

Matching rules are the ones from the original generate_directory_matches_csv.py:
hosts must be equal, and a CSV path must equal or prefix the platform path. When
several rows match, the longest path wins (the original skipped those).
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse


def designations_path(galaxy_hub_path: Path) -> Path:
    return Path(galaxy_hub_path) / "content" / "usegalaxy" / "designations.csv"


def normalize_host_and_path(value: str | None) -> tuple[str | None, str | None]:
    if not value:
        return (None, None)
    s = value.strip().strip("\"'")
    parsed = urlparse(s if "://" in s else "//" + s)
    host = (parsed.netloc or parsed.path or "").lower()
    host = host.split("@")[-1].split(":")[0]
    path = (parsed.path or "").rstrip("/") if parsed.netloc else ""
    return host, path


def is_domain_match(csv_value: str, platform_url: str) -> bool:
    csv_host, csv_path = normalize_host_and_path(csv_value)
    plat_host, plat_path = normalize_host_and_path(platform_url)
    if not csv_host or not plat_host or csv_host != plat_host:
        return False
    if not csv_path:
        return True
    return plat_path == csv_path or plat_path.startswith(csv_path + "/")


@dataclass
class Designation:
    url: str
    operative: str
    tier: str
    referenced_directory: str


def load_designations(galaxy_hub_path: Path) -> list[Designation]:
    path = designations_path(galaxy_hub_path)
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return [
            Designation(
                url=(row.get("URL") or "").strip(),
                operative=(row.get("Operative") or "").strip(),
                tier=(row.get("Tier") or "").strip(),
                referenced_directory=(row.get("Referenced_Directory") or "").strip(),
            )
            for row in csv.DictReader(handle)
        ]


def match_designation(designations: list[Designation], urls: list[str | None]) -> Designation | None:
    """Best designation row for any of the instance's URLs (longest matching path first)."""
    best: tuple[int, Designation] | None = None
    for url in urls:
        if not url:
            continue
        for row in designations:
            if row.url and is_domain_match(row.url, url):
                score = len(normalize_host_and_path(row.url)[1] or "")
                if best is None or score > best[0]:
                    best = (score, row)
        if best:
            return best[1]
    return None


def is_operative(row: Designation | None) -> bool:
    """Instances missing from designations.csv count as operative, as on the map today."""
    return row is None or row.operative != "0"


def instance_key(row: Designation | None, platform_url: str | None) -> str:
    """The key the Register and dashboard join on: the designations.csv URL, or host/path."""
    if row and row.url:
        return row.url
    host, path = normalize_host_and_path(platform_url)
    return f"{host}{path}" if host else ""
