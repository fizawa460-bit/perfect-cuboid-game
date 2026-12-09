import pickle,sys
sys.argv=['x','5','120']
src=open('refine.py').read().split("res=[]\nfor i,(N,D,dbl)")[0]
exec(src)
import mpmath as mp
data=[d for d in data if tuple(len(d[2][y]) for y in range(2,6)) in [(0,0,2,2),(2,2,0,0),(0,2,0,2),(2,0,0,2),(2,0,2,0),(0,2,2,0)]]
print(len(data))
for N,D,dbl in data:
    c,err=refine(N,D,dbl)
    pat=tuple(len(dbl[y]) for y in range(2,6))
    mp.mp.dps=60
    print(pat,[mp.nstr(v,12) for v in c],mp.nstr(err,3))
