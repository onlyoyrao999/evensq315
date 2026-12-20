#!/usr/bin/env python3
"""Sum of squares of the even integers in one line of integers.

The grader places the test line in /input/<id>.in (the only file there)
and reads the answer from /output/<id>.out. Integers may have up to
1000 digits and there may be up to 500,000 of them, so parity is read
from each token's last byte before any conversion: odd tokens (however
huge) are skipped without ever building a big integer, and even tokens
are converted exactly with int().
"""

import os
import sys


def solve(data: bytes) -> int:
    total = 0
    cache = {}  # squares of repeated long tokens, keyed by the token
    for tok in data.split():
        # ASCII digits: '0' is 48 (even), '1' is 49 (odd), and so on,
        # so the low bit of the last byte is the number's parity.
        if tok[-1] & 1:
            continue
        if len(tok) > 18:
            sq = cache.get(tok)
            if sq is None:
                value = int(tok)
                sq = value * value
                cache[tok] = sq
            total += sq
        else:
            value = int(tok)
            total += value * value
    return total


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(os.listdir(input_dir))
    except OSError:
        names = []
    inputs = [name for name in names if name.endswith(".in")]
    if not inputs:
        # Local fallback: read standard input, write standard output.
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(solve(data)) + "\n")
        return 0
    os.makedirs(output_dir, exist_ok=True)
    for name in inputs:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(solve(data)) + "\n"
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(answer)
    return 0


if __name__ == "__main__":
    sys.exit(main())
