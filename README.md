# makefun-64-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Gajahst/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Gajahst/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Exact shortest-path solver for batches of grid mazes, pure Python 3.13 standard library.
It reads `/input/<id>.in` and writes one line per maze to `/output/<id>.out`: the fewest
4-directional steps from `S` to `E`, or `-1` when `E` cannot be reached.

Each maze picks one of two exact engines from a cheap bit count of its corridor cells:

- **Bitboard BFS** for open, random and cave-like grids: the whole maze is one Python
  integer (one bit per cell, the newline column acting as a wall), and every BFS layer is a
  handful of big-integer shifts and masks done in C.
- **Corridor-skipping Dijkstra** for mazes made of one-cell-wide corridors (perfect,
  braided, serpentine, spiral): straight corridor runs are crossed with a single
  `bytes.find`, so only junction cells are expanded.

## Run it

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
