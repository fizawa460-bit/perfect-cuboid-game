import sys, numpy as np
rows=[]
for fn in sys.argv[1:]:
    for l in open(fn):
        if l.startswith('#'): continue
        x=l.split()
        if len(x)==8: rows.append([int(v) for v in x[1:]])
R=np.array(rows); n=R[0,0]
nd, ns, nc, g1, g2, g3 = R[:,1],R[:,2],R[:,3],R[:,4],R[:,5],R[:,6]
print('n=%d covers %d  double %d cone %d'%(n,len(R),nd[0],nc[0]))
print('seeded cones: min %d mean %.2f max %d of %d'%(ns.min(),ns.mean(),ns.max(),nc[0]))
need=(4*n-4)/3
for name,g in (('adjacent (1.53)',g1),('<=2.45',g2),('<=3.06',g3)):
    f=g/nd
    print('%-16s good double frac: min %.3f mean %.3f ; covers with good > (4n-4)/3=%.2f: %d / %d ; covers with all double good: %d'%(name,f.min(),f.mean(),need,(g>need).sum(),len(R),(g==nd).sum()))
