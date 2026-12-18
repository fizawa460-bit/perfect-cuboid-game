from flow import feas
from anti import grid
for c,S in [((1,1,10),36),((2,2,12),36),((1,1,14),40),((1,3,14),40),((1,1,20),48),((1,1,28),64)]:
    d,tot=feas(grid('sk4.txt',S,c),S); print(c,S,'deficit',d,flush=True)
