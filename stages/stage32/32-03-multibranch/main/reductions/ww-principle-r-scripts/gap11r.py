# composite n (n>=4): p = largest prime < n, r = n-p. Non-shared-main W-W capacity bound
# coincidences <= p + r + 6(r1+r2). rows 3-6: r1=r2=r, need j=2p+2r+1 (3/4) or 2p+2r+2 (5/6)
# -> fails to close iff p + 13r >= 2p+2r+1  i.e. p <= 11r-1.  row 2: r1=r-1, r2=r, j=2p+2r+1 -> p <= 11r-7.
import sys
N=int(sys.argv[1])
s=bytearray([1])*(N+1); s[0]=s[1]=0
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
lastp=0; ex36=[]; ex2=[]
for n in range(2,N+1):
    if s[n]: lastp=n; continue
    if n<4: continue
    p=lastp; r=n-p
    if p<=11*r-1: ex36.append(n)
    if p<=11*r-7: ex2.append(n)
print("rows3-6 exceptions",len(ex36),"max",max(ex36),ex36)
print("row2 exceptions",len(ex2),"max",max(ex2),ex2)
