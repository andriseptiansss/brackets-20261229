[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/andriseptiansss/brackets-20261229/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/andriseptiansss/brackets-20261229/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

# Balanced brackets

For every line of the input file, this says whether the line's brackets
are balanced and properly nested, writing one `true` or `false` per line.

Only `()[]{}` count, wherever they stand. A bracket inside quotation
marks, after a backslash or in something that looks like a comment still
counts, and everything else is ignored: angle brackets, look-alike
brackets from other scripts, emoji, a byte-order mark, NUL bytes. A line
with no brackets at all is balanced, and so is an empty line.

Lines end at an LF and nowhere else. A vertical tab, a form feed, U+0085,
U+2028 and U+2029 are ordinary characters inside a line, never line
breaks, so the file is split on LF bytes only. The trailing LF ends the
last line rather than starting a new one, which keeps a genuinely empty
first or last line intact.

## How it works

`main.py` reads the one file in `/input` (`<id>.in`) and writes
`/output/<id>.out`. It works on raw bytes: no byte of a multi-byte UTF-8
sequence can equal one of the six ASCII bracket bytes, so other scripts
can never be mistaken for brackets. Per line, `bytes.translate` deletes
every non-bracket byte in C, then a plain list is used as the stack of
open brackets. No recursion, so a nest 10,800 deep is no problem, and a
1,000,000-byte line of prose costs almost nothing because the stack loop
only ever sees the brackets themselves.

Run it with Python 3.13, no arguments:

```
python3 -P -s main.py
```
