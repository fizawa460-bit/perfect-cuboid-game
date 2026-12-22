from lat import *
import sys
S=int(sys.argv[1]); cmax=int(sys.argv[2])
worst=None;viol=0;cases=0
for c1 in range(1,cmax+1):
  for c2 in range(c1,cmax+1):
    M=Cmodel(3,[c1,c2],S,S)
    # prefix sums
    for La in range(1,S//2+1):
      for Lb in range(La,S//2+1):
        A=sum(v for (s,t),v in M.items() if s%2==0 and t%2==0 and s<=2*La-2 and t<=2*Lb-2)
        D=sum(v for (s,t),v in M.items() if s%2==1 and t%2==1 and s<=2*La-1 and t<=2*Lb-1)
        cases+=1
        if D<A: viol+=1; print('VIOL',c1,c2,La,Lb,A,D)
        if A>0:
          r=A/D
          if worst is None or r>worst[0]: worst=(r,c1,c2,La,Lb,A,D)
    print('done',c1,c2,flush=True)
print('cases',cases,'viol',viol,'worst',worst)
