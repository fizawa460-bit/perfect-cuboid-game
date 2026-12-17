import itertools,sys
from bel_tree import check
from bel_sp import legcolors
def sp(p,a,L1,L2):
    L3=p-1-L1-L2
    for perm in itertools.permutations((0,1,2)):
        for x in legcolors(L1,perm[0]):
            for y in legcolors(L2,perm[1]):
                for z in legcolors(L3,perm[2]):
                    e=[];nxt=1
                    for leg in (x,y,z):
                        prev=0
                        for col in leg: e.append((prev,nxt,col));prev=nxt;nxt+=1
                    if check(p,a,e): return ''.join(map(str,x))+'|'+''.join(map(str,y))+'|'+''.join(map(str,z))
if __name__=='__main__':
    p,a=int(sys.argv[1]),int(sys.argv[2])
    for L1 in (1,2,3):
        for L2 in range(L1,(p-1-L1)//2+1):
            r=sp(p,a,L1,L2)
            if r: print(p,a,L1,L2,r,flush=True);break
        else: continue
        break
