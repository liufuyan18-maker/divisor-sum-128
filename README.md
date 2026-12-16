# divisor-sum-128

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/liufuyan18-maker/divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/liufuyan18-maker/divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Entry for the Make.fun bounty "128 Big Numbers Divisor Sum: Fastest Python":
https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

`main.py` (Python) reads the single file in `/input` — a count `N`
(1..128) followed by `N` integers `X` with `2 <= X < 2^62` — and
writes `/output/<id>.out` with one line per `X`: the sum of all
positive divisors of `X` (including 1 and `X`). It factors `X` with
small-prime trial division, deterministic Miller-Rabin for `< 2^64`,
and Brent's variant of Pollard's rho with batched gcd, then applies
the divisor-sum formula over the prime exponents.

Run: `python3 main.py` (locally, with no `/input`, it reads stdin and
writes stdout)
