"""E41: orbit sizes of the 120 degree-4 covers of profile (1,1,1,1,1,1), from E35's class result
(H = number of nontrivial Mobius maps preserving the cone set: H in {0, 5} -> orbit 6, H = 1 -> orbit 12; r09_orbits_4_class111111.log).
usage: python3 -I orb111111.py all_4.pkl orb4.pkl out.pkl"""
import sys, pickle, collections
out_path = sys.argv[3]; orb = pickle.load(open(sys.argv[2], 'rb'))
sys.argv = [sys.argv[0], sys.argv[1]]
exec(open(__file__.replace('e41/orb111111.py', 'e32/s1_structure.py')).read().split('stat = collections.Counter()')[0].replace("bir = pickle.load(open(sys.argv[1], 'rb')); D = pickle.load(open(sys.argv[2], 'rb'))", "D = pickle.load(open(sys.argv[1], 'rb'))"))
c = collections.Counter()
for i, (p, q, an, aut) in enumerate(D['all']):
    t = tuple(len(an[y][1]) for y in range(6))
    if t != (1, 1, 1, 1, 1, 1): continue
    O, _ = pts(an); s = syms([O], O); H = sum(1 for x, _ in s if not x)
    orb[i] = {0: 6, 5: 6, 1: 12}[H]; c[(H, orb[i])] += 1
print(dict(c), collections.Counter(orb.values()))
pickle.dump(orb, open(out_path, 'wb'))
