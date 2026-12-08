import clusters2 as C, pickle
P=C.P
P('[x,t,y,th]')
def mk(Wexpr,m):
    W=P(Wexpr); co=[str(P.polcoef(W,e,'t')) for e in range(int(P.poldegree(W,'t'))+1)]
    pickle.dump(dict(W=co,m=m,degW=len(co)-1),open('/tmp/e46/C/_t.pkl','wb'))
    return C.analyze('/tmp/e46/C/_t.pkl',[3])
tests=[("t*(t-3^5)*(t-1)*(t-1-3^5)*(t-2)*(t-4)",'th-1','t=2'),
("t*(t-3^5)*(t-1)*(t-2)*(t-4)*(t-5)",'th-1','t=1'),
("(t^2-3^7)*(t-1)*(t-2)*(t-4)*(t-5)",'th-1','t=1 (twin in ramified ext)'),
("(t-th)*(t-th-3^4)*(t-1)*(t-2)*(t-4)*(t-5)",'th^2+1','t=1 (K_p deg2)'),
("(t-th)*(t-th-3^4)*(t-1)*(t-1-3^4*th)*(t-4)*(t-5)",'th^2+1','t=2'),
("(t^4-3)*(t-1)*(t-2)",'th-1','t=0 abel 2?'),
("(t^4-3^5)*(t-1)*(t-2)*(t-1-3^3)*(t-2-3^3)",'th-1','g=3: {4 roots} even cluster with odd children: t=1+2 twins=3'),
("(t-1)*(t-2)*(t-4)*(t-5)*(t-7)",'th-1','g=2 deg5 good: t=0'),
]
for w,m,exp in tests: print(exp,'->',mk(w,m))
