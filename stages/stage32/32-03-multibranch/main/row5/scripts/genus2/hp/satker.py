import math
def int_kernel(Mint):
    """Mint: m x N integer rows. Return Z-basis of {k in Z^N : Mint k = 0} (saturated)."""
    m=len(Mint); N=len(Mint[0])
    A=[row[:] for row in Mint]
    U=[[int(i==j) for j in range(N)] for i in range(N)]  # columns ops: track U (N x N), A <- A U
    def colop(i,j,q):  # col_j -= q col_i
        for r in range(m): A[r][j]-=q*A[r][i]
        for r in range(N): U[r][j]-=q*U[r][i]
    def swap(i,j):
        for r in range(m): A[r][i],A[r][j]=A[r][j],A[r][i]
        for r in range(N): U[r][i],U[r][j]=U[r][j],U[r][i]
    c0=0
    for r in range(m):
        if c0>=N: break
        while True:
            nz=[j for j in range(c0,N) if A[r][j]!=0]
            if not nz: break
            p=min(nz,key=lambda j:abs(A[r][j])); swap(c0,p)
            done=True
            for j in range(c0+1,N):
                if A[r][j]!=0:
                    colop(c0,j,A[r][j]//A[r][c0]); 
                    if A[r][j]!=0: done=False
            if done: break
        if any(A[r][j]!=0 for j in range(c0,c0+1)): c0+=1
    return [[U[i][j] for i in range(N)] for j in range(c0,N)]
