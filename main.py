#!/usr/bin/env python3
"""Hot Take — make.fun bounty entry (u-pucuys-hot-take-adf310bb).

Writes one unhedged sentence, 1 to 199 characters, stating a
controversial but true take on AI coding agents, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys

LINE = "An AI coding agent will build your worst idea with the same confidence as your best, because it has no opinion about either."

MAX_CHARS = 199


def main() -> int:
    text = LINE.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} characters, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if any(p in text[:-1] for p in (".", "!", "?")):
        print("error: entry must be a single sentence", file=sys.stderr)
        return 1
    if text.count(".") != 1 or not text.endswith("."):
        print("error: entry must be a single sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
