import sys
from anti import grid
S=int(sys.argv[1]);w=int(sys.argv[2]);c=list(map(int,sys.argv[3:]))
M=grid('sk4.txt',S,c)
g=lambda s,t:M.get((s,t),0)
s,t=(max(0,w),max(0,-w));P=0;out=[]
while s<=S-3 and t<=S-3:
    d=g(s+1,t+1)-g(s,t);P+=d;out.append((s,t,g(s,t)//1536,g(s+1,t+1)//1536,d//1536,P//1536)); s+=2;t+=2
for o in out: print(o)
