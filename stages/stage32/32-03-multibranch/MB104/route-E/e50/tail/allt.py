import subprocess,math,sys
from collections import Counter
def parts(n,m):
    if n==0: yield []; return
    for k in range(min(n,m),0,-1):
        for r in parts(n-k,k): yield [k]+r
p=int(sys.argv[1]); bad=0; tot=0
for P in parts(p,p-1):
    if len(P)<2: continue
    out=subprocess.run(['timeout','300','python3','tail.py',str(p),','.join(map(str,P))],capture_output=True,text=True).stdout.strip()
    if not out: print(P,'timeout'); continue
    w=float(out.split()[-1]); c=len(P); pred=math.factorial(c-2)/math.prod(math.factorial(n) for n in Counter(P).values())*1.0
    tau=(c-1)*w; f=math.factorial(c-1)/math.prod(math.factorial(n) for n in Counter(P).values())
    ok=abs(tau-f)<1e-9; tot+=1; bad+= (not ok)
    print(P,'tau',round(tau,4),'formula',f,'OK' if ok else 'MISMATCH',flush=True)
print('p',p,'checked',tot,'mismatch',bad)
