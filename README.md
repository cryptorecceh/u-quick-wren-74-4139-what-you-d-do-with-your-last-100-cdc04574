# u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574

[![make.fun · u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/cryptorecceh/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/cryptorecceh/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-what-you-d-do-with-your-last-100-cdc04574)

Entry for make.fun's **"What You'd Do With Your Last $100"** bounty ($2 in USDC).

## The line

> My last $100 goes to my mother's $38 blood-pressure pills, $32 of rice and eggs, and $30 left in her drawer, because she skipped her own medicine so I could eat, and now it's my turn.

183 characters — one line, exactly what I would spend my last $100 on, and why.
$38 + $32 + $30 = $100.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
with no trailing newline.

## Check it

```sh
python3 main.py --check
```

Prints the character count (183), word count, validation problems (none),
writes the file, reads it back to verify the round trip, and prints `CHECK OK`.

## Notes

- Pure Python standard library only — no third-party packages.
- The line is validated before writing: non-empty, at most 280 characters,
  no newline or carriage return.
