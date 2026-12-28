# along diagonals: running sums R_ab (structures with an a-b edge) and R_no (without); ratio of (-R_no) to R_ab
import subprocess,sys
EV,NX,SK,SM=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); cs=[tuple(map(int,x.split(','))) for x in sys.argv[5:]]
L=[l.split() for l in open(SK)]; hasab=[('ab' in l[1:]) for l in L]
pts=[]; lines=[]
for c in cs:
    for d in range(-SM,SM+1,2):
        s0,t0=max(d,0),max(-d,0); Ln=[]; j=0
        while s0+2*j<=SM and t0+2*j<=SM: Ln.append((s0+2*j,t0+2*j)+c); j+=1
        lines.append(Ln); pts+=Ln
out=subprocess.run(['./fevng',EV,NX],input='\n'.join(' '.join(map(str,p)) for p in pts),capture_output=True,text=True).stdout.strip().split('\n')
ab={}; no={}
for p,l in zip(pts,out):
    a=n=0
    for x in l.split('|')[1].split():
        g,v=map(int,x.split(':'))
        if hasab[g]: a+=v
        else: n+=v
    ab[p]=a; no[p]=n
worst=(0,None); nominneg=0; abneg=0
for Ln in lines:
    ra=rn=0
    for p in Ln:
        ra+=ab[p]; rn+=no[p]
        if ab[p]<0: abneg+=1
        if rn<0:
            nominneg+=1
            r=-rn/ra if ra>0 else float('inf')
            if r>worst[0]: worst=(r,p)
print(SK.split('/')[-1],'c',cs,'points',len(pts),'Δ_ab<0 points',abneg,'running sums with R_no<0',nominneg,'max (-R_no)/R_ab',worst)
