import sys,subprocess
def grid(sk,S,c):
    out=subprocess.run(['./latc',sk,str(S)]+[str(x) for x in c],capture_output=True,text=True).stdout
    M={}
    for l in out.split('\n'):
        if l: s,t,v=map(int,l.split()); M[(s,t)]=v
    return M
def check(M,S):
    g=lambda s,t:M.get((s,t),0)
    D=lambda s,t:g(s+1,t+1)-g(s,t)
    worst=0.0; fails=[]
    for L in range(2,S-2,2):  # deficit level L (s+t=L, even s,t)
        # deficit at s=0..L step 2 ; slack nodes u=0..L-2 step2 at level L-2: D(u,L-2-u)
        defi=[max(0,-D(s,L-s)) for s in range(0,L+1,2)]
        if not any(defi): continue
        sl=[max(0,D(u,L-2-u)) for u in range(0,L-1,2)]
        # deficit s (index i=s/2) adjacent to slack u=s-2 (i-1) and u=s (i)
        # greedy left to right: use left slack first
        rem=sl[:]; ok=True; used=0
        for i,d in enumerate(defi):
            if d==0: continue
            for j in (i-1,i):
                if 0<=j<len(rem) and d>0:
                    x=min(d,rem[j]); rem[j]-=x; d-=x
            if d>0: ok=False; fails.append((L,2*i,defi[i]))
        tot=sum(defi); cap=sum(sl)
        worst=max(worst,tot/cap if cap else 9)
    return fails,worst
if __name__=='__main__':
    sk=sys.argv[1];S=int(sys.argv[2]);c=list(map(int,sys.argv[3:]))
    f,w=check(grid(sk,S,c),S); print(c,'fails',f[:5],'worst',round(w,3))
