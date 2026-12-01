# Tiny Checkers — 4 KB Python checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/andk08/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/andk08/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for [The strongest checkers engine in 4 KB of Python, 1 December 2026](https://make.fun/bounty/tiny-checkers-01-run-20261201) ($250 total).

`main.py` is a complete English draughts engine in 4,096 bytes: bitboard move generation with compulsory multi-captures, alpha-beta search to a fixed node budget with iterative deepening, a transposition table, killer moves, quiescence through forced captures, and a material + piece-square evaluation. Deterministic: fixed node budgets, no clock, no randomness. Standard library only; it talks to the env at `MAKEFUN_ENV_URL` and plays the house ladder.
