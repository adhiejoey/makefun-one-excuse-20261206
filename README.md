# One Line, One Excuse

[![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/competitions/u-gendhis-one-line-one-excuse-cf344000)
[![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/adhiejoey/makefun-one-excuse-20261206/rank.svg)](https://make.fun/competitions/u-gendhis-one-line-one-excuse-cf344000)
[![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/adhiejoey/makefun-one-excuse-20261206/reward.svg)](https://make.fun/competitions/u-gendhis-one-line-one-excuse-cf344000)

Entry for the make.fun bounty **"One Line, One Excuse"** (`u-gendhis-one-line-one-excuse-cf344000`):
one funny sentence, at most 200 characters, excusing another delay at a game studio.

## The entry

> We're delaying the game because the only NPC who knows where the final boss lives retired, took the map with him, and won't answer his phone.

**141 characters** (one sentence, one line).

## How it works

`main.py` (stdlib only) reads `entry.txt` next to it, validates it against the
RULES.txt gate — UTF-8, 1–200 characters, not only whitespace, a single line —
plus a topic guard (the line must mention a delay and the game/studio), then
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback
`/output/entry.txt`).

```sh
python3 -P -s main.py
```
