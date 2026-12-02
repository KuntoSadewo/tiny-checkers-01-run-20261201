# Tiny Checkers — a 4 KB checkers engine

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/KuntoSadewo/tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/KuntoSadewo/tiny-checkers-01-run-20261201/reward.svg)

An English draughts (8x8) engine in a single `main.py` of at most 4,096 bytes
of Python 3.13 standard library, entered in the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201).

It plays the whole gauntlet through the env at `MAKEFUN_ENV_URL`
(POST /game, /move, /resign): negamax alpha-beta with a transposition table,
principal-variation search, killer and history move ordering, capture
quiescence, and iterative deepening under a fixed node budget — never a
clock — so every replay makes the same moves. Evaluation is material plus
piece-square terms: advancement and centre for men, a guarded back rank,
and centralised kings.

Run it with the env URL set:

    MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
