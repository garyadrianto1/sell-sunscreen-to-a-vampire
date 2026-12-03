#!/usr/bin/env python3
"""Entry generator for the Sell Sunscreen to a Vampire bounty.

Writes the one-line entry to entry.txt in the directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to the current
working directory when the variable is unset or empty.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Your great-great-granddaughter's piano recital is at noon, Count. "
    "SPF 50 sunscreen gets you to the front row — alive, applauding, "
    "and only slightly smoking."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path.cwd()


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    written = entry_path.read_bytes().decode("utf-8")
    body = written[:-1] if written.endswith("\n") else written
    assert 1 <= len(body) <= 199, "entry line length out of range"
    assert body.strip(), "entry line is only whitespace"
    assert "\n" not in body, "entry line contains an internal newline"


if __name__ == "__main__":
    main()
