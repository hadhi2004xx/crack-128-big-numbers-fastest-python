import os
import sys
from math import gcd, isqrt

def _primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    return tuple(i for i, v in enumerate(sieve) if v)


SMALL = _primes(1000)
SMALL_SET = frozenset(SMALL)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p
# Deterministic Miller-Rabin base sets by size: {2, 7, 61} decides
# n < 4,759,123,141, the first five primes decide n < 2,152,302,898,747,
# and the seven bases below decide every n < 2^64.
BASES_SMALL = (2, 7, 61)
BASES_MID = (2, 3, 5, 7, 11)
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if gcd(n, PRIMORIAL) != 1:
        return n in SMALL_SET
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    if n < 4759123141:
        bases = BASES_SMALL
    elif n < 2152302898747:
        bases = BASES_MID
    else:
        bases = BASES
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    # Brent cycle search, gcd batched every 128 steps. A polynomial that
    # collapses to g == n is retried with the next constant.
    c = 1
    while True:
        y = 2 + (n % 997)
        m = 128
        g = 1
        r = 1
        q = 1
        x = 0
        ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                lim = r - k
                if lim > m:
                    lim = m
                for _ in range(lim >> 2):
                    y = (y * y + c) % n
                    q *= abs(x - y)
                    y = (y * y + c) % n
                    q *= abs(x - y)
                    y = (y * y + c) % n
                    q *= abs(x - y)
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                for _ in range(lim & 3):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def solve_one(n):
    out = []
    g = gcd(n, PRIMORIAL)
    if g != 1:
        # g is squarefree with prime factors <= 1000; walk only those.
        for p in SMALL:
            if p * p > g:
                break
            if g % p == 0:
                while n % p == 0:
                    out.append(p)
                    n //= p
                g //= p
                if g == 1:
                    break
        if g > 1:
            while n % g == 0:
                out.append(g)
                n //= g
        if n == 1:
            out.sort()
            return out
    stack = [n]
    while stack:
        v = stack.pop()
        if v == 1:
            continue
        if is_prime(v):
            out.append(v)
            continue
        r = isqrt(v)
        if r * r == v:
            stack.append(r)
            stack.append(r)
            continue
        r = round(v ** (1.0 / 3.0))
        done = False
        for t in (r - 1, r, r + 1):
            if t > 1 and t * t * t == v:
                stack.append(t)
                stack.append(t)
                stack.append(t)
                done = True
                break
        if done:
            continue
        d = rho(v)
        stack.append(d)
        stack.append(v // d)
    out.sort()
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        name = None
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    count = nums[0]
    cache = {}
    lines = []
    for x in nums[1:1 + count]:
        got = cache.get(x)
        if got is None:
            got = " ".join(map(str, solve_one(x)))
            cache[x] = got
        lines.append(got)
    text = "\n".join(lines) + "\n"
    if name is not None:
        try:
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(text)
        except FileNotFoundError:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
