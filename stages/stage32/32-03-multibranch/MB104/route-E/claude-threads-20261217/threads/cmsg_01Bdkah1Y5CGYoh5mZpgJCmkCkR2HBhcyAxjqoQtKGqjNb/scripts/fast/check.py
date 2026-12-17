import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import chi,parts
from fast import quot,dsign,chibig
def cyc(c):
    n4,n2,n1=c;return tuple([4]*n4+[2]*n2+[1]*n1)
bad=0
for n in (5,9,13):
    for lam in parts(n):
        core,(l0,l1)=quot(lam,2)
        for c in [((n-1)//4,0,1),(1,(n-5)//2,1),((n-5)//4,2,1),((n-1)//4-1,2,1),(0,(n-1)//2,1)]:
            if min(c)<0 or 4*c[0]+2*c[1]+c[2]!=n: continue
            want=chi(lam,cyc(c))
            got=chibig(l0,l1,dsign(lam,2),c) if len(core)==1 else 0
            if want!=got: bad+=1; print(n,lam,c,want,got) if bad<10 else None
print('bad',bad)
