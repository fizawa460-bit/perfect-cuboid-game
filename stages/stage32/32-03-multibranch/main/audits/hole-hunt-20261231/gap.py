N=2200001
s=bytearray([1])*N; s[0]=s[1]=0
for i in range(2,int(N**0.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
lp=0; ex15=[]; ex11=[]; ex11r2=[]
for n in range(4,N):
    if s[n]: lp=n; continue
    # largest prime < n
    p=lp; r=n-p
    if not p>15*r: ex15.append(n)
    if not p>=11*r: ex11.append(n)
    if not p>=11*r-7: ex11r2.append(n)
print(len(ex15),max(ex15),ex15)
print(len(ex11),max(ex11)); print(len(ex11r2),max(ex11r2))
