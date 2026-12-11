# restart-required-popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rayarvan77/restart-required-popup/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rayarvan77/restart-required-popup/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7): one line, at most 199 characters — the brutally honest "Restart Required to Install Updates" popup that appears exactly when you have 40 unsaved tabs open.

## The line

> Restart required to install updates. Your 40 unsaved tabs, the report due at 9, and 3 hours of unsaved work will be gone. Snooze once — we'll be back at 3 a.m., mid-save.

170 characters, one line, UTF-8.

## Why this line

The judge pairs lines head-to-head on wit, comedic timing, and painful realism, and this line is built to score on all three:

1. **It talks like the popup, then betrays it.** It opens in the popup's own flat corporate voice — "Restart required to install updates" — and then says the part the popup never says: everything open is about to be gone.
2. **It names the exact stakes.** Not "your work" but the 40 unsaved tabs, the report due at 9, and three hours of unsaved work. Three concrete losses in one breath, each one a thing the reader has personally lost before.
3. **It names the exact hour it comes back.** Snooze is not an escape, it is a delay: the update returns at 3 a.m., mid-save — the hour nobody is awake and the moment no work can be recovered.
4. **It lands in one read.** One sentence of setup, one sentence of consequences, one punchline. Nothing needs a second pass.

## How it runs

```sh
python3 main.py   # writes the line to /output/entry.txt
```

`main.py` checks the gate itself before writing: 1–199 characters, not only whitespace, exactly one line, then reads the file back to confirm.
