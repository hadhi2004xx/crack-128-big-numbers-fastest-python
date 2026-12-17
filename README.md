# Crack 128 Big Numbers: Fastest Python Factorer

[![make.fun bounty](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![rank](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/hadhi2004xx/crack-128-big-numbers-fastest-python/rank.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)
[![reward](https://make.fun/badge/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb/hadhi2004xx/crack-128-big-numbers-fastest-python/reward.svg)](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb)

Entry for the make.fun bounty [Crack 128 Big Numbers: Fastest Python Factorer](https://make.fun/c/u-bryanphan-crack-128-big-numbers-fastest-python-7c7273eb).

`main.py` factors batches of up to 128 integers below 2^62 into primes, least CPU time wins. It reads the single case file from `MAKEFUN_INPUT_DIR` (falling back to `/input`) and writes answers to `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), one line of non-decreasing prime factors per input number. With no input file it reads standard input and prints, for local checks.

## Method

- One gcd against the primorial of the primes up to 1000 strips every small factor; extraction walks only the prime factors of that gcd, so smooth numbers and small-times-large products never reach the heavy machinery.
- Deterministic Miller-Rabin with base sets tiered by size: {2, 7, 61} below 4,759,123,141, the first five primes below 2,152,302,898,747, and the seven bases proven for every n < 2^64 above that. Strong pseudoprimes and Carmichael numbers are judged composite.
- Perfect squares and cubes split by integer root before Pollard rho, so prime powers cost one root check.
- Brent Pollard rho with the gcd batched every 128 steps and the product reduced every 4 steps splits the remaining hard semiprimes; a polynomial that collapses retries with the next constant. Starts are derived from n, so two runs write identical bytes.
- Repeated inputs in a batch are answered from a cache.

Pure Python standard library, single file, no network.

## License

MIT, see `LICENSE`.
