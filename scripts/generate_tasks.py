#!/usr/bin/env python3
"""Generate a small JSON index of portfolio tasks from repository Markdown files."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASK_DIRS = (ROOT / "tasks" / "active", ROOT / "tasks" / "done")
STATUS_BY_DIR = {"active": "Aktif", "done": "Selesai"}


def first_value(text: str, heading: str) -> str:
    match = re.search(
        rf"^##\s+{re.escape(heading)}\s*$\s*(.*?)(?=^##\s+|\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    if not match:
        return ""
    return " ".join(line.strip() for line in match.group(1).splitlines() if line.strip())


def checklist_summary(text: str) -> tuple[int, int]:
    match = re.search(
        r"^##\s+Kriteria penerimaan\s*$\s*(.*?)(?=^##\s+|\Z)",
        text,
        flags=re.MULTILINE | re.DOTALL,
    )
    section = match.group(1) if match else ""
    checks = re.findall(r"^- \[([ xX])\]", section, flags=re.MULTILINE)
    return sum(1 for value in checks if value.lower() == "x"), len(checks)


def main() -> None:
    tasks: list[dict[str, object]] = []
    for directory in TASK_DIRS:
        for path in sorted(directory.glob("*.md")):
            text = path.read_text(encoding="utf-8")
            title_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
            objective = first_value(text, "Tujuan")
            completed, total = checklist_summary(text)
            tasks.append(
                {
                    "title": html.unescape(title_match.group(1).strip()) if title_match else path.stem,
                    "objective": html.unescape(objective),
                    "status": STATUS_BY_DIR[directory.name],
                    "progress": completed,
                    "checks": total,
                    "file": path.relative_to(ROOT).as_posix(),
                }
            )

    active = sum(1 for task in tasks if task["status"] == "Aktif")
    done = len(tasks) - active
    output = {
        "tasks": tasks,
        "summary": {"active": active, "done": done, "total": len(tasks)},
    }
    target = ROOT / "data" / "tasks.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Generated {target.relative_to(ROOT)}: {len(tasks)} task(s)")


if __name__ == "__main__":
    main()
