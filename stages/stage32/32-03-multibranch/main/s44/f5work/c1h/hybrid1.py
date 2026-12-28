# re-prove, with the exact quadratic checker, every leaf that the linear prover could not certify,
# on (leaf region) ∩ (the cell). The linear prover's leaves cover the cell, so this is sound.
# usage: python3 hybrid1.py prover.err cell.pkl   -> last line: "hybrid bad_leaves N exact_leaves L fail F left K"
import sys, os, pickle
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'c2N'))
from fractions import Fraction as Fr
from exact2d import *
errf, cellf = sys.argv[1], sys.argv[2]
L = open(errf).read().split('\n'); leaves = []
for i, l in enumerate(L):
    if l.startswith('BAD leaf'):
        m = int(l.split()[-1]); rows = []
        for x in L[i + 1:i + 1 + m]:
            p = x.replace('<=', '').split(); a = [Fr(q) for q in p]
            rows.append(tuple(-v for v in a[:5]) + (a[5],))     # a.y <= b  ->  -a.y + b >= 0
        leaves.append(rows)
terms, reg = pickle.load(open(cellf, 'rb'))
T = gterms_to_q(terms, drop=()); cons = reg_to_cons(reg, drop=())
tot = 0; nf = 0; left = 0; fails = []
for rows in leaves:
    c = cons + rows
    if not Node(c, 5).feasible():
        fails.append(('infeasible leaf: the printed rows do not match a real leaf', rows)); continue
    nodes, lv, fl, st = solve_any(T, c, 5)
    tot += lv; fails += fl; left += len(st)
if fails: pickle.dump(fails, open(errf + '.hfail', 'wb'))
print('hybrid bad_leaves', len(leaves), 'exact_leaves', tot, 'fail', len(fails), 'left', left, flush=True)
