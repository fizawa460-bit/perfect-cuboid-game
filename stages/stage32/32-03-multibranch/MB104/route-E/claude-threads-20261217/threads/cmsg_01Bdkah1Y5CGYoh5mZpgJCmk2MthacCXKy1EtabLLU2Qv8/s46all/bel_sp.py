import itertools,sys
from bel_tree import check
def legcolors(L,first):
    res=[]
    def rec(s):
        if len(s)==L: res.append(tuple(s));return
        for c in (0,1,2):
            if c!=s[-1]: s.append(c);rec(s);s.pop()
    rec([first]);return res
def spider(p,a):
    for L1 in range(1,p):
        for L2 in range(L1,p):
            L3=p-1-L1-L2
            if L3<L2: continue
            for perm in itertools.permutations((0,1,2)):
                for x in legcolors(L1,perm[0]):
                    for y in legcolors(L2,perm[1]):
                        for z in legcolors(L3,perm[2]):
                            e=[];nxt=1
                            for leg in (x,y,z):
                                prev=0
                                for col in leg: e.append((prev,nxt,col));prev=nxt;nxt+=1
                            if check(p,a,e): return (L1,L2,L3,x,y,z)
if __name__=="__main__":
 for p,a in [(13,2),(13,4)]:
  print(p,a,spider(p,a),flush=True)
