import sys
from conn import conn
def r(l): return tuple(sorted(l,reverse=True))
for j in map(int,sys.argv[1:]):
    print(j, conn(r([2]*(2*j)+[1,1]), r([4]*j+[2]), r([4]*j+[2])),flush=True)
