import sys
from anti import grid
S=int(sys.argv[1]);c=list(map(int,sys.argv[2:]))
M=grid('sk4.txt',S,c); g=lambda s,t:M.get((s,t),0)
n=S//2
# prefix sums
A=[[0]*(n+1) for _ in range(n+1)];D=[[0]*(n+1) for _ in range(n+1)]
for i in range(1,n+1):
    for j in range(1,n+1):
        A[i][j]=g(2*i-2,2*j-2)+A[i-1][j]+A[i][j-1]-A[i-1][j-1]
        D[i][j]=g(2*i-1,2*j-1)+D[i-1][j]+D[i][j-1]-D[i-1][j-1]
w=max((A[i][j]/D[i][j],i,j) for i in range(1,n) for j in range(1,n))
print(c,S,'worst A/D',round(w[0],4),'at La,Lb',w[1:])
