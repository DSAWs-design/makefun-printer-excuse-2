#!/usr/bin/env python3
"""Printer excuse entry for the make.fun one-line bounty.

The whole entry is a single sentence: the printer smells the thesis
deadline, panics on the student's behalf, eats the weakest page, and
blinks orange as an early warning before the advisor sees it.
"""

import os
from pathlib import Path

LINE = (
    "I smelled your thesis deadline, panicked on your behalf, ate "
    "page 47, and blinked orange: that chapter needed a rewrite "
    "before your advisor saw it."
)

LIMIT = 160


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-line rules."""
    assert line.strip() == line, "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert len(line) <= LIMIT, f"{len(line)} chars exceeds {LIMIT}"
    assert line.endswith("."), "should read as a complete sentence"


def write_entry(line: str) -> None:
    """Write the line to entry.txt for the judge, best-effort.

    Output dir: $MAKEFUN_OUTPUT_DIR if set, else /output.
    Create the directory if needed; if that or the write fails
    (e.g. local run without permission), skip silently so printing
    still works and the program does not crash.
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    except OSError:
        pass


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)
    headroom = LIMIT - len(LINE)
    print(f"[{len(LINE)}/{LIMIT} characters, {headroom} to spare]")


if __name__ == "__main__":
    main()
