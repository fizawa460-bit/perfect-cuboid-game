import sys,numpy as np
exec(open('legs.py').read().split("if __name__==")[0])
exec(open('invsearch.py').read())
m=int(sys.argv[1]); slack=int(sys.argv[2])
L=legs(m); nl=0; ni=0; out=0
for desc,O,lab in L:
    f=search(O,slack)
    if f: nl+=1; ni+=len(f); out+=sum(1 for M in f if not inoct(M))
print('m',m,'slack',slack,'legs',len(L),'legs w/ extra',nl,'extra inv',ni,'outside oct',out)
