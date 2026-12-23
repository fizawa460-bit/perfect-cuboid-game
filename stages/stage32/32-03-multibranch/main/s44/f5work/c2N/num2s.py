# claim 2*: column/row X:  Delta(Q) + sum_{h} Delta(line h+2 point) + sum_h min(0,Delta(wall h point)) >= 0
from numA import ev, walls
import sys
def d(r): return sum(r.get(k,0) for k in ('Snf0','Snf1','Snf2'))-sum(r.get(k,0) for k in ('Enf0','Enf1','Enf2'))
def check(c,axis,X):
    W=[h for h in walls(c)]
    if axis=='s':
        P=[(X,h-X) for h in W if 2<=h-X<=X]; L=[(X,h+2-X) for h in W if 2<=h+2-X<=X]; Q=(X,0)
    else:
        P=[(h-X,X) for h in W if 2<=h-X<X]; L=[(h+2-X,X) for h in W if 2<=h+2-X<X]; Q=(0,X)
    if not P: return None
    res=ev([Q]+L+P,c); D=[d(r) for r in res]
    pos=D[0]+sum(D[1:1+len(L)]); neg=sum(min(0,x) for x in D[1+len(L):])
    old=D[0]+neg
    return pos+neg, (pos+neg)/max(1,-neg), old
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='grid':
        CMAX=int(sys.argv[2]); n=0; bad=0; worst=(9,None); oldbad=0
        for c3 in range(1,CMAX+1):
          for c2 in range(1,c3+1):
            for c1 in range(1,c2+1):
              c=(c1,c2,c3)
              for axis in 'st':
                for X in range(2,2*(c1+c2+c3)+4,2):
                  r=check(c,axis,X)
                  if r is None: continue
                  n+=1; v,ratio,old=r
                  if old<0: oldbad+=1
                  if v<0: bad+=1; print('BAD',c,axis,X,v,flush=True)
                  if ratio<worst[0]: worst=(ratio,(c,axis,X))
        print('checked',n,'bad',bad,'old-scheme bad',oldbad,'worst ratio',worst)
    else:
        a,b,f=map(int,sys.argv[2:5])
        for k in [1,3,10,30,100,300,1000]:
            c=(a*k,b*k,f*k) if mode=='ray' else (a,b,f*k+1)
            best=(9,None)
            for axis in 'st':
                Xs=sorted(set([x+e for x in [2*(c[2]-c[1]-c[0]),2*(c[2]-c[1]+c[0]),2*(c[2]+c[1]-c[0]),2*sum(c), c[2], 2*c[2]] for e in (-4,-2,0,2,4) if x+e>=2 and (x+e)%2==0]))
                for X in Xs:
                    r=check(c,axis,X)
                    if r and r[1]<best[0]: best=(r[1],(axis,X,r[0],r[2]))
            print(c,best,flush=True)
