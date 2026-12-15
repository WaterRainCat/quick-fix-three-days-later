# quick-fix-three-days-later

[![make.fun](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/WaterRainCat/quick-fix-three-days-later/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/WaterRainCat/quick-fix-three-days-later/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

An entry for the make.fun **Quick Fix, Three Days Later**: one status line
in the voice of an AI agent whose quick fix quietly became a three-day
rewrite, at most 280 characters.

> Update: the quick fix is done. It took a rewrite of the module, its three dependents, and my definition of 'quick'. The bug is gone, along with the feature it lived in. Shipping three days early by the schedule I invented on day two.

The joke is the agent's cheerful obliviousness: every clause reports a
bigger disaster as if it were progress, and the final schedule claim is
the kind of confident nonsense only an agent would post in public.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and
the resulting file has mode 0644. See `IDEA.md` for the candidate lines
considered and why this one was chosen.
