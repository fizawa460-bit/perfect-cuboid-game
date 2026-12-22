import sys
from anti import grid
S=int(sys.argv[1]);c=list(map(int,sys.argv[2:]))
M=grid('sk3.txt',S,c)
for t in range(0,S-1):
    print('%2d'%t,' '.join('%4s'%(M.get((s,t),0)//384 if M.get((s,t),0)%384==0 else '?') if (s+t)%2==0 else '   .' for s in range(0,S-1)))
