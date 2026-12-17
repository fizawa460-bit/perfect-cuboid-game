import sys,subprocess
P=2305843009213693951
def S(n,core,withc):
    out=subprocess.run(['./fast',str(P),str(n),core,str(withc)],capture_output=True,text=True).stdout.split()
    return int(out[0])
inv4=pow(4,P-2,P)
N=int(sys.argv[1])
u={b:S(b,'-',0) for b in range(0,N+1,4)}
V={n:S(n,'1',0) for n in range(1,N+1,4)}
FA={};FB={}
def sm(x): x%=P; return x-P if x>P//2 else x
def chi(n): return 0 if n%2==0 else (1 if n%4==1 else -1)
def s(d): return sum(chi(d//e)*e*e for e in range(1,d+1) if d%e==0)
for a in range(2,N+1,4):
    HB=(S(a,'2',1)+S(a,'11',1))*inv4
    FB[a]=(HB-sum(FB[a-b]*u[b] for b in range(4,a,4) if a-b in FB))%P
    d=a+1
    if d>N: break
    HA=(S(d,'3',1)+S(d,'111',1))*inv4
    FA[d]=(HA-sum(FA[d-b]*u[b] for b in range(4,d,4) if d-b in FA)-sum(FB[x]*V[d-x] for x in FB if d-x in V))%P
    print(d,"alt",sm(FA[d]),"d*s/6",d*s(d)//6,"FB(%d)*2"%a,sm(2*FB[a]),flush=True)
