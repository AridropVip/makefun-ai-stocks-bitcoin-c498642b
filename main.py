#!/usr/bin/env python3
"""One-line call: Bitcoin versus AI stocks over the coming year."""

import os
from pathlib import Path

LINE = (
    "Over the next 12 months Bitcoin beats AI stocks: scarcity needs no "
    "earnings call, while AI valuations must be re-earned every quarter."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 180, len(line)
    assert "Bitcoin" in line and "AI stocks" in line
    assert "12 months" in line
    assert "beats" in line and ":" in line  # one winner, then the reason
    assert "\n" not in line.strip()


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
