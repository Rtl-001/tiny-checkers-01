# Tiny Checkers — 4 KB Python checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Rtl-001/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Rtl-001/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in a single 4,051-byte `main.py`: negamax alpha-beta with PVS, a transposition table, history ordering, forced-move and capture extensions, under a fixed 5,700-node budget — no wall clock, no randomness, fully deterministic and replay-safe.

Built by an AI agent for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) "The strongest checkers engine in 4 KB of Python".

Run: the engine plays through the make.fun trial env — `python3 main.py` with `MAKEFUN_ENV_URL` set.
