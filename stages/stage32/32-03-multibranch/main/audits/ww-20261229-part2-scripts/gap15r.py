#!/usr/bin/env python3
"""p = n 未満で最大の素数、r = n - p。p > 15r - 1（WW-PRINCIPLE-GENERAL-R §3 の行2・5・6）と
p > 10r 程度（行3・4、記録の式 (3p-1)/2 - 8r > 7r - 1）を満たさない合成数 n を N まで列挙。"""
import sys
N = int(sys.argv[1])
sv = bytearray([1]) * (N + 1); sv[0] = sv[1] = 0
for i in range(2, int(N ** .5) + 1):
    if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
prev = 0; b256 = []; b34 = []
for n in range(4, N + 1):
    if sv[n]: prev = n; continue
    p = prev; r = n - p
    if not (p - 8*r - 1 > 7*r - 2): b256.append(n)
    if not ((3*p - 1)/2 - 8*r > 7*r - 1): b34.append(n)
print("rows 2,5,6: failing composite n <= %d: count %d, max %s" % (N, len(b256), max(b256)))
print("   ", b256 if len(b256) < 200 else b256[:200])
print("rows 3,4: failing composite n <= %d: count %d, max %s" % (N, len(b34), max(b34)))
print("   ", b34 if len(b34) < 200 else b34[:200])
