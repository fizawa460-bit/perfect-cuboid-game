import sys,itertools,subprocess,time
sk=sys.argv[1]; S=int(sys.argv[2]); k=int(sys.argv[3]); cmax=int(sys.argv[4])
for cs in itertools.combinations_with_replacement(range(1,cmax+1),k):
    t0=time.time()
    out=subprocess.run(['./latc',sk,str(S)]+[str(c) for c in cs],capture_output=True,text=True).stdout
    M={}
    for l in out.split('\n'):
        if l: s,t,v=map(int,l.split()); M[(s,t)]=v
    g=lambda s,t:M.get((s,t),0)
    neg=[(s,t,g(s+1,t+1)-g(s,t)) for s in range(0,S-1,2) for t in range(0,S-1,2) if g(s+1,t+1)<g(s,t)]
    viol=0;worst=0
    for La in range(1,S//2+1):
        for Lb in range(1,S//2+1):
            A=sum(v for (s,t),v in M.items() if s%2==0 and s<=2*La-2 and t<=2*Lb-2)
            D=sum(v for (s,t),v in M.items() if s%2==1 and s<=2*La-1 and t<=2*Lb-1)
            if D<A: viol+=1
            if D>0: worst=max(worst,A/D)
    print(cs,round(time.time()-t0,1),'negDelta',len(neg),neg[:4],'boxviol',viol,'worstA/D',round(worst,3),flush=True)
