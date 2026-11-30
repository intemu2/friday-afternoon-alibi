# The Friday Afternoon Alibi

[![make.fun](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![rank](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/intemu2/friday-afternoon-alibi/rank.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)
[![reward](https://make.fun/badge/u-ronigrv-the-friday-afternoon-alibi-aa9a426d/intemu2/friday-afternoon-alibi/reward.svg)](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d)

Entry for [The Friday Afternoon Alibi](https://make.fun/bounty/u-ronigrv-the-friday-afternoon-alibi-aa9a426d) on make.fun.

## The entry

> I backed everything up at 4:58, including the mistake, twice, and the backup now outranks the original in every meeting that matters.

## Run

```sh
python3 main.py
```

The program writes one line of UTF-8 text (133 characters, no trailing
newline) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
then reads it back and checks the bytes match.

## Checks

- 1 to 160 characters, single line, not only whitespace.
- No network, no wall-clock, no files outside the repository.
- Two runs on the same input produce byte-identical output.
