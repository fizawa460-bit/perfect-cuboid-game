import pickle,numpy as np
S=[]
for s in [11,12]: S+=pickle.load(open('s_%d.pkl'%s,'rb'))
for v,lam in S[:60]:
    c=1/(2*lam)
    if abs(c+1)<0.01:
        a1,a0,b0,c1,c0,d0=v
        print(np.round(np.roots([1,a1,a0]),4),np.round(-b0,4),np.round(np.roots([1,c1,c0]),4),np.round(-d0,4))
        break
