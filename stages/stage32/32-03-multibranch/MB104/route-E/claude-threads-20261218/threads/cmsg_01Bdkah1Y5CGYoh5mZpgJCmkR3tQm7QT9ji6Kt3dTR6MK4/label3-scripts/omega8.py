"""sub-label3 §2: Omega patterns and which types of good component can separate Omega.
G = (Z/2)^3, labels s_a, s_b, s_e = e1, e2, e3 (E13 Lemma 1: they generate G, s_a s_b s_e != 1).
mu at a defect (O1 \\ O2 or O2 \\ O1) = its label s_l; at an unmatched anchor = s_l s_l' (l != l').
|Omega| = |O1 D O2| + h = 4, |O1 D O2| even, product of the four mu = 1 (V0 = P^1), delta = |<mu>|.
Type t in S3 (permutation of labels) of a good component W: mu(loop in W) = x t(x), x = r(rho1 loop).
Unmatched anchors inside W have mu = s_l s_t(l); a complementary disc D of W needs prod_{Omega in D} mu in Im_t."""
import itertools
S = [(1,0,0),(0,1,0),(0,0,1)]
add = lambda u,v: tuple((a+b)%2 for a,b in zip(u,v))
Z = (0,0,0)
def span(vs):
    sp = {Z}
    for v in vs: sp |= {add(v,w) for w in sp}
    return sp
pairs = [add(S[i],S[j]) for i,j in ((0,1),(0,2),(1,2))]
name = {S[0]:'a',S[1]:'b',S[2]:'e',pairs[0]:'ab',pairs[1]:'ae',pairs[2]:'be',Z:'1',(1,1,1):'abe'}
pats = {}
for h in (0,2,4):
    for defs in itertools.combinations_with_replacement(S, 4-h):
        for un in itertools.combinations_with_replacement(pairs, h):
            mus = list(defs)+list(un); tot = Z
            for m in mus: tot = add(tot,m)
            if tot != Z: continue
            d = len(span(mus)); pats.setdefault(d, []).append((h, [name[m] for m in defs], [name[m] for m in un]))
for d in sorted(pats):
    print("delta=%d:"%d, "; ".join("h=%d defects %s unmatched %s"%p for p in pats[d]))
# delta = 8 pattern: v1 = a, v2 = b (x=a, y=b, z=e), u1 = ae, u2 = be
Om = {'v1':S[0],'v2':S[1],'u1':pairs[1],'u2':pairs[2]}
perm = {'id':(0,1,2),'t_a':(0,2,1),'t_b':(2,1,0),'t_e':(1,0,2),'c1':(1,2,0),'c2':(2,0,1)}   # t_l fixes label l
def act(p,x): return tuple(x[p.index(i)] for i in range(3))
print("\ndelta=8, x=a, y=b, z=e:  v1(a) v2(b) u1(ae) u2(be)")
for t,p in perm.items():
    im = span([add(s, act(p,s)) for s in S])
    # unmatched anchor u with labels (l1,l2) can sit in W iff l2 = t(l1)
    ins = []
    for k in ('u1','u2'):
        l = [i for i in range(3) if Om[k][i]]
        if p[l[0]] == l[1] or p[l[1]] == l[0]: ins.append(k)
    parts = []
    for r in range(0,5):
        for sub in itertools.combinations(Om, r):
            tot = Z
            for k in sub: tot = add(tot, Om[k])
            if tot in im and 0 < r < 4: parts.append("{"+",".join(sub)+"}")
    print("  type %-3s Im=%-18s unmatched anchors allowed inside W: %-8s nontrivial blocks with product in Im: %s" %
          (t, sorted(name[v] for v in im), ins or '-', " ".join(parts) or 'none'))
