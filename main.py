#!/usr/bin/env python3
"""Bitcoin next Friday: one number, one reason — a make.fun entry.

The bounty wants a single line: a price call for next Friday plus the
reasoning behind it, inside 160 characters. The call lives here as a
constant; the script validates it and writes entry.txt into the directory
named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

LIMIT = 160  # characters, per the bounty gate

CALL = (
    "$49,840 next Friday: the $45,649 capitulation wick and Fear & Greed "
    "at 7 mark exhaustion, so short-covering reclaims $48k before sellers "
    "reload at $50k."
)


def entry_line() -> str:
    line = CALL.strip()
    assert "\n" not in line, "the call must fit on one line"
    assert 1 <= len(line) <= LIMIT, f"{len(line)} chars, limit {LIMIT}"
    return line


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = entry_line()
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(f"entry.txt: {len(line)}/{LIMIT} chars")


if __name__ == "__main__":
    main()
