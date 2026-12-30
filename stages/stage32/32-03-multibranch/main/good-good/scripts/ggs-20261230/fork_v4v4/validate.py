import numpy as np
exec(open('invfilter.py').read().split("\nif __name__=='__main__'")[0])
L=legs(3)
for idx in (0,500,3333,7199):
    desc,O,lab=L[idx]; N=len(O)
    for V in V4:
        im=(V@O.T).T; im/=np.linalg.norm(im,axis=1,keepdims=True)
        dd=np.abs(im[:,0,None]*O[None,:,1]-im[:,1,None]*O[None,:,0]).min(axis=1)
        print(idx,(dd<TOL).sum(),N, end=' | ')
    # min pairwise distance of O (distinctness)
    D=np.abs(O[:,0,None]*O[None,:,1]-O[:,1,None]*O[None,:,0]); np.fill_diagonal(D,1)
    print('minsep',D.min())
