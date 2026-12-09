import pickle,cypari2
pari=cypari2.Pari(); pari.allocatemem(8*10**9); pari.set_real_precision(3000)
f=pari(open('poly7_112233_f28.gp').read().strip().rstrip(';'))
r=pickle.load(open('h7_112233_24000.pkl','rb'))
sel=[];vals=[]
for c,err in r:
    z=pari(c[1].replace('j','*I'))
    v=abs(pari.subst(f,'x',z)); d=sum(abs(f.polcoef(k))*abs(z)**k for k in range(29))
    if v< d*pari('1e-1000'):
        w0=pari(c[0].replace('j','*I'))
        if all(abs(w0-w)>pari('1e-100') for w in vals):
            vals.append(w0); sel.append((c,err))
print(len(sel), float(min(abs(a-b) for i,a in enumerate(vals) for b in vals[:i])))
pickle.dump(sel,open('h7_112233t_24000.pkl','wb'))
