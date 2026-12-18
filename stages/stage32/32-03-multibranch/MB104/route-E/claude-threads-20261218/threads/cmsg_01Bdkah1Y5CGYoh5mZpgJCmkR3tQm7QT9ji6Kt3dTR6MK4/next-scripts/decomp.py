from chain4 import *
def decomp(row, cf, T):
    cst, tc, wC, wE, rg = ROWS[row]
    ep = eps0(rg, row)
    r = c3.at(T, row, cf); info = r[1]; La, rf, s1, tau = info['La'], info['rf'], info['s1'], info['tau']
    u = dict((a, b) for a, b in STARTS)[s1]
    b1 = bandD(T - RC, T); b2 = bandD(T - 2.0, T); K = LF(T) + 8 * pi; LFv = LF(T)
    wf = max(0.5, wE); Nlow = nFH(T, cf.rN); fw = (1 - wf) * nv(0, ELL) + wf * nFH(T, cf.rfh); fwD = wf / a_s(cf.rfh) * b1
    al = 2 * pi - 2 * u; be = -u * (4 - Nlow); sC = La - 2.0
    dC = exp(-CDEC * (sC - s1)); Wt = 1.0 if tau == 0 else 0.9999 * W(tau); dy = exp(-CDEC * (rf - RC + tau - s1))
    CA = al * dC / E2; YA = 1.5 / pi * al * dy / Wt + (1 / Wt - 1) * CA
    parts = {'YB:K(1-dy)': 1.5/pi*K*(1-dy)/Wt, 'YB:b1': 1.5/pi*b1/Wt, 'YB:be*dy': 1.5/pi*be*dy/Wt,
             'CB(1+wC):K(1-dC)': (1+wC)*K*(1-dC)/E2, 'CB(1+wC):b2': (1+wC)*b2/E2, 'CB(1+wC):be*dC': (1+wC)*be*dC/E2,
             'fw': fw, '-fwD': -fwD, '(1/W-1)CB': (1/Wt-1)*(be*dC+K*(1-dC)+b2)/E2}
    B = sum(parts.values()); A = YA + (1 + wC) * CA
    print(row, 'T=%.4f La=%.4f rf=%.4f eps0=%.4f s1=%.3g tau=%.3f  a=%.4e  log=%.4f' % (T, La, rf, ep, s1, tau, r[0], math.log10(r[0])))
    print('  tcA=%.4f  YA share %.3f  (1+wC)CA share %.3f   dy=%.4e dC=%.4e Nlow=%.3f K=%.1f LF=%.1f e^T=%.1f' % (tc*A, YA/A, (1+wC)*CA/A, dy, dC, Nlow, K, LFv, exp(T)))
    for k, v in parts.items(): print('   %-18s %12.4e  share %.3f' % (k, v, v / B))
    print('   B=%.4e cst=%g, a=(cst+tcB)/(1-tcA)=%.4e' % (B, cst, (cst + tc * B) / (1 - tc * A)))
if __name__ == '__main__':
    decomp("C''", Cfg(**FINAL), 13.6579)
    decomp("K_near", Cfg(**FINAL), seedT() + 1e-12)
    print('seedT', seedT(), 'RC', RC, 'R1', R1, 'CDEC', CDEC, 'ELL', ELL, 'eps0 C', eps0(1.2, "C''"), 'eps0 Kn', eps0(1.02, 'K_near'))
    rg=1.2; print('eps0 parts', 2*asinh(sin(pi/3)*sinh(rg-RC)), asinh(sin(pi/8)*sinh(rg)), 2*(rg-HL))
