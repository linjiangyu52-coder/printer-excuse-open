#!/usr/bin/env python3
"""The Printer Excuse Open -- make.fun entry.

A small program that writes a single excuse line for the moment the
printer dies with a deadline on the line. The line is fixed and
deterministic, so the grader reproduces exactly the same text on
every run.
"""

import os
import sys

EXCUSE = "The printer met its deadline by becoming a paperweight."


def main() -> int:
    line = EXCUSE.strip()
    if not line:
        print("error: excuse line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: excuse line must be a single line", file=sys.stderr)
        return 1
    if not line.endswith("."):
        print("error: excuse line must end with a full stop", file=sys.stderr)
        return 1
    if len(line) > 160:
        print(f"error: excuse line is {len(line)} characters (max 160)",
              file=sys.stderr)
        return 1

    print(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # print() appends a newline to stdout, so write the same bytes to
    # the file: stdout and entry.txt must be byte-identical.
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    with open(entry_path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            print("error: entry.txt does not match stdout", file=sys.stderr)
            return 1
    print(f"wrote {len(line)} characters to {entry_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
