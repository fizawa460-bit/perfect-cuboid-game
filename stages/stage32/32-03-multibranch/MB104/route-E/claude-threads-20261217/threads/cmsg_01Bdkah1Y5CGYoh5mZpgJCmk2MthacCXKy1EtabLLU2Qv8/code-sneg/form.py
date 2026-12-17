import sys,math
D=int(sys.argv[1])
# sieve sigma and r(k)=sum_{e|k} chi4(e)
sig=[0]*(D+1); r=[0]*(D+1)
for e in range(1,D+1):
    c={1:1,3:-1}.get(e%4,0)
    for k in range(e,D+1,e):
        sig[k]+=e; r[k]+=c
def sneg(d): return 8*sum(n*sig[n]*r[d-4*n] for n in range(1,(d-1)//4+1))
data={}
for f in ['/home/user/w11/s44/sneg_a.txt','/home/user/w11/s44/sneg_b.txt','/home/user/w11/s44/sneg_c.txt']:
    for line in open(f):
        t=line.split()
        if len(t)==2 and t[0].isdigit(): data[int(t[0])]=int(t[1])
print("data check:",[(d,data[d],sneg(d)) for d in sorted(data) if data[d]!=sneg(d)] or "all match",sorted(data))
worst=0;bad=[]
for d in range(5,D+1,4):
    m=(d-1)//2; rhs=m*(d+1)*d*(d-1)//6
    s=sneg(d); ratio=s/rhs
    if s>=rhs: bad.append(d)
    if d<200 or d%20000<4: pass
    worst=max(worst,ratio) if d>100 else worst
    if d in (5,9,13,17,29,101,1001,10001) or d+4>D: print(d,s,rhs,round(ratio,5))
print("bad",bad,"max ratio d>100:",worst)
