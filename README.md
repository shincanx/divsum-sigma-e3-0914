# 128 Big Numbers Divisor Sum

![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)
![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/shincanx/divsum-sigma-e3-0914/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/shincanx/divsum-sigma-e3-0914/reward.svg)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

`main.py` (Python standard library only) reads N (1..128) and N integers
X (2..2^62-1) from `$MAKEFUN_INPUT_DIR/<id>.in` (falling back to
`/input/<id>.in`, or stdin locally) and writes sigma(X), the sum of all
positive divisors, one per line to `$MAKEFUN_OUTPUT_DIR/<id>.out`.

Method: primorial-GCD trial division by primes below 1000, deterministic
Miller-Rabin for 64-bit integers, staged Pollard p-1, then Pollard-Brent
rho; sigma from the prime factorization. Duplicate inputs are cached.
