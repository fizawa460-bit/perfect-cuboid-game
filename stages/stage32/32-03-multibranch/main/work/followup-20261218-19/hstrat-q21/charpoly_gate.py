import re, itertools, json
P=998244353
txt=open('/tmp/q21/sat_gb_big.txt').read()
body=txt.split('---\n',2)[-1]
polys_txt=[p.strip().strip('[]') for p in body.split(',\n') if p.strip()]
vars_=['a1','a0','b1','b0']
def parse_poly(p):
    terms={}
    for term in p.split('+'):
        term=term.strip()
        if not term: continue
        # coeff*var^e*...
        parts=term.split('*')
        coeff=int(parts[0])%P
        ex=[0,0,0,0]
        for part in parts[1:]:
            m=re.match(r'(a1|a0|b1|b0)\^(\d+)',part)
            ex[vars_.index(m.group(1))]=int(m.group(2))
        terms[tuple(ex)]=coeff
    return terms
gb=[parse_poly(p) for p in polys_txt]
def grevlex_key(ex):
    # larger key = larger monomial: total degree, then reverse lex (a1>a0>b1>b0):
    # compare exponents from last var: smaller exponent is larger
    return (sum(ex), -ex[3], -ex[2], -ex[1], -ex[0])
lts=[]
for g in gb:
    lt=max(g.keys(),key=grevlex_key)
    assert g[lt]==1, (lt,g[lt])
    lts.append(lt)
print('gb polys',len(gb),'leading coeffs all 1')
# standard monomials
std=[]
for ex in itertools.product(range(8),range(8),range(8),range(9)):
    if not any(all(ex[i]>=lt[i] for i in range(4)) for lt in lts):
        std.append(ex)
print('standard monomials',len(std))
std_index={ex:i for i,ex in enumerate(std)}
# reduction of polynomial dict
def reduce_poly(poly):
    poly=dict(poly)
    while True:
        # find reducible monomial with largest grevlex
        cand=None
        for ex in poly:
            if poly[ex]%P==0: continue
            for gi,lt in enumerate(lts):
                if all(ex[i]>=lt[i] for i in range(4)):
                    if cand is None or grevlex_key(ex)>grevlex_key(cand[0]):
                        cand=(ex,gi)
                    break
        if cand is None:
            break
        ex,gi=cand
        coeff=poly.pop(ex)%P
        lt=lts[gi]
        shift=tuple(ex[i]-lt[i] for i in range(4))
        for mex,mc in gb[gi].items():
            if mex==lt: continue
            nex=tuple(mex[i]+shift[i] for i in range(4))
            poly[nex]=(poly.get(nex,0)-coeff*mc)%P
            if poly[nex]==0: del poly[nex]
    return poly

# test reduction of gb polys themselves (small sample)
for gi in [0,1,50,116]:
    r=reduce_poly(gb[gi])
    print('reduce gb',gi,'->',len(r),'terms')
# multiplication matrices for a0 (index1) and b0 (index3), columns
mats={}
for vi,vname in [(1,'a0'),(3,'b0')]:
    cols=[]
    for ex in std:
        nex=list(ex); nex[vi]+=1; nex=tuple(nex)
        red=reduce_poly({nex:1})
        col=[0]*len(std)
        for mex,mc in red.items():
            col[std_index[mex]]=mc%P
        cols.append(col)
    mats[vname]=cols
    print(vname,'matrix built')
with open('/tmp/q21/mats.json','w') as f:
    json.dump(mats,f)
# write gp script to compute charpoly of b0*a0^-1 mod P, and charpoly of a0
def gp_matrix(cols):
    # cols[j] is column j; gp matrix rows
    n=len(cols)
    rows=[[cols[j][i] for j in range(n)] for i in range(n)]
    return 'matrix('+str(n)+','+str(n)+',['+','.join(str(x) for row in rows for x in row)+'])'
with open('/tmp/q21/charpoly.gp','w') as f:
    f.write('default(parisize,500000000);\n')
    f.write('p='+str(P)+';\n')
    f.write('Ma=Mod(1,p)*'+gp_matrix(mats['a0'])+';\n')
    f.write('Mb=Mod(1,p)*'+gp_matrix(mats['b0'])+';\n')
    f.write('print("det Ma !=0: ",matdet(Ma)!=0);\n')
    f.write('Mr=Mb*Ma^-1;\n')
    f.write('cp=charpoly(Mr);\n')
    f.write('print("charpoly r deg=",poldegree(cp));\n')
    f.write('print("factor charpoly r: ",factor(cp));\n')
    f.write('cpa=charpoly(Ma);\n')
    f.write('print("charpoly a0 deg=",poldegree(cpa));\n')
    f.write('print("factor charpoly a0 degrees: ",apply(x->poldegree(x),factor(cpa)[,1]));\n')
    f.write('print("factor charpoly a0 exps: ",factor(cpa)[,2]);\n')
    f.write('quit;\n')
print('gp script written')
