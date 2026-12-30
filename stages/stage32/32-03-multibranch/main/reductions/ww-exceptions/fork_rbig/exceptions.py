import sys
exec(open('mmgen.py').read().split("if __name__")[0])
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
N=int(sys.argv[1]); RMAX=int(sys.argv[2])
th={}
for row in ['6','34','2']:
    for r in range(1,RMAX+1):
        th[(row,r)]=threshold(row,r)[0]
side={'6':lambda r:4*r+3,'34':lambda r:4*r+4,'2':lambda r:4*r+4}   # need p > side
out=[]
for n in range(4,N+1):
    if isprime(n): continue
    p=n-1
    while not isprime(p): p-=1
    r=n-p
    if r>RMAX: out.append((n,p,r,'r too big')); continue
    bad=[]
    for row in ['6','34','2']:
        mm = p < th[(row,r)]
        so = not (p > side[row](r))
        if mm or so: bad.append(row+(':MM' if mm else '')+(':side' if so else ''))
    if bad: out.append((n,p,r,bad))
for o in out: print(o)
