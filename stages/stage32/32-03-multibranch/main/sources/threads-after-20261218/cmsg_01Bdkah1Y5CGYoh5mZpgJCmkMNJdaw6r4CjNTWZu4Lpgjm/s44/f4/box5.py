from lat import *
import sys,itertools,time
S=int(sys.argv[1]); cmax=int(sys.argv[2])
worst=None;viol=0;cases=0
for cs in itertools.combinations_with_replacement(range(1,cmax+1),3):
    t0=time.time()
    M=Cmodel(4,list(cs),S,S)
    for La in range(1,S//2+1):
      for Lb in range(1,S//2+1):
        A=sum(v for (s,t),v in M.items() if s%2==0 and t%2==0 and s<=2*La-2 and t<=2*Lb-2)
        D=sum(v for (s,t),v in M.items() if s%2==1 and t%2==1 and s<=2*La-1 and t<=2*Lb-1)
        cases+=1
        if D<A: viol+=1; print('VIOL',cs,La,Lb,A,D,flush=True)
        if A>0:
          r=A/D
          if worst is None or r>worst[0]: worst=(r,cs,La,Lb)
    neg=sorted((s,t,M.get((s+1,t+1),0)-M.get((s,t),0)) for (s,t) in [(s,t) for s in range(0,S-1,2) for t in range(0,S-1,2)] if M.get((s+1,t+1),0)-M.get((s,t),0)<0)
    print('done',cs,round(time.time()-t0,1),'negDelta',neg[:8],flush=True)
print('cases',cases,'viol',viol,'worst',worst)
