#!/usr/bin/env python3
"""Validate LOTR mod script files for balanced braces and duplicate event IDs."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
TEXT_DIRS = ["common", "events", "history"]
EVENT_ID_RE = re.compile(r"^\s*(lotr\.\d+)\s*=\s*\{", re.MULTILINE)


def check_braces(path: Path) -> list[str]:
    errors = []
    depth = 0
    for lineno, raw in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        line = raw.split("#", 1)[0]
        depth += line.count("{") - line.count("}")
        if depth < 0:
            errors.append(f"{path.relative_to(ROOT)}:{lineno}: unexpected closing '}}'")
            depth = 0
    if depth != 0:
        errors.append(f"{path.relative_to(ROOT)}: unclosed '{{' (depth={depth})")
    return errors


def main() -> int:
    errors: list[str] = []
    seen_events: dict[str, Path] = {}

    for d in TEXT_DIRS:
        base = ROOT / d
        if not base.exists():
            continue
        for path in sorted(base.rglob("*.txt")):
            errors.extend(check_braces(path))
            if d == "events":
                text = path.read_text(encoding="utf-8", errors="replace")
                for match in EVENT_ID_RE.finditer(text):
                    ev_id = match.group(1)
                    if ev_id in seen_events:
                        errors.append(
                            f"Duplicate event id {ev_id}: {path.relative_to(ROOT)} and {seen_events[ev_id].relative_to(ROOT)}"
                        )
                    else:
                        seen_events[ev_id] = path

    if errors:
        print("Validation errors found:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"Validation passed ({len(seen_events)} unique event IDs checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
