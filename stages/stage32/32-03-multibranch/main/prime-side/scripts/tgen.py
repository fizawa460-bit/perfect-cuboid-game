import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, itertools
from math import factorial
from fractions import Fraction
from hur import H, tk
from octa import group, CYC, fix_count, order, NAMES
CONJ = (0,1,2,3,5,4)
def act(pm, T):  # type moved by gamma: new T'[pm[k]] = T[k]
    out=[0]*6
    for k in range(6): out[pm[k]]=T[k]
    return tuple(out)
def canon(T):
    best=None
    for pm in group:
        for c in (False,True):
            U=act(pm,T)
            if c: U=act(CONJ,U)
            if best is None or U<best: best=U
    return best
def types(p):
    m=(p-1)//2; seen=set(); out=[]
    for T in itertools.product(range(m+1), repeat=6):
        if sum(T)!=4*m: continue
        c=canon(T)
        if c in seen: continue
        seen.add(c); out.append(c)
    return out
def GJ(p,T,u,v):
    r=0; prod=Fraction(1)
    for b in range(6):
        if b in (u,v) or T[b]==0: continue
        k=T[b]; r+=1
        prod*=Fraction(factorial(p-k-1), factorial(k)*factorial(p-2*k))
    val=p**(r-1)*prod
    assert val.denominator==1
    return int(val)
def analyse(p, check=False):
    m=(p-1)//2; rows=[]
    for T in types(p):
        tot=H([tk(p,k) for k in T])
        if tot==0: continue
        full=[b for b in range(6) if T[b]==m]
        pairs=[(u,v) for u,v in itertools.combinations(full,2)]
        npc=[GJ(p,T,u,v) for (u,v) in pairs]
        if check and pairs:
            u,v=pairs[0]
            cl=[tk(p,T[b]) for b in range(6) if b not in (u,v)]+[(p,)]
            assert p*H(cl)==npc[0], (T, p*H(cl), npc[0])
        syms=[]
        for pm in CYC:
            c=fix_count(p,T,pm)
            if c: syms.append((order(pm), tuple(NAMES[i] for i in range(6) if pm[i]==i), c))
        S=sum(s[2] for s in syms)
        rows.append((T,tot,full,max(npc) if npc else None,S,syms))
    return rows
if __name__=="__main__":
    p=int(sys.argv[1]); chk=len(sys.argv)>2
    rows=analyse(p,chk)
    nofull=0; bad=0
    for T,tot,full,npc,S,syms in rows:
        flag='' 
        if npc is None: flag='NO-FULL-PAIR'; nofull+=1
        elif npc<=S: flag='FAIL'; bad+=1
        print(T,'legs',tot,'full',len(full),'Npc',npc,'sym<=',S, flag, syms if flag else '')
    print('p',p,'types',len(rows),'no full pair',nofull,'fail',bad)
