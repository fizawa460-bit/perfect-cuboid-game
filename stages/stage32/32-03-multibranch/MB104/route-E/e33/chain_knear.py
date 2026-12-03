"""E33 s.4: E19 s.22 chain with Theorem C' (a <= 11 + 49/6 M) replaced by the near-pair count of E31 Theorem K_near
(a <= 1 + h/2 + 3/2 M, h <= 2).  Conditional on Lemma N3 holding at the transport accuracy eps0 = 0.2 (Koebe step not written).
usage: python3 -I e33/chain_knear.py   (from route-E)"""
import runpy, io, contextlib, math, os
here = os.path.dirname(os.path.abspath(__file__))
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ns = runpy.run_path(os.path.join(here, '../e19/chain22.py'))
ch, lb, L10 = ns['ch'], ns['log_bound'], math.log(10)
for tc, name in ((49 / 6, "Theorem C' (E19 s.22, official)"), (1.5, 'K_near (this note)')):
    print('%-34s coefficient %.4f   log10 a_max = %.2f' % (name, tc, lb(ch, 4, thm_c=tc) / L10))
lnear = math.log(4) + ns['logNv'](ch['R0'])
print('floor from the defects alone with K_near: 1.5*%d*4 N_v(R0=%.3f) = 10^%.2f' % (ns['SEEDLESS'], ch['R0'], (math.log(1.5 * ns['SEEDLESS']) + lnear) / L10))
