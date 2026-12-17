import sys
sys.path.insert(0,'/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk2MthacCXKy1EtabLLU2Qv8/s43')
from symcount import csize,typ,ttyp
from math import factorial as f
from fractions import Fraction as Fr
def main_adj(p,a,r):
    m=(p-1)//2;o=typ(p,m)
    return Fr(2*csize(p,o)**3*csize(p,typ(p,r))*csize(p,typ(p,a)),f(p)**2)
def main_alt(p,a,r):
    m=(p-1)//2;e,od=(a,r) if a%2==0 else (r,a)
    return Fr(2*csize(p,typ(p,m))*csize(p,typ(p,od))*csize(p,ttyp(p,e))**2,f(p)**2)
if __name__=='__main__':
    data={}
    for fn in sys.argv[1:]:
        for l in open(fn):
            t=l.split()
            if t[3] in('salt','sadj'): data.setdefault((int(t[0]),int(t[1]),int(t[2])),{})[t[3]]=int(t[4])
            elif len(t)==5: data.setdefault((int(t[0]),int(t[1]),int(t[2])),{}).update(sadj=int(t[3]),salt=int(t[4]))
    for (p,a,r),v in sorted(data.items()):
        if len(v)<2: continue
        MA=main_adj(p,a,r);ML=main_alt(p,a,r)
        print(p,a,r,'adj/main %.4f'%(v['sadj']/MA),'alt/main %.4f'%(v['salt']/ML),'ratio %.4f'%(v['sadj']/v['salt']),'mainratio %.4f'%(MA/ML))
