#!/usr/bin/env python3
"""Crack 128 Big Numbers: prime factors in non-decreasing order."""
import math
import os
import random

BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)


def is_prime(n):
    if n < 2:
        return False
    for p in SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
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


def pollard(n):
    if n % 2 == 0:
        return 2
    while True:
        c = random.randrange(1, n)
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d


def factor(n, out):
    if n == 1:
        return
    if is_prime(n):
        out.append(n)
        return
    d = pollard(n)
    factor(d, out)
    factor(n // d, out)


def prime_factors(n):
    fs = []
    factor(n, fs)
    return sorted(fs)


def format_factors(fs):
    return ' '.join(str(p) for p in fs)


def read_numbers(path):
    tokens = open(path, encoding='utf-8').read().split()
    return [int(x) for x in tokens[1:]]


def main():
    in_dir, out_dir = '/input', '/output'
    files = [f for f in os.listdir(in_dir) if not f.startswith('.')]
    if not files:
        return
    numbers = read_numbers(os.path.join(in_dir, files[0]))
    answers = [format_factors(prime_factors(x)) for x in numbers]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, files[0].replace('.in', '.out')), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
