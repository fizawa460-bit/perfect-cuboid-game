import sys
from nb2 import elems,cs
from collections import Counter
def norm(T): return tuple(sorted(tuple(sorted(e)) for e in T))
def key(x1,x2,T1,T2): return (tuple(x1),tuple(x2),norm(T1),norm(T2))
def wflip(e,a):
    x1,x2,T1,T2,_=e
    tau2=[t for t in T2 if a in t][0]; c=tau2[0]+tau2[1]-a
    a2=x2[a]; c2=x2[c]
    if a2==a or c2==c or a2==c: return None
    x2n=list(x2); x2n[a]=c2;x2n[c2]=a;x2n[c]=a2;x2n[a2]=c
    T2n=[t for t in T2 if t!=tau2]; T1n=list(T1)+[(a2,c2)]
    pts=[p for t in T1n+T2n for p in t]
    return key(x1,x2n,T1n,T2n)
def bflip(e,a):
    x1,x2,T1,T2,_=e
    tau1=[t for t in T1 if a in t][0]; b=tau1[0]+tau1[1]-a
    a1=x1[a]; b1=x1[b]
    if a1==a or b1==b or a1==b: return None
    x1n=list(x1); x1n[a]=b1;x1n[b1]=a;x1n[b]=a1;x1n[a1]=b
    T1n=[t for t in T1 if t!=tau1]; T2n=list(T2)+[(a1,b1)]
    pts=[p for t in T1n+T2n for p in t]
    return key(x1n,x2,T1n,T2n)
if __name__=="__main__":
  parts=tuple(map(int,sys.argv[1].split(',')))
  args=list(map(int,sys.argv[2:4])) if len(sys.argv)>2 else [None,None]
  n,nu,E=elems(parts,*args)
  cls={key(*e[:4]):e[4] for e in E}
  ttf=[e for e in E if e[4]==(True,True,False)]
  stat=Counter();imgW=Counter();imgB=Counter()
  for e in ttf:
      T1pts={p for t in e[2] for p in t};T2pts={p for t in e[3] for p in t}
      ov=sorted(T1pts&T2pts)
      stat[('nov',len(ov))]+=1
      for a in ov[:1]:
          w=wflip(e,a);b=bflip(e,a)
          for nm,r,img in (('W',w,imgW),('B',b,imgB)):
              if r is None or r=='NOTDISJ': stat[(nm,str(r))]+=1
              else:
                  stat[(nm,cls.get(r,'MISSING'))]+=1; img[r]+=1
  print(stat)
  print('W multiplicity',Counter(imgW.values()),' B multiplicity',Counter(imgB.values()))
  inv=[e for e in E if e[4][2] and not(e[4][0] and e[4][1])]
  print('TTF',len(ttf),'inv',len(inv),Counter(e[4] for e in inv))
def dflip(e,a):
    x1,x2,T1,T2,_=e
    tau1=[t for t in T1 if a in t][0]; b=tau1[0]+tau1[1]-a
    tau2=[t for t in T2 if a in t][0]; c=tau2[0]+tau2[1]-a
    a1,b1,a2,c2=x1[a],x1[b],x2[a],x2[c]
    if len({a,b,a1,b1})<4 or len({a,c,a2,c2})<4: return None
    x1n=list(x1); x1n[a]=b1;x1n[b1]=a;x1n[b]=a1;x1n[a1]=b
    x2n=list(x2); x2n[a]=c2;x2n[c2]=a;x2n[c]=a2;x2n[a2]=c
    T1n=[t for t in T1 if t!=tau1]+[(a2,c2)]; T2n=[t for t in T2 if t!=tau2]+[(a1,b1)]
    pts=[p for t in T1n+T2n for p in t]
    return key(x1n,x2n,T1n,T2n)
