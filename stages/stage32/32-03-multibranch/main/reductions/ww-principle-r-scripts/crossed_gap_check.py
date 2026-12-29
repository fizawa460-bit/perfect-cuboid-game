N=300000
s=bytearray([1])*(N+1); s[0]=s[1]=0
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
lastp=0; ex36=[]; ex2=[]
for n in range(2,N+1):
    if not s[n]:
        p=lastp; r=n-p
        if not (p+13*r < 2*p+2*r+1): ex36.append(n)          # rows 3-6 (needed >= 2p+2r+1)
        if not (p+13*r-7 < 2*p+2*r+1): ex2.append(n)          # row 2
    else: lastp=n
print("rows3-6",len(ex36),max(ex36),ex36)
print("row2",len(ex2),max(ex2),ex2)
