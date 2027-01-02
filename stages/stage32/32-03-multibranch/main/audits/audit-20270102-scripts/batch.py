import pickle,os,sys,json,subprocess
from decimal import Decimal as Dm
src=open('polish.py').read()
exec(src.split("if __name__=='__main__':")[0]); exec(src.split("print(f,e if e else")[1].split('\n',1)[1])
from jtest import chain
from fractions import Fraction
def dist(x,qm):
    fr=Fraction(x).limit_denominator(qm); return abs(Dm(fr.numerator)/Dm(fr.denominator)-x)
fs=sys.argv[3].split(',') if len(sys.argv)>3 else sorted(x for x in os.listdir(D) if x.startswith(('q_','new_')))
part=int(sys.argv[1]); P=int(sys.argv[2])
for f in fs[part::P]:
    d=pickle.load(open(D+f,'rb'))
    if 'uq' not in d: d=dict(d); d['uq']=[(repr(float(z.real)),repr(float(z.imag))) for z in d['u']]
    rec={'f':f,'prof':d['prof']}
    try:
        r,e=polish(d)
    except Exception as ex:
        r,e=None,'exc '+str(ex)[:80]
    if e: rec['err']=e; print(json.dumps(rec),flush=True); continue
    L=[pt for y in (2,3,4,5) for pt in r['odd'][y][0]]
    if len(L)!=6 or any(r['odd'][y][1] for y in (2,3,4,5)): rec['err']='L0 %d'%len(L); print(json.dumps(rec),flush=True); continue
    # positional shift vs stored odd points (same chart)
    if 'odd' in d:
        old=[complex(float(a),float(b)) for y in (2,3,4,5) for a,b in d['odd'][y][0]]
        new=[complex(float(a),float(b)) for a,b in L]
        rec['pos_shift']=max(min(abs(o-x) for x in new) for o in old)
    import itertools
    Lc=[complex(float(a),float(b)) for a,b in L]; rec['eps_L0']=min(abs(x-y) for x,y in itertools.combinations(Lc,2))
    o=subprocess.run(['./per'],input=' '.join(a+' '+b for a,b in chain(L)),capture_output=True,text=True).stdout.split()
    co=[Dm(x) for x in o[1:9]]
    rec.update({'newton_last':r.get('newton_last'),'crit_err':r['err'],'u_shift':r['shift'],'det':float(o[0]),
        'isog_q1e6':all(dist(c,10**6)<Dm('1e-20')*(1+abs(c)) for c in co),
        'score_q1000':max(float(dist(c,1000)) for c in co),'score_q1e4':max(float(dist(c,10**4)) for c in co)})
    print(json.dumps(rec),flush=True)
