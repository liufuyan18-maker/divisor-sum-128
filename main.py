#!/usr/bin/env python3
"""128 Big Numbers Divisor Sum: Fastest Python.

Reads the single file in /input (or stdin when /input is absent, for
local testing) and writes /output/<id>.out (or stdout).

Input:  first integer N (1..128), then N integers X (2 <= X < 2^62).
Output: N lines; each line is the sum of all positive divisors of X
        (including 1 and X itself).

Method: factor X (small-prime trial division, deterministic
Miller-Rabin for < 2^64, Brent's variant of Pollard's rho with
batched gcd), then apply the divisor-sum formula over the prime
exponents. The RNG seed is fixed, so runs are reproducible.
"""
import os
import random
import sys
from math import gcd

_rng = random.Random(0xC0FFEE)


def _sieve(limit):
    bs = bytearray(b"\x01") * (limit + 1)
    bs[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if bs[i]:
            bs[i * i :: i] = b"\x00" * len(bs[i * i :: i])
    return [i for i in range(limit + 1) if bs[i]]


_SMALL_PRIMES = _sieve(1000)

# Deterministic Miller-Rabin bases for n < 2^64.
_MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in _MR_BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard_brent(n):
    """Return a nontrivial factor of composite n."""
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    randrange = _rng.randrange
    while True:
        y = randrange(1, n)
        c = randrange(1, n)
        m = 128
        g = 1
        r = 1
        q = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(m if m < r - k else r - k):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += m
            r <<= 1
        if g == n:
            # Both factors landed in the same batch: replay it stepwise.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        # Unlucky polynomial; retry with fresh parameters.


def factorize(n):
    """Return the sorted list of prime factors of n (with multiplicity)."""
    if n < 2:
        return []
    out = []
    for p in _SMALL_PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            out.append(p)
            n //= p
        if n == 1:
            return out
    stack = [n]
    while stack:
        m = stack.pop()
        if m == 1:
            continue
        if is_prime(m):
            out.append(m)
            continue
        d = _pollard_brent(m)
        stack.append(d)
        stack.append(m // d)
    out.sort()
    return out


def divisor_sum(n):
    """Sum of all positive divisors of n (1 for n == 1)."""
    if n < 2:
        return 1 if n == 1 else 0
    result = 1
    factors = factorize(n)
    i = 0
    while i < len(factors):
        p = factors[i]
        e = 0
        while i < len(factors) and factors[i] == p:
            i += 1
            e += 1
        result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def solve(text):
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    n, xs = nums[0], nums[1 : 1 + nums[0]]
    if len(xs) < n:  # tolerate truncated input rather than crash
        xs = nums[1:]
    return "".join(str(divisor_sum(x)) + "\n" for x in xs)


def main():
    names = []
    try:
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    except OSError:
        names = []
    if names:
        with open(os.path.join("/input", names[0]), "r") as fh:
            text = fh.read()
        os.makedirs("/output", exist_ok=True)
        out_path = os.path.join("/output", names[0][:-3] + ".out")
        with open(out_path, "w") as fh:
            fh.write(solve(text))
    else:
        sys.stdout.write(solve(sys.stdin.read()))


if __name__ == "__main__":
    main()
