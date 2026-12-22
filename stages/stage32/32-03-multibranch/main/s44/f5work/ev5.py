import pickle, math, itertools
from fractions import Fraction as Fr
def evf(f,x): return sum(a*b for a,b in zip(f[:-1],x))+f[-1]
def cnt(o,x):
    for c in o['cons']:
        if evf(c,x)!=0: return 0
    fr=o['free']; ys=o['ys']
    base=[(e,evf(f,x),cf) for e,f,cf in ys]
    need={e:(2 if e in o['ge2'] else 1) for e,_,_ in ys}
    if not fr:
        return int(all(v.denominator==1 and v>=need[e] for e,v,cf in base))
    if len(fr)==1:
        nk=2 if fr[0] in o['ge2'] else 1
        lo=Fr(nk); hi=None
        for e,v,cf in base:
            a=cf[0]
            if a>0: b=(v-need[e])/a; hi=b if hi is None or b<hi else hi
            elif a<0: b=(v-need[e])/a; lo=b if b>lo else lo
            elif v<need[e]: return 0
        if hi is None: raise Exception("unbounded")
        n=0
        for k in range(math.ceil(lo), math.floor(hi)+1):
            if all((v-cf[0]*k).denominator==1 for e,v,cf in base): n+=1
        return n
    # 2 free: brute
    B=int(max(abs(v) for v in x))+3; n=0
    nk=[2 if f in o['ge2'] else 1 for f in fr]
    for ks in itertools.product(range(1,B+1),repeat=len(fr)):
        if any(k<m for k,m in zip(ks,nk)): continue
        ok=True
        for e,v,cf in base:
            val=v-sum(c*k for c,k in zip(cf,ks))
            if val.denominator!=1 or val<need[e]: ok=False;break
        n+=ok
    return n
def delta(D,s,t,c):
    tot=0
    for o in D:
        if o['kind']=='END': tot-=o['w']*cnt(o,(s,t)+tuple(c))
        else: tot+=o['w']*cnt(o,(s+1,t+1)+tuple(c))
    return tot
if __name__=="__main__":
    import subprocess,sys
    D=pickle.load(open('d5.pkl','rb'))
    c=(2,3,5)
    out=subprocess.run(['/home/user/s44/f4/latc','/home/user/s44/f4/sk4.txt','14']+[str(x) for x in c],capture_output=True,text=True).stdout
    L={tuple(map(int,l.split()[:2])):int(l.split()[2]) for l in out.split('\n') if l}
    g=lambda s,t:L.get((s,t),0); bad=0
    for s in range(0,12,2):
        for t in range(0,12,2):
            if delta(D,s,t,c)!=g(s+1,t+1)-g(s,t): bad+=1; print(s,t,delta(D,s,t,c),g(s+1,t+1)-g(s,t))
    print("mismatch",bad)
