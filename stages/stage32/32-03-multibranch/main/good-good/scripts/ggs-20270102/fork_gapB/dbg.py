import numpy as np, sys
m=3; N=2*m+4
buf=np.fromfile(f'simple{m}.bin').reshape(-1,N,3)
def O_of(cv,a,bb,cc):
    S=buf[cv,:,0]+1j*buf[cv,:,1]
    za,zb,zc=S[a],S[bb],S[cc]; al=2*(zb+zc-2*za)/(zb-zc); be=2*(zb-za)-al*zb
    O=[]
    for i in range(N):
        if i in (a,bb,cc): continue
        w=(al*S[i]+be)/(S[i]-za); s=np.sqrt(w*w-4); t=(w+s)/2; z=np.sqrt(t); O+= [z,-z,1/z,-1/z]
    return np.array(O)
def mob(p,q,t):
    a,b,c=p; l=((t-a)*(c-b))/((t-b)*(c-a)); a,b,c=q
    return (a*(c-b)-l*b*(c-a))/((c-b)-l*(c-a))
O=O_of(0,0,1,2)
print(np.round(O,4))
p=(O[0],O[1],O[10]); q=(O[10],O[11],O[0])
im=np.array([mob(p,q,t) for t in O]); print(np.round(im,4))
print([np.abs(O-v).min() for v in im])
print('----')
O=O_of(2,0,2,5); print(np.round(O,5))
p=(O[4],O[5],O[6]); q=(O[5],O[4],O[14])
im=np.array([mob(p,q,t) for t in O]); print(np.round(im,5)); print(np.round([np.abs(O-v).min() for v in im],8))
