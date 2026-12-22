#!/usr/bin/env python3
"""Merge refined legs, build product polynomial gp script with recognition."""
import glob, re
NUM=re.compile(r'-?\d+(?:\.\d+)?(?: E-?\d+)?')
def parse(ln):
    t=[m.replace(' ','') for m in NUM.findall(ln)]
    return int(t[0]), t[1:9]

rows = {}
for f in sorted(glob.glob('refined_111333_*.txt')):
    if 'cover' in f:
        continue
    for ln in open(f):
        i, vals = parse(ln)
        rows[i] = vals
for f in sorted(glob.glob('refined_cover_111333_*.txt')):
    for ln in open(f):
        i, vals = parse(ln)
        rows[i] = vals
assert len(rows) == 672, len(rows)
# distinct theta at 25 digits
thetas = [(rows[i][2][:27], rows[i][3][:27]) for i in range(672)]
print('distinct theta (25-digit trunc):', len(set(thetas)))
vals = []
for i in range(672):
    a2r, a2i, a1r, a1i, a0r, a0i, b0r, b0i = rows[i]
    vals.append(f'({a1r}+{a1i}*I)')
gp = f"""allocatemem(4000000000);
default(realprecision,4500);
thetas=[{','.join(vals)}];
print("n thetas ",#thetas);
polys=vector(#thetas,i,x-thetas[i]);
while(#polys>1, np=vector(ceil(#polys/2)); for(i=1,#np, np[i]=if(2*i<=#polys,polys[2*i-1]*polys[2*i],polys[2*i-1])); polys=np; print("tree level, polys ",#polys));
P=polys[1];
print("degree ",poldegree(P));
S=2^300*3^1300*5^900*7^1800;
print("S digits ",#Str(S));
coeffs=Vec(P);
worst=0; maxdig=0;
Q=0;
for(i=1,#coeffs, c=coeffs[i]*S; cr=round(real(c)); ci=round(imag(c)); r=abs(c-(cr+ci*I)); if(r>worst,worst=r); d=max(#Str(abs(cr)),#Str(abs(ci))); if(d>maxdig,maxdig=d); Q=Q+(cr+ci*I)/S*x^(#coeffs-i));
print("worst rounding residual log10 ",log(worst)/log(10));
print("max digits ",maxdig);
write("poly7_111333_w2_regen.gp", Q);
print("written");
"""
open('product_111333.gp', 'w').write(gp)
# also save merged refined table
with open('refined_merged_111333.txt', 'w') as fh:
    for i in range(672):
        fh.write(str(i) + ' ' + ' '.join(rows[i]) + '\n')
print('gp written')
