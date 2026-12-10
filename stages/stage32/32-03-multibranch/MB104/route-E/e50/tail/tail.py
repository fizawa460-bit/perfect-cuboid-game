import sys,subprocess,math
from collections import Counter
# count polynomial tail covers f=prod (x-a_j)^{e_j}, ramified only over 0 (type e) and totally at inf, char p
p=int(sys.argv[1]); e=[int(t) for t in sys.argv[2].split(',')]
c=len(e); assert sum(e)==p
v=[f"a{j}" for j in range(c)]
S="+".join(f"{e[j]}*"+"*".join([f"(x-{v[l]})" for l in range(c) if l!=j] or ["1"]) for j in range(c))
nondeg="*".join(f"({v[i]}-{v[j]})" for i in range(c) for j in range(i+1,c))
scr=f'''ring R=({p}),(x,{",".join(v)},z),dp; poly S={S}; matrix Cc=coeffs(S,x); ideal I;
int k; for(k=2;k<=nrows(Cc);k++){{ I=I+Cc[k,1]; }}
I=I+({v[0]})+({v[1]}-1)+(z*{nondeg}-1);
ring T=({p}),({",".join(v)},z),dp; ideal I=imap(R,I); I=std(I); print(dim(I)); print(vdim(I)); quit;'''
open('t.sing','w').write(scr)
out=subprocess.run(['Singular','-q','t.sing'],capture_output=True,text=True).stdout.split()
d,vd=int(out[0]),int(out[1]); sym=math.prod(math.factorial(n) for n in Counter(e).values())
print(p,e,"dim",d,"ordered",vd,"weighted tails",vd/sym)
