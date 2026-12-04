[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nexttraders/tiny-checkers-nexttraders/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nexttraders/tiny-checkers-nexttraders/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers-nexttraders — v10

Deterministic 4 KB checkers engine (Python 3.13 stdlib only) for the make.fun tiny-checkers bounty.

Design: bitboard, negamax alpha-beta with PVS + LMR (r=1), transposition table with TT-move-first ordering, capture quiescence (cap 6 plies), iterative deepening to a fixed node budget, max depth 9. Eval: man 100 / king 175 + piece-square tables + trade term.

v10 = v9-b25 with node budgets x2.75 (12375/19250/27500/33000). Five local grade-local trials (process driver, CPython 3.13.18): Elo 1266 / 1204 / 1233 / 1235 / 1170 — mean 1221.6, replay byte-for-byte in all five. The budget curve peaks sharply at 2.75x (2x 1203.3, 2.25x 1190, 2.5x 1203.0, 2.75x 1221.6, 3x 1147.5). Eval tuning on top of b25 is exhausted (five tweaks screened, none survived grade-local); r=2 fails at every budget tried.

One trial (t2) showed inflated wall times (think 308s, live 385s) during a morning of VM CPU throttling; the following trials were clean (think 158s / 154s), and the t2 replay (206s) stayed inside the clock.

v8 (same design family) scored 1,272 Elo on the server practice board (#374). The top-46 final cutoff is ~1,490, so this entry is a second ticket at a slightly better strength, not a final contender.
