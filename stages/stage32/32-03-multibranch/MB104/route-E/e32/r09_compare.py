"""E35 R09: compare exact Galois orbit sizes of covers in near-candidates (table side) with all covers, by symmetry type.
usage: python3 -I r09_compare.py all_n.pkl orb.pkl near.pkl"""
import sys, pickle, collections
src = open(__file__.replace('r09_compare.py', 's1_structure.py')).read().split('stat = collections.Counter()')[0]
src = src.replace("bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))", "D = pickle.load(open(sys.argv[1], 'rb'))")
exec(src)
orb = pickle.load(open(sys.argv[2], 'rb')); bir = pickle.load(open(sys.argv[3], 'rb'))
near = set(x[1] for x in bir)
sym = {}
for i, (p, q, an, aut) in enumerate(D['all']):
    if any(z is None for y in range(6) for k in (0, 1) for z in an[y][k]): sym[i] = None; continue
    O, _ = pts(an); s = syms([O], O); H = sum(1 for c, _ in s if not c); sym[i] = (H, len(s) - H)
def tab(S, name):
    c = collections.Counter(orb.get(i, '?') for i in S); print(name, len(S), dict(sorted(c.items(), key=str)))
tab(list(D['all'].__len__() and range(len(D['all']))), 'all covers')
tab([i for i in sym if sym[i] == (0, 0)], 'no symmetry (H=A=0)')
tab([i for i in sym if sym[i] not in (None, (0, 0))], 'some symmetry')
tab(sorted(near), 'near-candidate covers (table side)')
