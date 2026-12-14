#!/usr/bin/env python3
"""Life With AI — one-line entry (<=140 chars).

Angle: a reminder chain where the AI reminds itself to remind me,
until both of us get pinged and neither remembers why.
No arguments; writes /output/entry.txt (OUTPUT_PATH overrides).
"""
import os
from pathlib import Path

ENTRY = "My AI set a reminder to remind me to set a reminder — now we both get pinged, and neither of us remembers why."


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
