# Final rows: tight.py switches + G (closed-form kappa_T, rho_f from exactk.py).  Usage: python3 final.py
import sys
sys.path.insert(0, '.')
import shells as S, exactk as X, tight as Tt
def run(G):
    if G:
        S.kappaT = X.kappaT; S.rho_f = X.rho_f; S.checkT = X.checkT
    out = []
    for lab, cst, tc, wa, wn, c2 in Tt.ROWS:
        kw_aud = dict(C=3, B=True, A=wa, E=max(.5, wa)); kw_new = dict(C=3, B=True, A=wn, E=max(.5, wa))
        b1 = Tt.bound(cst, tc, **kw_aud); b2 = Tt.bound(cst + c2, tc, **kw_new)
        b0 = Tt.bound(cst, tc, C=3) if G else None
        out.append((lab, b0, b1, b2))
        print("G=%s %-18s %s aud(A,E audited) %.2f (T*=%.1f) | +cone loss 2: %.2f (T*=%.1f)" % (
            G, lab, ("only C3: %.2f |" % b0[0]) if b0 else "", b1[0], b1[1], b2[0], b2[1]), flush=True)
    return out
if __name__ == '__main__':
    run(len(sys.argv) > 1 and sys.argv[1] == 'G')
