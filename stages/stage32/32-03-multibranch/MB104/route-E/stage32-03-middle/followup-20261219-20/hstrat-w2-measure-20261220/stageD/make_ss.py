#!/usr/bin/env python3
"""Run on PC: read refined legs (full precision), write ss.gp with
s=a2+a2' values for 368 neg pairs, and a2all.gp with all 784 a2."""
import glob, json
rows={}
for pat in ['refined_022233_*.txt','refined_cover_022233_*.txt']:
    for f in glob.glob(pat):
        for ln in open(f):
            t=ln.replace(' E','E').split()
            assert len(t)==14,(f,len(t))
            rows[int(t[0])]=t[1:]
assert len(rows)==784
pairing=json.load(open('neg_pairing.json'))
pairs=pairing['pairs']
def a2(i):
    return f"({rows[i][0]}+{rows[i][1]}*I)"
with open('ss.gp','w') as fh:
    fh.write('ss=['+','.join(f"{a2(a)}+{a2(b)}" for a,b in pairs)+'];\n')
with open('a2all.gp','w') as fh:
    fh.write('a2all=['+','.join(a2(i) for i in range(784))+'];\n')
with open('a2fixed.gp','w') as fh:
    fh.write('a2fixed=['+','.join(a2(i) for i in pairing['fixed'])+'];\n')
print('ss.gp written',len(pairs),'pairs, fixed',len(pairing['fixed']))
