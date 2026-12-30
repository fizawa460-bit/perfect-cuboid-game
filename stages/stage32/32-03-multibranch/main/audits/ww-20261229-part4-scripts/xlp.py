# exact LP (Fractions), two-phase simplex with Bland's rule.
from fractions import Fraction as F
def solve(nv, rows, c, sense='min'):
    """rows: list of (dict{var:coef}, op in '<=','>=','==', rhs). vars x>=0. minimize c.x.
    returns (status, value, x)"""
    # build tableau
    R=[]
    for co,op,b in rows:
        co={k:F(v) for k,v in co.items()}; b=F(b)
        if b<0:
            co={k:-v for k,v in co.items()}; b=-b
            op={'<=':'>=','>=':'<=','==':'=='}[op]
        R.append((co,op,b))
    m=len(R); ns=sum(1 for r in R if r[1]!='=='); 
    # columns: x(nv), slacks, artificials
    cols=nv; slack={};art={}
    for i,(co,op,b) in enumerate(R):
        if op!='==': slack[i]=cols; cols+=1
    for i,(co,op,b) in enumerate(R):
        if op!='<=': art[i]=cols; cols+=1
    T=[[F(0)]*(cols+1) for _ in range(m)]
    basis=[0]*m
    for i,(co,op,b) in enumerate(R):
        for k,v in co.items(): T[i][k]=v
        if op=='<=': T[i][slack[i]]=F(1); basis[i]=slack[i]
        elif op=='>=': T[i][slack[i]]=F(-1); T[i][art[i]]=F(1); basis[i]=art[i]
        else: T[i][art[i]]=F(1); basis[i]=art[i]
        T[i][cols]=b
    def run(obj, allowed):
        # obj: list len cols (minimize). reduced costs
        while True:
            # compute reduced cost
            cb=[obj[basis[i]] for i in range(m)]
            enter=None
            for j in range(cols):
                if j not in allowed or j in basis: continue
                rc=obj[j]-sum(cb[i]*T[i][j] for i in range(m) if T[i][j]!=0)
                if rc<0: enter=j; break
            if enter is None: return 'opt'
            best=None
            for i in range(m):
                if T[i][enter]>0:
                    r=T[i][cols]/T[i][enter]
                    if best is None or r<best[0] or (r==best[0] and basis[i]<basis[best[1]]): best=(r,i)
            if best is None: return 'unb'
            i=best[1]; pv=T[i][enter]
            T[i]=[v/pv for v in T[i]]
            for k in range(m):
                if k!=i and T[k][enter]!=0:
                    f=T[k][enter]; T[k]=[a-f*b for a,b in zip(T[k],T[i])]
            basis[i]=enter
    obj1=[F(0)]*cols
    for i,j in art.items(): obj1[j]=F(1)
    run(obj1,set(range(cols)))
    val=sum(T[i][cols] for i in range(m) if basis[i] in art.values())
    if val>0: return ('infeasible',None,None)
    # drive out artificials at zero level: just forbid them
    allowed=set(range(cols))-set(art.values())
    # pivot artificial basics out if possible
    for i in range(m):
        if basis[i] in art.values():
            for j in allowed:
                if T[i][j]!=0 and j not in basis:
                    pv=T[i][j]; T[i]=[v/pv for v in T[i]]
                    for k in range(m):
                        if k!=i and T[k][j]!=0:
                            f=T[k][j]; T[k]=[a-f*b for a,b in zip(T[k],T[i])]
                    basis[i]=j; break
    obj=[F(0)]*cols
    for k,v in c.items(): obj[k]=F(v) if sense=='min' else -F(v)
    st=run(obj,allowed)
    x=[F(0)]*nv
    for i in range(m):
        if basis[i]<nv: x[basis[i]]=T[i][cols]
    if st=='unb': return ('unbounded',None,x)
    v=sum(F(c.get(k,0))*x[k] for k in range(nv))
    return ('ok',v,x)
if __name__=='__main__':
    # test: min x+y s.t. x+2y>=4, 3x+y>=6
    print(solve(2,[({0:1,1:2},'>=',4),({0:3,1:1},'>=',6)],{0:1,1:1}))
    print(solve(2,[({0:1,1:1},'<=',1),({0:1},'>=',2)],{0:1}))
