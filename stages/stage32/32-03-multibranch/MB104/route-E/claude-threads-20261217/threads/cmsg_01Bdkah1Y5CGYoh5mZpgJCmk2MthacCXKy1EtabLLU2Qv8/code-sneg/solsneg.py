exec(open('fitres.py').read())
data={}
for f in ['/home/user/w11/s44/sneg_a.txt','/home/user/w11/s44/sneg_b.txt','/home/user/w11/s44/sneg_c.txt']:
    for line in open(f):
        t=line.split()
        if len(t)==2 and t[0].isdigit(): data[int(t[0])]=int(t[1])
ds=sorted(data)
B=basisR(10,1,True)
for b in B: print(b[0], [b[1][d] for d in range(1,30) if d%4==1])
n=len(B)
M=[[Fr(b[1][d]) for b in B]+[Fr(data[d])] for d in ds]
R,pv=rref(M)
print(pv)
for r in R: print([str(x) for x in r])
