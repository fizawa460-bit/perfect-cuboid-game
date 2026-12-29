#!/usr/bin/env python3
"""補題B′（改良版）が効く n の数え。p = n 未満で最大の素数、r = n - p。
条件（ε=0 が最悪）: 2d1 - 2 - floor(d1/2) - U*(p-1)/2 > r2 + 5 r1 - c
  行2: r1=r-1, r2=r, U=2, c=2 ; 行5・6: r1=r2=r, U=2, c=2 ; 行3・4: r1=r2=r, U=1, c=1 。p>=7 も要る。"""
import sys
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000000
sv = bytearray([1]) * (N + 1); sv[0] = sv[1] = 0
for i in range(2, int(N ** .5) + 1):
    if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
def ok(p, r1, r2, U, c):
    d1 = p + r1
    return p >= 7 and 2*d1 - 2 - d1//2 - U*(p-1)//2 > r2 + 5*r1 - c
prev = 0; bad = {"row2": [], "row56": [], "row34": []}
for n in range(4, N + 1):
    if sv[n]: prev = n; continue
    p = prev; r = n - p
    if not ok(p, r-1, r, 2, 2): bad["row2"].append(n)
    if not ok(p, r, r, 2, 2): bad["row56"].append(n)
    if not ok(p, r, r, 1, 1): bad["row34"].append(n)
for k, v in bad.items():
    print(k, "composite n<=%d failing:" % N, len(v), "max", max(v) if v else None, v)
