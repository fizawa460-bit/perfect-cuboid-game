import sys,pickle
import fit2
from fit2 import setup,basis2,solve,P,smul
from rr import rr
br1,br0=pickle.load(open('brk_adj_%d.pkl'%P,'rb'))
NN=len(br1['1'])
setup(NN)
need={('1','R5D'):10,('1','R3w2'):4,('1','D'):6,('0','R4D'):10,('0','R2w2'):4,('0','D'):6,('0','R4'):4}
coef={}
for (c,k),w in need.items():
    y=(br1 if c=='1' else br0)[k]
    cols=[]
    for ww in range(0,w+1,2): cols+=basis2(ww)
    sol,inc,rk=solve(cols,y,NN)
    print(c,k,'w<=',w,'dim',len(cols),'rank',rk,'extra',NN-rk,'inconsistent',inc)
    coef[(c,k)]=(w,sol)
NB=int(sys.argv[1]);setup(NB)
cache={}
def closed(key):
    w,sol=coef[key];cols=[]
    for ww in range(0,w+1,2):
        if ww not in cache: cache[ww]=basis2(ww)
        cols+=cache[ww]
    out=[0]*NB
    for c,s in zip(sol,cols):
        if c: out=[(x+c*y)%P for x,y in zip(out,s)]
    return out
B={k:closed(k) for k in coef}
def sub(a,b): return [(x-y)%P for x,y in zip(a,b)]
E21=B[('0','R2w2')];E02=B[('0','D')];E40=B[('0','R4')]
Q=sub(sub(sub(B[('1','R5D')],smul(sub(B[('1','R3w2')],E21),E21)),B[('0','R4D')]),smul(sub(B[('1','D')],E02),E40))
from formulas import sadj,sig
Fq=[sig(2*n+1,1)%P for n in range(NB)]
s=smul(Fq,Q)
bad=[2*n+1 for n in range(2,NB) if sadj(2*n+1)%P!=s[n]]
print('s_adj closed form vs Sec116 formula, d=5..',2*NB-1,'mismatches',len(bad),bad[:5])
