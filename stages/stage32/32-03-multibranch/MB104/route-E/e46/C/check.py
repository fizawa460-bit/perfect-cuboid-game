import numpy as np, pickle, sys
from solve import BP
def sylv_min(p,q):
    n=len(p)-1
    S=np.zeros((2*n,2*n),complex)
    for i in range(n): S[i,i:i+n+1]=p[::-1]; S[n+i,i:i+n+1]=q[::-1]
    s=np.linalg.svd(S,compute_uv=False); return s[-1]/s[0]
def good(n,x):
    p=x[:n+1]; q=x[n+1:]
    return sylv_min(p,q)>1e-8
if __name__=="__main__":
    n,prof,ys,sols=pickle.load(open(sys.argv[1],'rb'))
    g=[s for s in sols if good(n,s[0])]
    # dedupe by normalized coefficients
    out=[]
    for x,c in g:
        if not any(np.allclose(x,y[0],atol=1e-5) for y in out): out.append((x,c))
    print(len(sols),'->',len(out))
    pickle.dump((n,prof,ys,out),open(sys.argv[1],'wb'))
