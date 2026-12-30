import sys,os,pickle
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('L','3'); os.environ.setdefault('KMAX','3'); os.environ.setdefault('MAXT','16'); os.environ.setdefault('TR','6')
sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'triple.py')).read().split('for fn in sys.argv[1:]:')[0]
exec(src)
for fn in sys.argv[1:]:
    for name,tg,k,n,O,smin in pickle.load(open(fn,'rb')):
        if k not in ('complex','real-hyperbolic') or smin<1e-8: continue
        print(name,[round(t,4) for t in tg],k,search(O),flush=True)
