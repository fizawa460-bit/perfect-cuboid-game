LASTX=None
from fractions import Fraction as Fr
def lp_min(c, A, b):
    """minimize c.x s.t. A x <= b, x free (n vars). Returns ('inf',None) infeasible, ('unb',None), ('opt',val)."""
    m=len(A); n=len(c)
    # variables: x+ (n), x- (n), slack (m), artificial (m for rows with b<0)
    # row: A x+ - A x- + s = b ; if b<0 multiply by -1: -A x+ + A x- - s + a = -b
    N=2*n+m
    rows=[]; art=[]
    for i in range(m):
        r=[Fr(0)]*(N)
        for j in range(n): r[j]=Fr(A[i][j]); r[n+j]=-Fr(A[i][j])
        r[2*n+i]=Fr(1); rhs=Fr(b[i])
        if rhs<0:
            r=[-x for x in r]; rhs=-rhs; art.append(i)
        rows.append([r,rhs])
    na=len(art); T=[]
    for k,(r,rhs) in enumerate(rows):
        T.append(r+[Fr(0)]*na+[rhs])
    basis=[]
    for i in range(m):
        if i in art:
            j=N+art.index(i); T[i][j]=Fr(1); basis.append(j)
        else: basis.append(2*n+i)
    W=N+na
    def pivot(pr,pc):
        pv=T[pr][pc]; T[pr]=[x/pv for x in T[pr]]
        for i in range(m):
            if i!=pr and T[i][pc]!=0:
                f=T[i][pc]; Ti=T[i]; Tp=T[pr]
                T[i]=[a-f*b for a,b in zip(Ti,Tp)]
        basis[pr]=pc
    def run(obj):  # obj: list length W (minimize), returns status
        while True:
            # reduced costs
            cb=[obj[j] for j in basis]
            best=None
            for j in range(W):
                if j in basis: continue
                rc=obj[j]-sum(cb[i]*T[i][j] for i in range(m))
                if rc<0: best=j;break   # Bland
            if best is None: return 'opt'
            pc=best; pr=None; ratio=None
            for i in range(m):
                if T[i][pc]>0:
                    q=T[i][-1]/T[i][pc]
                    if ratio is None or q<ratio or (q==ratio and basis[i]<basis[pr]): ratio=q; pr=i
            if pr is None: return 'unb'
            pivot(pr,pc)
    if na:
        obj=[Fr(0)]*N+[Fr(1)]*na
        run(obj)
        val=sum(T[i][-1] for i in range(m) if basis[i]>=N)
        if val>0: return ('inf',None)
        # drive artificials out
        for i in range(m):
            if basis[i]>=N:
                for j in range(N):
                    if T[i][j]!=0: pivot(i,j); break
        # remove artificial columns
        for i in range(m): T[i]=T[i][:N]+[T[i][-1]]
        W2=N
    else:
        W2=N
    nonlocal_W=W2
    obj=[Fr(x) for x in c]+[-Fr(x) for x in c]+[Fr(0)]*m
    # rebind W for run
    def run2(obj):
        while True:
            cb=[obj[j] for j in basis]
            best=None
            for j in range(W2):
                if j in basis: continue
                rc=obj[j]-sum(cb[i]*T[i][j] for i in range(m))
                if rc<0: best=j;break
            if best is None: return 'opt'
            pc=best; pr=None; ratio=None
            for i in range(m):
                if T[i][pc]>0:
                    q=T[i][-1]/T[i][pc]
                    if ratio is None or q<ratio or (q==ratio and basis[i]<basis[pr]): ratio=q; pr=i
            if pr is None: return 'unb'
            pivot(pr,pc)
    st=run2(obj)
    if st=='unb': return ('unb',None)
    val=sum(obj[basis[i]]*T[i][-1] for i in range(m))
    x=[Fr(0)]*n
    for i in range(m):
        j=basis[i]
        if j<n: x[j]+=T[i][-1]
        elif j<2*n: x[j-n]-=T[i][-1]
    global LASTX
    LASTX=x
    return ('opt',val)
if __name__=="__main__":
    # tests: min x+y s.t. x>=1,y>=2, x+y<=10
    print(lp_min([1,1],[[-1,0],[0,-1],[1,1]],[-1,-2,10]))
    print(lp_min([1,1],[[-1,0],[0,-1],[1,1]],[-1,-2,2]))
    print(lp_min([-1,0],[[-1,0],[0,-1]],[-1,-2]))
    print(lp_min([1,-1],[[1,1],[-1,-1],[1,-1]],[3,-3,5]))
