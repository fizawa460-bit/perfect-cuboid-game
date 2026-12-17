import sys,itertools
from tree import check
from construct import isprime
def legcolors(L,first):
    # all proper colorings of a path of L edges with first edge color fixed
    res=[]
    def rec(s):
        if len(s)==L: res.append(s[:]);return
        for c in (0,1,2):
            if c!=s[-1]: s.append(c);rec(s);s.pop()
    rec([first]);return res
def spider(p,a,c,limit=None):
    n=p
    for L1 in range(1,p-1):
        for L2 in range(1,p-1-L1):
            L3=p-1-L1-L2
            if L3<1 or not (L1<=L2<=L3): pass
            if L3<1: continue
            for perm in itertools.permutations((0,1,2)):
                A=legcolors(L1,perm[0]);B=legcolors(L2,perm[1]);C=legcolors(L3,perm[2])
                for x in A:
                  for y in B:
                    for z in C:
                        e=[];nxt=1
                        for leg in (x,y,z):
                            prev=0
                            for col in leg:
                                e.append((prev,nxt,col));prev=nxt;nxt+=1
                        if check(n,e,a,c): return (L1,L2,L3,x,y,z)
    return None
if __name__=="__main__":
 for (p,a,c) in [(11,4,4),(13,2,6),(13,4,4),(13,6,2)]:
  print(p,a,c,spider(p,a,c),flush=True)
