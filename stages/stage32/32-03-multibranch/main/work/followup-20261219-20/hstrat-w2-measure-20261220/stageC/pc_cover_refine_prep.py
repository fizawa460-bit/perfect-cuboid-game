#!/usr/bin/env python3
"""Fill cover-refinement shards for bad legs (res > -4000)."""
import glob
import numpy as np

bad = []
for f in sorted(glob.glob('refined_111333_*.txt')):
    for ln in open(f):
        t = ln.split()
        if float(t[-1][:20]) > -4000:
            bad.append(int(t[0]))
bad.sort()
print('bad legs', len(bad), bad)
sols = np.load('mono_sols_111333.npy')
tpl = open('refine_cover_111333_template.gp').read()
NSHARD = 6
for shard in range(NSHARD):
    idxs = bad[shard::NSHARD]
    lines = []
    for k, i in enumerate(idxs):
        u = sols[i]
        lines.append(f'init[{k+1}]=[' + ','.join(
            f'({z.real:.17g}+{z.imag:.17g}*I)' for z in u) + ']~;')
    gp = (tpl.replace('__NLEG__', str(len(idxs)))
             .replace('__INIT__', '\n'.join(lines))
             .replace('__IDXS__', ','.join(str(i) for i in idxs))
             .replace('__SHARD__', str(shard)))
    open(f'refine_cover_111333_{shard}.gp', 'w').write(gp)
print('shards written')
