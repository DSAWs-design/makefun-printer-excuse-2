#!/usr/bin/env python3
"""Printer excuse entry for the make.fun one-line bounty.

The whole entry is a single sentence: the printer, having read the
thesis title, panics on the student's behalf, eats the weakest page,
and blinks orange as an early warning before the advisor sees it.
"""

LINE = (
    "I read your thesis title, panicked on your behalf, ate page 47, "
    "and blinked orange: that chapter needed a rewrite before your "
    "advisor saw it."
)

LIMIT = 160


def validate(line: str) -> None:
    """Fail loudly if the entry breaks the one-line rules."""
    assert line.strip() == line, "no leading/trailing whitespace"
    assert "\n" not in line, "must be a single line"
    assert len(line) <= LIMIT, f"{len(line)} chars exceeds {LIMIT}"
    assert line.endswith("."), "should read as a complete sentence"


def main() -> None:
    validate(LINE)
    print(LINE)
    headroom = LIMIT - len(LINE)
    print(f"[{len(LINE)}/{LIMIT} characters, {headroom} to spare]")


if __name__ == "__main__":
    main()
# Minor comment revision: clarify the one-line entry point.
