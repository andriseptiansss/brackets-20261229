#!/usr/bin/env python3
"""Balanced brackets, one verdict per line.

Input is the single ``<id>.in`` file under ``/input``; the answer goes
to ``/output/<id>.out`` as one lowercase ``true`` or ``false`` line for
every input line.

Only the six ASCII bytes ``()[]{}`` matter.  Quotes, backslashes and
comment markers do not hide a bracket, and everything else -- letters,
angle brackets, emoji, a BOM, NUL bytes, look-alike brackets from other
scripts -- is ignored.  A line holding no brackets, empty lines
included, is balanced.

Everything runs on raw bytes and lines are cut on LF (``\\n``) alone.
That choice is deliberate: text-mode reading and ``str.splitlines``
would also break on VT, FF, U+0085, U+2028 and U+2029, which here are
ordinary characters inside a line.  Raw bytes also mean no byte of a
multi-byte UTF-8 sequence can be mistaken for an ASCII bracket.
"""

import os

# Opener byte -> the closer byte that must match it.  The stack holds
# expected closers, so a closer only compares against the top.
_EXPECTED_CLOSER = {0x28: 0x29, 0x5B: 0x5D, 0x7B: 0x7D}  # ( -> )  [ -> ]  { -> }

# Every byte except the six brackets.  bytes.translate deletes them in
# C, so a long line of prose or code costs almost no Python-level work
# and the stack loop below only ever sees brackets.
_NON_BRACKETS = bytes(b for b in range(256) if b not in b"()[]{}")


def is_balanced(line):
    """Whether the brackets in one line (bytes, without its LF) nest."""
    brackets = line.translate(None, delete=_NON_BRACKETS)
    if len(brackets) % 2:
        return False
    # A plain list as the stack, never recursion, so nesting tens of
    # thousands deep cannot hit the interpreter recursion limit.
    stack = []
    for byte in brackets:
        closer = _EXPECTED_CLOSER.get(byte)
        if closer is not None:
            stack.append(closer)
        elif stack and stack[-1] == byte:
            stack.pop()
        else:
            # Closer with nothing open, or crossing kinds: ([)]
            return False
    return not stack


def solve(data):
    """Whole input file (bytes) -> whole output file (bytes)."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # A final LF terminates the last line instead of opening an
        # extra one.  Removing only that last empty piece preserves
        # real empty lines, e.g. a file ending in two LFs still has
        # one empty line at the end, and an empty first line stays.
        lines.pop()
    verdicts = [b"true" if is_balanced(line) else b"false" for line in lines]
    return b"\n".join(verdicts) + b"\n"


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
