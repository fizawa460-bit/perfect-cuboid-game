import pickle,numpy as np,re
def prods(O):
    return [2*O[a,j]*O[b,j] for j in range(3) for a in range(2) for b in range(a+1,3)]
def sig(O): return tuple(sorted(int(round(1e4*abs(p))) for p in prods(O)))
D={}
if __name__!="__main__": pass
for i in range(4):
    d=pickle.load(open('fx_part%d.pkl'%i,'rb')); L=open('certfx_part%d.log'%i).read().splitlines()
    assert len(d)==len(L)
    for o,l in zip(d,L):
        m=re.search(r"\((\d+), '",l)
        v=int(m.group(1)) if m else ('nolox' if 'no lox' in l else 'none')
        key=(o[0],tuple(round(x,4) for x in o[1]),sig(o[4]))
        D.setdefault(key,[]).append(v)
pickle.dump(D,open('certsig.pkl','wb')); print(len(D))
