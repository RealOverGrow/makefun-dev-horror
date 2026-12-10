# The One-Sentence Dev Horror Story

![make.fun](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9.svg)
![rank](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/RealOverGrow/makefun-dev-horror/rank.svg)
![reward](https://make.fun/badge/u-pad1221-the-one-sentence-dev-horror-story-767a61c9/RealOverGrow/makefun-dev-horror/reward.svg)

One horror story for developers, 200 characters or fewer, in a single sentence.

## The line

> Dan pushed a hotfix from the airport Wi-Fi at gate B12, watched the deploy bar turn green, and then read the alert: every user's password reset link now pointed at his own inbox.

## How it works

`main.py` (Python, no dependencies, no network) holds the line, asserts the
gate before writing anything — 1 to 200 characters, not only whitespace,
exactly one sentence — then writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Gate check: 178 characters, 1 sentence, valid.

## Bounty

[The One-Sentence Dev Horror Story](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9) — $2, make.fun.
