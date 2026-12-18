import sys,itertools,os,tempfile
from anti import grid
from diag import dcheck
sk=sys.argv[1];S=int(sys.argv[2]);k=int(sys.argv[3]);cmax=int(sys.argv[4]);onlynoab=len(sys.argv)>5
lines=[l for l in open(sk) if l.strip()]
bad={}
for li,l in enumerate(lines):
    if onlynoab and ' ab' in l: continue
    fn='/tmp/ps_%d.txt'%os.getpid(); open(fn,'w').write(l)
    for c in itertools.combinations_with_replacement(range(1,cmax+1),k):
        M=grid(fn,S,c)
        if not M: continue
        f,w=dcheck(M,S)
        if f: bad.setdefault(li,[]).append((c,f[0]))
    print(li,l.strip(),'BAD' if li in bad else 'ok',bad.get(li,[])[:2],flush=True)
print('nbad',len(bad))
