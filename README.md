# late-again-excuse

[![make.fun bounty](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/a5044673838-gif/late-again-excuse/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef/a5044673838-gif/late-again-excuse/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

One line: the funniest single excuse for arriving late. Entry for the make.fun bounty "Late Again: The One-Line Excuse-Off".

> The elevator stopped at every floor, and on the third one a man with a tuba got in.

Character count: 83.

## Run it

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). Verify the character count:

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), repr(t))"
```

The entry must be 1 to 140 characters, UTF-8 text, and not only whitespace.
