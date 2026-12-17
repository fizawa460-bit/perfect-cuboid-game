exec(open('fitres.py').read())
S=[a+14*b+c for a,b,c in zip(pw(A,8),mul(pw(A,4),pw(Bt,4)),pw(Bt,8))]
print([ (i,S[i]) for i in range(40) if S[i]])
def s3(n): return sum(d**3 for d in range(1,n+1) if n%d==0)
for k in [1,2,4,8]:
    E4=[0]*X;E4[0]=1
    for n in range(1,X//k+1):
        if k*n<X: E4[k*n]=240*s3(n)
    print(k,[(i,E4[i]) for i in range(40) if E4[i]])
