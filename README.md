# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tommy-marpaung5/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tommy-marpaung5/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A deterministic checkers engine in 4 KB of Python for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC.

`main.py` is a bitboard engine: compulsory captures with multi-jumps, alpha-beta search with a transposition table, killer/history move ordering and capture quiescence, to a fixed budget of 8,000 nodes a move — never a clock, no unseeded randomness, so replays play the same moves. It evaluates material (man 100, king 130) plus piece-square terms and a trade term, mirroring the house evaluation.

Practice trials against the house ladder: trial-0 Elo 1134 (4 won, 18 drawn, 2 lost), trial-1 Elo 1212 (4 won, 15 drawn, 5 lost), about 128 seconds of the 360-second thinking clock per trial.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3.13 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=arv7tcw7&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
