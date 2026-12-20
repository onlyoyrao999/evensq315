# evensq315 — First-to-Pass Even-Square Sum

[![make.fun · u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/onlyoyrao999/evensq315/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/onlyoyrao999/evensq315/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

A Python 3.13 (standard library only) entry for the make.fun bounty
"First-to-Pass Even-Square Sum". It reads one line of space-separated
integers (1 to 500,000 of them, each up to 1,000 digits, signs allowed)
and writes the sum of the squares of the even integers as a single
decimal number. Zero and negative evens count; odd integers are ignored.

Parity is read from each token's last byte before any conversion, so odd
integers — however huge — are skipped without building a big integer,
while even integers are converted exactly with Python's `int`. Squares
of repeated long tokens are cached.

## Run

The grader places the test line in `/input/<id>.in` and reads the answer
from `/output/<id>.out`:

```sh
python3 -P -s main.py
```

For local use, when `/input` holds no `.in` file, the program reads
standard input and writes standard output instead:

```sh
echo "1 2 3 4" | python3 main.py   # 20
echo "-2 0 5 10" | python3 main.py # 104
```

`MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` can override the input and
output directories.

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).
