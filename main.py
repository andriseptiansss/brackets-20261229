#!/usr/bin/env python3
"""Balanced brackets checker.

Reads the single input file in /input (``<id>.in``) and writes
``/output/<id>.out`` with one lowercase ``true``/``false`` line per
input line, saying whether that line's brackets ``()[]{}`` are
balanced and properly nested.  Every other character is ignored,
wherever it stands.

Lines are separated by single LFs only: a vertical tab, form feed,
U+0085, U+2028, U+2029 and friends are ordinary characters inside a
line, never line breaks.  Working on raw bytes makes that automatic
(and a byte-order mark, NUL bytes and look-alike brackets from other
scripts can never be mistaken for one of the six ASCII brackets,
because no byte of a multi-byte UTF-8 sequence equals an ASCII byte).
"""

import os

# Only these six bytes count.  Deleting every other byte with
# bytes.translate runs in C and hands back just the brackets of a
# line, so long lines of prose or code cost almost nothing in
# Python-level work, and the stack loop below only ever sees
# brackets (at most 40,000 of them on a line).
_NON_BRACKETS = bytes(b for b in range(256) if b not in b"()[]{}")

# Opener byte -> the closer byte that must match it.  The stack holds
# expected closers, so a closer only has to compare against the top.
# It is a plain list, never recursion, so a nest 10,800 deep is fine.
_EXPECTED = {0x28: 0x29, 0x5B: 0x5D, 0x7B: 0x7D}  # ( -> )  [ -> ]  { -> }


def is_balanced(line):
    """True when the brackets in one line (bytes, no LF) are balanced."""
    brackets = line.translate(None, delete=_NON_BRACKETS)
    if len(brackets) % 2:
        return False
    stack = []
    push = stack.append
    pop = stack.pop
    expected = _EXPECTED
    for byte in brackets:
        closer = expected.get(byte)
        if closer is not None:
            push(closer)
        elif stack and stack[-1] == byte:
            pop()
        else:
            # A closer with nothing open, or kinds crossing: ([)]
            return False
    return not stack


def solve(data):
    """Whole input file (bytes) -> whole output file (bytes)."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The trailing LF ends the last line; it does not start a new
        # one.  Dropping only this final piece keeps genuinely empty
        # lines intact, including an empty first or last line (a file
        # ending in two LFs keeps one empty line at the end).
        lines.pop()
    answers = [b"true" if is_balanced(line) else b"false" for line in lines]
    return b"\n".join(answers) + b"\n"


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")] or names
    if not inputs:
        return
    name = inputs[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
