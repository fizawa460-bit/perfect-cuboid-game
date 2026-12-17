import sys
sys.argv=['x',str((1<<61)-1),'12']
exec(open('eng2.py').read().split("if __name__")[0])
def rat(x):
    for den in range(1,20000):
        n=x*den%PR
        if n<10**9: return '%d/%d'%(n,den)
        if PR-n<10**9: return '%d/%d'%(n-PR,den)
def F1(r,C,k):
    P=single(r,C,k+1); Pq={a:qser(v) for a,v in P.items()}
    tot=[0]*(Q+1)
    for i in range(0,k+2):
        a=k+1-i
        if a<0: continue
        A=Pq[a].get(0,[0]*(Q+1))
        t=qmul(PF[i],A); tot=[(x+y)%PR for x,y in zip(tot,t)]
    return tot
for r in range(4):
    for k in (1,2):
        f=F1(r,[0,0,0,0],k)
        print(r,k,[rat(f[i]*(1 if k==1 else 2)%PR) for i in range(6)])
