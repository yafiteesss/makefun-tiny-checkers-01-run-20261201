# makefun-tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yafiteesss/makefun-tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yafiteesss/makefun-tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in Python that fits in 4,096 bytes. It plays the make.fun house gauntlet through the env at `MAKEFUN_ENV_URL`: `POST /game` serves the game in play, `POST /move` plays a move (`c3d4`, `a3c5e7`).

How it plays: 32-square bitboards, negamax alpha-beta with principal-variation search and a transposition table, iterative deepening to a fixed node budget (15,000 nodes a move), capture extension past every forced jump, masked move generation that skips the jump search for pieces with no enemy neighbour, and move ordering by transposition-table move, captures (most pieces first), crowning, killer moves and a history table. Evaluation is material (man 100, king 200) plus piece-square terms (advance, centre, back-rank guard) and a trade term that rewards being ahead as pieces come off. The search runs to a fixed node count, never to a clock, so a replay plays the same moves.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

Python 3.13, standard library only. License: MIT.

<sub>Entered on [make.fun](https://make.fun/?ref=tgs239he&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
