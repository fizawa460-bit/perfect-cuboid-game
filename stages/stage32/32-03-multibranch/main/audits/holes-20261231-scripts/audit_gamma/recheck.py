# independent recheck of G++ thresholds without the 'extra' small-ball bounds
def Q(j): return (j+1)*(j+2)//2
def closes(N,a,k):
    S=0
    for r in range(0,N//a+1):
        if a*r>N: break
        if Q(r)*(N-a*r)+a*S>k*N*N: return r
        S+=Q(r)
    return None
cov={4,8,12,16}
for k in range(1,17):
    o34=[n for n in range(4,401,4) if n not in cov and closes(2*n+5,1,k) is None]
    o56=[]
    for n in range(4,801,4):
        if n in cov: continue
        c1=closes(2*n+6,2,k) is not None
        c2=all(closes(Nj,1,k) is not None for Nj in range(n+3,2*n+6))
        if not(c1 and c2): o56.append(n)
    print(k,'row34',o34,'row56',(min(o56),max(o56)) if o56 else [])
