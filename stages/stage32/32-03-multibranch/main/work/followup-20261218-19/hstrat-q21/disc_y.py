import sympy as sp
s,y=sp.symbols('s y')
txt=open('/tmp/q21/elimu_r1_q_gb.txt').read()
body=txt.split('---\n',2)[-1].strip().strip('[]:').strip()
p=sp.Poly(sp.sympify(body.replace('^','**')),s)
f21=sp.Poly([f for f,e in sp.factor_list(p.as_expr())[1] if sp.Poly(f,s).degree()==21][0],s)
L=int(f21.nth(21)); c=3**18*5**2
# monic poly for y=c*r: coeff of y^k = a_k * c^(21-k)/L
coeffs={}
for k in range(22):
    val=sp.Rational(int(f21.nth(k))*c**(21-k),L)
    assert val.q==1, (k,val)
    coeffs[k]=int(val)
print('y poly monic integer, leading',coeffs[21])
expr=sum(coeffs[k]*y**k for k in range(22))
with open('/tmp/q21/q21_disc_y.gp','w') as f:
    f.write('fy='+str(expr).replace('**','^')+';\n')
    f.write('print("deg=",poldegree(fy));\n')
    f.write('d=poldisc(fy);\n')
    f.write('print("v5 disc y=",valuation(d,5));\n')
    f.write('print("v3 disc y=",valuation(d,3));\n')
    f.write('quit;\n')
# also save f21 and fy coefficients for record
with open('/tmp/q21/f21_coeffs.txt','w') as f:
    for k in range(22): f.write(f'{k} {int(f21.nth(k))}\n')
print('ok')
