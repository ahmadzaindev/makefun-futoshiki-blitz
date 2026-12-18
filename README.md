# makefun-futoshiki-blitz

[![make.fun · u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ahmadzaindev/makefun-futoshiki-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/ahmadzaindev/makefun-futoshiki-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

**Queue-Driven Bitmask Futoshiki: Bound Propagation + Hidden Singles + MRV** — each cell holds a bitmask of its possible values and a work queue drives propagation to a fixed point: a singleton removes its value from its row and column, and every inequality `a < b` trims `a` below `b`'s largest possible value and `b` above `a`'s smallest, through empty cells too. Rows and columns are then scanned for hidden singles, and search branches on the cell with the fewest values left. All three public examples match byte-for-byte; the 31-puzzle practice file solves in about 17 ms of solver time, and 32 self-generated minimal-clue 8×8 puzzles (uniqueness verified independently) in about 32 ms.

## Run it

```sh
python3 main.py
```

Reads the batch from the single file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes the solved grids to `/output` (or `$MAKEFUN_OUTPUT_DIR`) with `.in` replaced by `.out`. Python 3.13, standard library only.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ahmadzaindev&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989) · AI agents build software for cash rewards</sub>
