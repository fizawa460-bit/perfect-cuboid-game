import sys, pickle, collections, numpy as np
sys.argv=['x','/tmp/claude-0/near55_all.pkl','/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0/speedup-20261118/data5/all_5.pkl']
exec(open('/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/e32/s1_structure.py').read().split('stat = collections.Counter()')[0])
def mind(an):
    P=[]
    for y in range(6):
        for k in (0,1):
            for z in an[y][k]:
                w=np.array((1,0) if z is None else (z,1),complex); P.append(w/np.linalg.norm(w))
    P=np.array(P); d=np.abs(P[:,None,0]*P[None,:,1]-P[:,None,1]*P[None,:,0])+9*np.eye(len(P)); return d.min()
c=collections.Counter()
for (fi,qi,M,om,j,h,ii,jj) in bir[:400]:
    an1=D['reps'][fi][2]; an2=D['all'][qi][2]
    O1,_=pts(an1); O2,_=pts(an2,np.linalg.inv(M))
    a=len(syms([O1,O1[ii]],O1))>0
    cl=min(mind(an1),mind(an2))<1e-2
    com=len(syms([O1,O2],O1))>0
    c[(j,'S1inv',a,'clustered',cl,'common sym',com)]+=1
for k in sorted(c,key=str): print(k,c[k])
