from lat import *
import sys,itertools,time
S=int(sys.argv[1]); rests=[tuple(map(int,x.split(','))) for x in sys.argv[2:]]
viol=0;cases=0;worst=None
for cs in rests:
    t0=time.time()
    M=Cmodel(4,list(cs),S,S)
    for La in range(1,S//2+1):
      for Lb in range(1,S//2+1):
        A=sum(v for (s,t),v in M.items() if s%2==0 and t%2==0 and s<=2*La-2 and t<=2*Lb-2)
        D=sum(v for (s,t),v in M.items() if s%2==1 and t%2==1 and s<=2*La-1 and t<=2*Lb-1)
        cases+=1
        if D<A: viol+=1; print('VIOL',cs,La,Lb,A,D,flush=True)
        if A>0 and (worst is None or A/D>worst[0]): worst=(A/D,cs,La,Lb)
    neg=[(s,t,M.get((s+1,t+1),0)-M.get((s,t),0)) for s in range(0,S-1,2) for t in range(0,S-1,2) if M.get((s+1,t+1),0)-M.get((s,t),0)<0]
    print('done',cs,round(time.time()-t0,1),'negDelta',neg[:10],flush=True)
print('cases',cases,'viol',viol,'worst',worst)
