import itertools,sys
from bel_tree import check
from bel_sp import legcolors
def sp22(p,a):
    L3=p-5
    for perm in itertools.permutations((0,1,2)):
        for x in legcolors(2,perm[0]):
            for y in legcolors(2,perm[1]):
                for z in legcolors(L3,perm[2]):
                    e=[];nxt=1
                    for leg in (x,y,z):
                        prev=0
                        for col in leg: e.append((prev,nxt,col));prev=nxt;nxt+=1
                    if check(p,a,e): return ''.join(map(str,x))+'|'+''.join(map(str,y))+'|'+''.join(map(str,z))
if __name__=='__main__':
    for p in map(int,sys.argv[1:]):
        m=(p-1)//2
        for a in range(2,m,2):
            if (m-a)%2: continue
            print(p,a,sp22(p,a),flush=True)
