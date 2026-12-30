# structure checks for the small primitive monodromy groups found (one example each)
import sys,os,glob
from collections import Counter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ss import mul, schreier_sims
from m11_m24 import ctype, elements
def first(fn,order):
    for line in open(fn):
        w=line.split(); g=[tuple(int(c,16) for c in x) for x in w[3:]]
        if schreier_sims(g,len(g[0]))[0]==order: return g
for fn,order in [('logs/prim_6_022222.txt',60),('logs/prim_8_222224.txt',1344),('logs/prim_9_033334.txt',72),('logs/prim_10_033444.txt',120),('logs/prim_10_033444.txt',720),('logs/prim_10_333333.txt',720)]:
    g=first(fn,order); n=len(g[0]); E=elements(g,n)
    ids=tuple(range(n))
    fpf=[p for p in E if p!=ids and all(p[x]!=x for x in range(n))]
    # regular normal subgroup test: identity + elements of order dividing... -> check set N = {id} + fixed-point-free elements of order 2 or 3 forms a group of order n
    inv2=Counter(ctype(p) for p in E if p!=ids and mul(p,p)==ids)
    odd=any(sum(l-1 for l in ctype(p))%2 for p in g)
    print(fn,order,'n',n,'involution types',dict(inv2),'contains odd perm',odd,'#fixed-point-free elts',len(fpf), 'elt orders',sorted(set(len(set(ctype(p))) and __import__("math").lcm(*ctype(p)) for p in E)))
