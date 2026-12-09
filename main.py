#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.

Writes one line (128 chars, within the 1-200 gate) describing our cat
Biscuit to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Stdlib only, deterministic, no network. The line is written exactly,
with no trailing newline.
"""
import os

LINE = "Every night at nine, Biscuit drops the same red hair tie at my feet, then waits by the door like the delivery is my problem now."

# Gate guard (competition gate: entry.txt must be UTF-8 text of 1-200
# characters, not only whitespace). The line text itself is untouched.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line fails the 1-200 char gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
