# Octahedral rotation group acting on 6 points {0,inf,1,-1,i,-i}; stabilizer of digit labelings.
INF='inf'
pts=[0,INF,1,-1,1j,-1j]
def mob(a,b,c,d):
    def f(z):
        if z==INF: return INF if c==0 else a/c
        den=c*z+d
        if abs(den)<1e-12: return INF
        w=(a*z+b)/den
        return complex(round(w.real,9),round(w.imag,9))
    return f
def idx(z):
    for k,q in enumerate(pts):
        if q==INF and z==INF: return k
        if q!=INF and z!=INF and abs(complex(q)-z)<1e-9: return k
    raise ValueError(z)
gens=[mob(1j,0,0,1),mob(0,1,1,0),mob(-1,1,1,1)]
G={tuple(range(6))}; frontier=[tuple(range(6))]
perms=[tuple(idx(g(z)) for z in pts) for g in gens]
while frontier:
    new=[]
    for s in frontier:
        for g in perms:
            t=tuple(g[s[k]] for k in range(6))
            if t not in G: G.add(t); new.append(t)
    frontier=new
print('group order',len(G))
D4=[g for g in G if set([g[0],g[1]])=={0,1}]
print('D4 order',len(D4))
types=['003333','012333','021333','022233','030333','031233','111333','112233','121233','221111','222011','550055']
for t in types:
    st=[g for g in G if all(t[g[k]]==t[k] for k in range(6))]
    sd=[g for g in D4 if all(t[g[k]]==t[k] for k in range(6))]
    outside=[g for g in st if g not in D4]
    print(t,'|Stab_octa|',len(st),'|Stab_D4|',len(sd),'extra elems e.g.',outside[:1])
