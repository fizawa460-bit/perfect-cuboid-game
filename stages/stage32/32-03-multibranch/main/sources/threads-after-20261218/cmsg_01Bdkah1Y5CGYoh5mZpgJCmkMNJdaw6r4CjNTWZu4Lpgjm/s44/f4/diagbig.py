from diag import dcheck
from anti import grid
for c,S in [((1,1,10),36),((2,2,12),36),((1,1,14),40),((1,3,14),40),((1,1,20),48),((2,2,20),48),((1,1,28),64),((1,2,28),64)]:
    f,w=dcheck(grid('sk4.txt',S,c),S); print(c,S,'fails',len(f),f[:3],'worst',round(w,3),flush=True)
