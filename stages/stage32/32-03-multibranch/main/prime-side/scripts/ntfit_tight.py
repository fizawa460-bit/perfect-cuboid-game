import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from fastchi import ntot as NT
def C(n,k): return tuple([2]*k+[1]*(n-2*k))
for n in range(int(sys.argv[1]),int(sys.argv[2]),2):
    d5=(C(n,2),C(n,(n-3)//2),C(n,(n-3)//2),C(n,(n-1)//2),C(n,(n-1)//2))
    q=(n-3)//2
    A4=tuple([4]+[2]*((n-5)//2)+[1])
    d4=(C(n,q),C(n,q),A4,A4)
    print(n,NT(n,d5),NT(n,d4),flush=True)
