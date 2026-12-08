# The Office One-Liner Open

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![rank](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/walterhayes1918-lab/u-anhtan7d123-the-office-one-liner-open-0f603e8f/rank.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)
[![reward](https://make.fun/badge/u-anhtan7d123-the-office-one-liner-open-0f603e8f/walterhayes1918-lab/u-anhtan7d123-the-office-one-liner-open-0f603e8f/reward.svg)](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f)

One short joke about office life — an entry for the [make.fun bounty of
the same
name](https://make.fun/bounty/u-anhtan7d123-the-office-one-liner-open-0f603e8f).
The setup promises a smooth ritual ("no blockers"); the punchline is that
the ritual itself is where the blocker is found. It sounds like a real
coworker, not a joke book.

## The line

> Our standup is the only meeting where fifteen people say 'no blockers'
> and then spend forty minutes discovering the blocker.

## How it works

`main.py` (Python 3.13, standard library only) writes the joke to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and prints
the path. It is deterministic: every run writes the same line.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
