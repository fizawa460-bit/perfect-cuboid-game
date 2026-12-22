import ast, pickle
from fractions import Fraction
s=open('/tmp/q28/sys_m1_q.out').read().strip().rstrip(':')
tree=ast.parse(s,mode='eval')
def conv(n):
    if isinstance(n,ast.Expression): return conv(n.body)
    if isinstance(n,ast.List): return [conv(e) for e in n.elts]
    if isinstance(n,ast.Constant): return n.value
    if isinstance(n,ast.UnaryOp) and isinstance(n.op,ast.USub): return -conv(n.operand)
    if isinstance(n,ast.BinOp) and isinstance(n.op,ast.Div): return Fraction(conv(n.left),conv(n.right))
    if isinstance(n,ast.BinOp) and isinstance(n.op,ast.BitXor): return conv(n.left)**conv(n.right)
    raise ValueError(ast.dump(n)[:200])
d=conv(tree)
par=d[1][5][1]
print('w deg',par[0][0],len(par[0][1]),'deriv deg',par[1][0],len(par[1][1]),'nvars entries',len(par[2]))
vars_=d[1][3]
for name,e in zip(vars_,par[2]):
    print(name,'num deg',e[0][0],'ncoeff',len(e[0][1]),'den',e[1])
pickle.dump(d,open('/tmp/q28/par.pkl','wb'))
# verify deriv coeffs
w=par[0][1]; dw=par[1][1]
print('deriv check',all(dw[i]==(i+1)*w[i+1] for i in range(56)))
print('w leading',w[-1],'w const digits',len(str(abs(w[0]))))
