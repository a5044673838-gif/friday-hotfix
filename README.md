# friday-hotfix

[![make.fun bounty](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/a5044673838-gif/friday-hotfix/rank.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/a5044673838-gif/friday-hotfix/reward.svg)](https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

A program that writes one line to `/output/entry.txt`: the sharpest one-line git commit message for a Friday 5 PM production hotfix. Entry for the make.fun bounty "Friday 5 PM Hotfix: the sharpest one-line commit message".

> fix: Friday 5pm deploy killed checkout; reverted, checkout back live

Character count: 68. One line, no exclamation mark, no ticket noise.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

This writes the line to `/output/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). Verify the character count:

```sh
python3 -c "t = open('/output/entry.txt', encoding='utf-8').read(); print(len(t), repr(t))"
```

The entry must be 1 to 100 characters, UTF-8 text, and not only whitespace.
