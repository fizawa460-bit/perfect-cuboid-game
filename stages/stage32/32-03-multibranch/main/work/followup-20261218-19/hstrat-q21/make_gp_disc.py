import sympy as sp
s=sp.symbols('s')
txt=open('/tmp/q21/elimu_r1_q_gb.txt').read()
body=txt.split('---\n',2)[-1].strip().strip('[]:').strip()
p=sp.Poly(sp.sympify(body.replace('^','**')),s)
f21=[f for f,e in sp.factor_list(p.as_expr())[1] if sp.Poly(f,s).degree()==21][0]
expr=str(sp.expand(f21)).replace('**','^').replace('s','x')
with open('/tmp/q21/q21_disc.gp','w') as f:
    f.write('f21='+expr+';\n')
    f.write('print("deg=",poldegree(f21));\n')
    f.write('d=poldisc(f21);\n')
    f.write('print("disc digits=",#digits(abs(d)));\n')
    f.write('print("v5 disc=",valuation(d,5));\n')
    f.write('print("v3 disc=",valuation(d,3));\n')
    f.write('print("disc sign=",sign(d));\n')
    f.write('quit;\n')
print('ok')
