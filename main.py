#!/usr/bin/env python3
"""Restart Required entry: validate the honest popup line and emit it.

The bounty gate is one plain-text line of at most 199 characters.
This program reads entry.txt beside itself, checks every gate rule,
and writes the line to /output/entry.txt for the pairwise judge.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 199


def load_entry() -> str:
    raw = (HERE / "entry.txt").read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("entry.txt must not start with a UTF-8 BOM")
    return raw.decode("utf-8").rstrip("\n")


def validate(text: str) -> list[str]:
    problems = []
    if not text.strip():
        problems.append("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "\t" in text:
        problems.append("entry must not contain tabs")
    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if len(text) > LIMIT:
        problems.append(f"entry is {len(text)} chars, over the {LIMIT} cap")
    return problems


def main() -> int:
    text = load_entry()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
