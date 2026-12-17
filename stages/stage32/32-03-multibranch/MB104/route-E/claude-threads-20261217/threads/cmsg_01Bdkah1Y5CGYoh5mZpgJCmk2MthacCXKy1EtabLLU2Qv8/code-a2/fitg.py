import sys
exec(open('fit4.py').read().split("T=[0]*X")[0])
b={int(l.split()[0]):int(l.split()[1]) for l in open('/home/user/w11/a2/adj2f.txt')}
T=[0]*X
ds=[d for d in range(1,X,2) if d in b and (d in a or d<5)]
for d in ds: T[d]=b.get(d,0)-2*a.get(d,0)
mode=sys.argv[3] if len(sys.argv)>3 else 'g'
if mode=='gF':
    Qs=[0]*X; R=T[:]
    for i in range(X-1):
        c=R[i+1]; Qs[i]=c
        for j in range(1,X-i): R[i+j]-=c*F[j]
    print('g/F int', all(isinstance(v,int) for v in Qs), Qs[:12])
    cols=[d-1 for d in ds]; T=Qs
else:
    cols=ds
rk,inc=rank_and_check(rows,cols,T)
print(sys.argv[1:],'rows',len(rows),'rank',rk,'points',len(cols),'incons',inc)
