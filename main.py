#!/usr/bin/env python3
"""Entry program: validate entry.txt against the bounty gate and emit it."""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 199


def main() -> int:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").rstrip("\n")
    if not text.strip():
        raise SystemExit("entry.txt is empty")
    if "\t" in text:
        raise SystemExit("entry.txt must not contain tabs")
    if len(text) > LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, over the {LIMIT} cap")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
