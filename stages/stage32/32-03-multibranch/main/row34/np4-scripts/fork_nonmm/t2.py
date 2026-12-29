src=open('famlp.py').read(); exec(src[:src.index("if __name__=='__main__':\n    log")])
import sys
row=sys.argv[1]; f,H=(3,2) if row=='row34' else (2,0)
for Qs in ([(1,2,2),(1,2,2)],[(1,2,2),(2,2,2)]):
    for D in opts(Qs,4):
        b=build(dict(D),4,f,H,23)
        if b in (None,'inf'): continue
        V,rows=b
        st,lo,x=solve(len(V),rows,{V['p']:1},'min')
        if st=='infeasible': continue
        print(Qs,{k:D[k] for k in ('bB','gB','same')},D['Q'])
        # min J at Q's: minimize sum JQ to see how much needed
        jq={V[k]:1 for k in V if k.startswith('JQ')}
        st,val,x=solve(len(V),rows,jq,'min')
        inv={i:k for k,i in V.items()}
        print('  min sum JQ =',val, {inv[i]:str(x[i]) for i in range(len(x)) if x[i]!=0})
        st,val,x=solve(len(V),rows+[({V['p']:1},'==',101)],jq,'min')
        print('  p=101 min sum JQ =',val)
