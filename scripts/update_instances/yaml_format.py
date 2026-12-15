"""Write YAML in the layout the Galaxy Hub's content/use/*.yml files already use.

The existing files use 4-space indentation, list items indented under their key
("    - name: ..."), double quotes where quoting is needed, and no line folding.
PyYAML's own dumper cannot produce that layout, so this small emitter does it for
the simple shapes the instance update writes (dicts, lists, scalars). The *structure* of
the data is never changed here; only whitespace and quoting are chosen.
"""

from __future__ import annotations

import json
from typing import Any

import yaml

INDENT = 4


def _scalar(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    text = str(value)
    if text == "":
        return '""'
    # Let PyYAML decide whether the plain form would be read back as the same string
    # (YAML 1.1 rules, so "ON", "NO", "25.0" and dates stay quoted as they are today).
    dumped = yaml.safe_dump(text, default_flow_style=True, width=10**9, allow_unicode=True)
    dumped = dumped.rstrip("\n")
    if dumped.endswith("\n..."):
        dumped = dumped[: -len("\n...")]
    if dumped.startswith(("'", '"')) or "\n" in dumped:
        return json.dumps(text, ensure_ascii=False)
    return dumped


def _emit(value: Any, indent: int, lines: list[str]) -> None:
    pad = " " * indent
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(item, dict) and item:
                lines.append(f"{pad}{key}:")
                _emit(item, indent + INDENT, lines)
            elif isinstance(item, list) and item:
                lines.append(f"{pad}{key}:")
                _emit(item, indent + INDENT, lines)
            elif isinstance(item, dict):
                lines.append(f"{pad}{key}: {{}}")
            elif isinstance(item, list):
                lines.append(f"{pad}{key}: []")
            else:
                lines.append(f"{pad}{key}: {_scalar(item)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict) and item:
                sub: list[str] = []
                _emit(item, indent + 2, sub)
                first = sub[0][indent + 2 :]
                lines.append(f"{pad}- {first}")
                lines.extend(sub[1:])
            elif isinstance(item, list) and item:
                sub = []
                _emit(item, indent + 2, sub)
                lines.append(f"{pad}- {sub[0][indent + 2:]}")
                lines.extend(sub[1:])
            else:
                lines.append(f"{pad}- {_scalar(item)}")
    else:
        lines.append(f"{pad}{_scalar(value)}")


def dumps(data: dict) -> str:
    """Return `data` as Hub-style YAML text."""
    lines: list[str] = []
    _emit(data, 0, lines)
    return "\n".join(lines) + "\n"


def write(path, data: dict) -> bool:
    """Write `data` to `path` if the text changed. Returns True when the file was written."""
    from pathlib import Path

    path = Path(path)
    text = dumps(data)
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def load(path) -> Any:
    from pathlib import Path

    path = Path(path)
    if not path.exists():
        return None
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)
