#!/usr/bin/env python3
"""補題B′ が効く n の数え。p = n 未満で最大の素数、r = n - p。
行2: p > 14r - 7、行5・6: p > 14r - 3、行3・4: p > 7r（さらに p >= 7）。
合成数 n <= N で条件を満たさないものを列挙する。"""
import sys
N = int(sys.argv[1]) if len(sys.argv) > 1 else 500000
sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(N ** .5) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
prev = 0; bad = {"row2": [], "row56": [], "row34": []}
for n in range(4, N + 1):
    if sieve[n]: prev = n; continue
    p = prev; r = n - p
    if not (p > 14 * r - 7 and p >= 7): bad["row2"].append(n)
    if not (p > 14 * r - 3 and p >= 7): bad["row56"].append(n)
    if not (p > 7 * r and p >= 7): bad["row34"].append(n)
for k, v in bad.items():
    print(k, "composite n<=%d failing:" % N, len(v), "max", max(v) if v else None)
    print("   first:", v[:40])
