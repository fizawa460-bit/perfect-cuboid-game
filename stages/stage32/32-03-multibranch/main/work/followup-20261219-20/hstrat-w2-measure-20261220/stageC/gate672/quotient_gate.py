#!/usr/bin/env python3
import glob, re
NUM=re.compile(r'-?\d+(?:\.\d+)?(?: E-?\d+)?')
rows={}
for f in sorted(glob.glob('refined_cover_111333_*.txt')):
    for ln in open(f):
        t=[m.replace(' ','') for m in NUM.findall(ln)]
        rows[int(t[0])]=t[1:9]
assert len(rows)==672
pairs=[]
for ln in open('iota_pairs.txt'):
    a,b=ln.split(); pairs.append((int(a),int(b)))
assert len(pairs)==336
# s = a2 + a2'  (a2 is rows[][0],rows[][1])
vals=[]
for a,b in pairs:
    vals.append(f'(({rows[a][0]}+{rows[a][1]}*I)+({rows[b][0]}+{rows[b][1]}*I))')
gp=f"""allocatemem(4000000000);
default(realprecision,4500);
ss=[{','.join(vals)}];
print("n pairs ",#ss);
polys=vector(#ss,i,x-ss[i]);
while(#polys>1, np=vector(ceil(#polys/2)); for(i=1,#np, np[i]=if(2*i<=#polys,polys[2*i-1]*polys[2*i],polys[2*i-1])); polys=np; print("tree level, polys ",#polys));
P=polys[1];
print("degree ",poldegree(P));
coeffs=Vec(P);
\\\\ try denominator exponent scalings of layer S=(300,1300,900,1800)
for(scale_num=0,4,
  D=2^round(300*scale_num/4)*3^round(1300*scale_num/4)*5^round(900*scale_num/4)*7^round(1800*scale_num/4);
  worst=0; maxdig=0;
  for(i=1,#coeffs, c=coeffs[i]*D; cr=round(real(c)); ci=round(imag(c)); r=abs(c-(cr+ci*I)); if(r>worst,worst=r); d=max(#Str(abs(cr)),#Str(abs(ci))); if(d>maxdig,maxdig=d));
  print("scale ",scale_num,"/4 worst residual log10 ",log(worst)/log(10)," max digits ",maxdig);
);
write("quotient_a2sum_coeffs.gp", P);
print("written quotient_a2sum_coeffs.gp");
"""
open('quotient_a2sum.gp','w').write(gp)
print('gp written')
