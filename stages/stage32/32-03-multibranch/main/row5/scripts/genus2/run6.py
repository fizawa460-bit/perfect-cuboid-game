import numpy as np, sys, pickle, glob, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from periods import complement_test
R1, R2 = 0.3137 + 0.2718j, -0.5772 + 1.4142j
def mob(x): return 1 + 0j if x is None else (x - R1) / (x - R2)
PAIRS = [(0, 1), (2, 3), (4, 5)]
files = sorted(glob.glob(sys.argv[1]))
stat = collections.Counter(); hits = []
for f in files:
    d = pickle.load(open(f, 'rb')); n = d['n']; prof = d['prof']
    for pi, pr in enumerate(PAIRS):
        if prof[pr[0]] + prof[pr[1]] != 1: continue
        others = [y for y in range(6) if y not in pr]
        for ci, (x, an, au) in enumerate(d['covers']):
            dbl = an[pr[0]][1] + an[pr[1]][1]
            assert len(dbl) == 1
            import refine as RF
            crit = []; ysl = []
            for y in range(6):
                for c in an[y][1]: crit.append(c); ysl.append(y)
            try:
                a_, b_, cr_, rs_ = RF.refine(x, crit, ysl, n)
            except Exception as e:
                rs_ = 1.0
            if not (rs_ < 1e-16):
                print('REFINE-BAD', os.path.basename(f), ci, rs_, flush=True); stat['refine_bad'] += 1; continue
            def mobL(z): return complex((z - R1) / (z - R2))
            L0 = [mobL(RF.polish_root(a_, b_, y, z)) for y in others for z in an[y][0]]
            ydb = pr[0] if an[pr[0]][1] else pr[1]
            kd = [k for k in range(len(ysl)) if ysl[k] == ydb][0]
            dbl = [None]
            dd_val = mobL(cr_[kd])
            dd = dd_val
            W = np.array(L0)
            res = complement_test(W, dd, D=1, N=6000)
            if (not res['ok']) or (not res['om1_CM_Qi']):
                import periods as PP
                PP.TOLR = 1e-7
                res2 = complement_test(W, dd, D=1, N=6000); PP.TOLR = None
                print('LOOSE', os.path.basename(f), ci, res2, flush=True); res = res2
            key = (os.path.basename(f), pi)
            if not res['ok']: stat['fail'] += 1; print('FAIL', key, ci, res, flush=True); continue
            stat['done'] += 1
            if not res['om1_CM_Qi']: stat['om1_notCM?!'] += 1; print('OM1-NOT-CM', key, ci, res['tau1'], res['mind'], flush=True)
            if res['comp_CM']: stat['comp_CM'] += 1; hits.append((key, ci)); print('COMP-CM', key, ci, res, flush=True)
    print('file', os.path.basename(f), prof, dict(stat), flush=True)
print('TOTAL', dict(stat)); print('hits', hits)
