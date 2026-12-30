import sys
src=open('famlp.py').read(); exec(src[:src.index("if __name__=='__main__':\n    log")])
Qs=[(1,2,1),(2,1,2)]
for f,H in [(3,2),(6,2),(8,2),(10,0),(14,0)]:
    best=None
    for D in opts(Qs,3):
        res=prange(D,3,f,H,3)
        if res:
            lo,hi,x,V=res
            if best is None or hi is None or (best[1] is not None and hi>best[1]): best=(lo,hi)
    print(f,H,best)
