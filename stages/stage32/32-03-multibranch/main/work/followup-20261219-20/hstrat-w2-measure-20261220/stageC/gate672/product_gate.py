#!/usr/bin/env python3
"""Merge refined 672 legs, distinct check, generate gp product/recognition
for a1 and a2, Newton polygon at 7 for a1 polynomial."""
import glob, re
NUM=re.compile(r'-?\d+(?:\.\d+)?(?: E-?\d+)?')
def parse(ln):
    t=[m.replace(' ','') for m in NUM.findall(ln)]
    return int(t[0]), t[1:9], t[9] if len(t)>9 else None
rows={}
for f in sorted(glob.glob('refined_cover_111333_*.txt')):
    for ln in open(f):
        i,vals,res=parse(ln); rows[i]=(vals,res)
print('rows',len(rows))
assert len(rows)==672
res=[float(rows[i][1]) for i in range(672)]
print('residual log10 max',max(res),'min',min(res))
for name,idx in [('a2',0),('a1',2)]:
    thetas=[(rows[i][0][idx][:27],rows[i][0][idx+1][:27]) for i in range(672)]
    print(name,'distinct 25-digit trunc',len(set(thetas)))
def gp_product(coord_idx,outname,polyfile):
    vals=[]
    for i in range(672):
        r,im=rows[i][0][coord_idx],rows[i][0][coord_idx+1]
        vals.append(f'({r}+{im}*I)')
    gp=f"""allocatemem(4000000000);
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
worst=0; maxdig=0; Q=0;
for(i=1,#coeffs, c=coeffs[i]*S; cr=round(real(c)); ci=round(imag(c)); r=abs(c-(cr+ci*I)); if(r>worst,worst=r); d=max(#Str(abs(cr)),#Str(abs(ci))); if(d>maxdig,maxdig=d); Q=Q+(cr+ci*I)/S*x^(#coeffs-i));
print("worst rounding residual log10 ",log(worst)/log(10));
print("max digits ",maxdig);
write("{polyfile}", Q);
\\\\ Newton polygon at 7: points (k, v7(coeff of x^k)), v7 on Q(i) via norm/2
print("Newton points (k, v7):");
for(k=0,672, c=polcoeff(Q,k); v=if(c==0,9999,valuation(norm(c),7)/2); print(k," ",v));
print("written {polyfile}");
"""
    open(outname,'w').write(gp)
gp_product(2,'product_a1.gp','poly7_111333_a1_regen.gp')
gp_product(0,'product_a2.gp','poly7_111333_a2_regen.gp')
with open('refined_merged_672.txt','w') as fh:
    for i in range(672):
        fh.write(str(i)+' '+' '.join(rows[i][0])+' '+rows[i][1]+'\n')
print('gp written')
