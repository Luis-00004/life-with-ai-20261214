#!/usr/bin/env python3
"""Life With AI — one-line entry (<=140 chars).

Angle: a reminder chain with follow-through — my assistant reminded
me, I reminded it back, and now the reminder has its own reminder.
No arguments; writes /output/entry.txt (OUTPUT_PATH overrides).
"""
import os
from pathlib import Path

ENTRY = "My assistant reminded me, I reminded it back, and now the reminder has a reminder with better follow-through than me."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
