import math
D=20001
r=[0]*(D+1)
for e in range(1,D+1):
    ch=0 if e%2==0 else (1 if e%4==1 else -1)
    if ch:
        for k in range(e,D+1,e): r[k]+=ch
sig=[0]*(D//4+2)
for e in range(1,len(sig)):
    for k in range(e,len(sig),e): sig[k]+=e
mx=(0,0); mx100=0; bad=0; fails=[]
for d in range(5,D+1,4):
    N=(d-1)//4
    s=8*sum(n*sig[n]*r[d-4*n] for n in range(1,N+1))
    T=(d-1)**2*d*(d+1)//12
    rat=s/T
    if s>=T: bad+=1
    if rat>mx[0]: mx=(rat,d)
    if d>100: mx100=max(mx100,rat)
    # bound check
    B=16*math.sqrt(d)*(1+math.log(N))*N*(N+1)*(2*N+1)/6
    if s>B: fails.append(d)
    if d in (5,13,17,29,37,41): print(d,s,T,round(rat,4))
print('violations',bad,'max',mx,'max d>100',round(mx100,4),'bound fails',fails[:5])
for d in (100,101): print(d,1.1*(1+math.log(d))/math.sqrt(d), (1+math.log((d-1)/4))*(d+3)/((d-1)*math.sqrt(d)))
