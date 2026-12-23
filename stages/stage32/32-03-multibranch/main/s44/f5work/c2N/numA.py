import subprocess,sys,itertools,random
def walls(c):
    a,b,d=c; return sorted(set(2*(x*a+y*b+z*d)-2 for x in (1,-1) for y in (1,-1) for z in (1,-1)))
def ev(pts,c):
    inp='\n'.join(f"{a} {b} {c[0]} {c[1]} {c[2]}" for a,b in pts)
    out=subprocess.run(['/home/user/s44/fast/fev2','/home/user/s44/fast/ev.txt'],input=inp,capture_output=True,text=True,env={'PEREV':'1'}).stdout.split('\n')
    res=[]; cur={}
    for l in out:
        if l.startswith('E '):
            p=l.split(); key=p[3]+p[4]; cur[key]=cur.get(key,0)+int(p[5][1:])*int(p[7])
        elif ':' in l: res.append(cur); cur={}
    return res
if __name__=="__main__":
 CMAX=int(sys.argv[1]); worst=(9,None); nbad=0; n=0
 for c3 in range(1,CMAX+1):
   for c2 in range(1,c3+1):
     for c1 in range(1,c2+1):
       c=(c1,c2,c3); W=[h for h in walls(c) if h>=4]
       for axis in 'st':
         for X in range(2, max(W)+3,2):
           if axis=='s': P=[(X,h-X) for h in W if 2<=h-X<=X]; Q=(X,0)
           else: P=[(h-X,X) for h in W if 2<=h-X<X]; Q=(0,X)
           if not P: continue
           res=ev([Q]+P,c); S2=res[0].get('Snf2',0); E2=sum(r.get('Enf2',0) for r in res[1:])
           n+=1
           if S2<E2: nbad+=1; print('BAD',c,axis,X,S2,E2,flush=True)
           if E2>0 and S2/E2<worst[0]: worst=(S2/E2,(c,axis,X,S2,E2))
 print('checked',n,'bad',nbad,'worst ratio',worst)
 