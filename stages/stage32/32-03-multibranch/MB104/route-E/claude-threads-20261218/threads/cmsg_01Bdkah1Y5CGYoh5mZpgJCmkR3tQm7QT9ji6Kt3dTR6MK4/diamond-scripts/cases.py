"""Diamond receipt under explicit outer-slot patterns (x slots 5,6,7 ; n4 slots 5,6,7 with x5=n4_7=y, x7=n4_5=y')."""
import math, itertools, geo, clusters
pi=math.pi
def diamond_lab(y,zx,yp,zn):
    y,zx,yp,zn=[('F' if v in ('C','F') else 'S') for v in (y,zx,yp,zn)]   # 'C' (P competitor) == clusters' 'F'
    x=['S',3,2,1,'S',y,zx,yp]; n4=['S',1,0,3,'S',yp,zn,y]
    return [x,n4], clusters.diamond()[1]
def RD(s,y,zx,yp,zn,S=(0,1,2,3),N=1<<15):
    us,links=diamond_lab(y,zx,yp,zn)
    return clusters.receipt(us,links,S,s,N)
if __name__=='__main__':
    for s in [1.2,1.2375,1.3375,1.5,1.7,2.0]:
        row=[]
        for pat in [('F','F','F','F'),('F','S','F','S'),('S','F','S','F'),('S','S','S','S'),('F','S','S','F'),('F','F','S','S')]:
            row.append("%s:%.4f"%("".join(pat),RD(s,*pat)))
        # min over subsets with all-F
        us,links=diamond_lab('F','F','F','F')
        mn=min(clusters.receipt(us,links,S,s,1<<15) for k in range(1,5) for S in itertools.combinations(range(4),k))
        print("s=%.4f "%s+" ".join(row)+" minS(FFFF)=%.4f"%mn, flush=True)
