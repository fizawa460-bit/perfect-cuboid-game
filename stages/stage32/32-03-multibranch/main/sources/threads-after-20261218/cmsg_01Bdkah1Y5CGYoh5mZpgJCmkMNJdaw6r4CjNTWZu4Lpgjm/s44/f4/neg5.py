from lat import *
import sys,itertools,time
S=int(sys.argv[1]); cmax=int(sys.argv[2])
for cs in itertools.combinations_with_replacement(range(1,cmax+1),3):
    t0=time.time()
    M=Cmodel(4,list(cs),S,S)
    neg=[(s,t,M.get((s+1,t+1),0)-M.get((s,t),0)) for s in range(0,S-1,2) for t in range(0,S-1,2) if M.get((s+1,t+1),0)-M.get((s,t),0)<0]
    print('done',cs,round(time.time()-t0,1),'negDelta',len(neg),neg[:6],flush=True)
