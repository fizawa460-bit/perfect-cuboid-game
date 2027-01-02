import csv
exec(open('dupall2.py').read().split("import json")[0].replace("print(","(lambda *a,**k:None)("))
R={r['leg'].split(':',1)[1]:r for r in csv.DictReader(open('cm.csv')) if r['leg'].startswith('new:')}
def fl(x): return float(x)
low=[k for k,r in R.items() if fl(r['nearest_allowed_CM_point_dist'])/(20e-13/fl(r['min_sep_L0']))<30]
for k in sorted(low):
    r=R[k]
    ps=[(b if a==k else a,'same') for a,b in same if k in (a,b)]+[(b if a==k else a,'conj') for a,b in conj if k in (a,b)]
    info=[(p,t,('dist %.2e sep %.1e'%(fl(R[p]['nearest_allowed_CM_point_dist']),fl(R[p]['min_sep_L0']))) if p in R else 'not in table') for p,t in ps]
    print(k,'dist %.2e sep %.1e'%(fl(r['nearest_allowed_CM_point_dist']),fl(r['min_sep_L0'])),info)
print('---- conjugate-pair consistency of reduced tau'' in #2005 table ----')
def red(t):
    for _ in range(500):
        t=complex(t.real-round(t.real),t.imag)
        if abs(t)<1-1e-15: t=-1/t
        else: break
    return t
def jt(t):
    import cmath
    t=red(t); q=cmath.exp(2j*cmath.pi*t)
    s3=lambda n: sum(d**3 for d in range(1,n+1) if n%d==0); s5=lambda n: sum(d**5 for d in range(1,n+1) if n%d==0)
    E4=1+240*sum(s3(n)*q**n for n in range(1,40)); E6=1-504*sum(s5(n)*q**n for n in range(1,40))
    return 1728*E4**3/(E4**3-E6**2)
worst=[];
for a,b in conj:
    if a in R and b in R:
        ta=complex(R[a]['tau_E2_reduced'].replace('i','j')); tb=complex(R[b]['tau_E2_reduced'].replace('i','j'))
        ja=jt(ta); jb=jt(tb)
        worst.append((abs(ja-jb.conjugate())/max(1,abs(ja)),a,b,float(R[a]['min_sep_L0']),float(R[b]['min_sep_L0'])))
worst.sort(reverse=True)
print('pairs',len(worst))
for w in worst[:6]: print('  rel |j(a)-conj j(b)| %.1e  %s %s seps %.1e %.1e'%w)
ill=[w for w in worst if min(w[3],w[4])<1e-8]
print('pairs with one side sep<1e-8:',len(ill),' worst rel diff among them %.1e'%max(w[0] for w in ill))
