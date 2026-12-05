"""Audit E40 (2026-12-05): precision and threshold checks on the stored jac*.pkl (no re-derivation of the covers).
usage: python3 -I e40_precision_check.py DIR   (DIR holds jac44.pkl jac55_all.pkl jac66_h0.pkl jac66_h1.pkl jac77.pkl)"""
import sys, pickle, collections
import numpy as np
D = sys.argv[1]
rows = []
for f in ['jac44', 'jac55_all', 'jac66_h0', 'jac66_h1', 'jac77']:
    for r in pickle.load(open(f'{D}/{f}.pkl', 'rb')):
        r['_f'] = f; rows.append(r)
print('rows', len(rows), 'errors', sum('err' in r for r in rows))
good = [r for r in rows if 'err' not in r]
# 1. residual at delta=0 (should be ~1e-30 or below if the coincidence is exact at 40 digits)
bad = [r for r in good if r['r0'] > 1e-20]
print('r0 > 1e-20:', len(bad), ' of which spread (mind>=1e-2):', sum(r['mind'] >= 1e-2 for r in bad), ' max r0 %.2e' % max(r['r0'] for r in good))
print(' by file/j/h/spread:', collections.Counter((r['_f'], r['j'], r['h'], r['mind'] >= 1e-2) for r in bad))
# 2. rank threshold sensitivity
def rk(r, thr):
    sv = r['sv']; return int((sv > thr * max(1, sv.max() if sv.size else 1)).sum())
sp = [r for r in good if r['mind'] >= 1e-2 and not r['same_cover']]
ch = [r for r in sp if rk(r, 1e-12) != rk(r, 1e-4)]
print('spread diff rows', len(sp), 'rank changes between thr 1e-12 and 1e-4:', len(ch), collections.Counter((r['_f'], r['j'], r['h']) for r in ch))
# 3. f >= 4 among spread diff rows by file
c = collections.Counter()
for r in sp:
    c[(r['_f'], r['j'], r['h'], min(r['fam'][0][0], r['fam'][1][0]))] += 1
for k in sorted(c): print(k, c[k])
