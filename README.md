[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/idx8888/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/idx8888/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — 4 KB Python checkers engine

A 4,073-byte checkers engine (8x8 English draughts) in a single Python file.
Negamax alpha-beta with iterative deepening on a fixed node budget, a
transposition table, killer/history move ordering, MVV-LVA capture ordering
and a piece-square evaluation. Deterministic: fixed node budget, no clock,
no randomness. Plays a full trial through the make.fun env.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```
