"""sensitivity table for sub-erosion.md: dirty-cluster term 2 pi N_L switched off (nl_mult ~ 0) -- NOT a claim."""
import sys; sys.path.insert(0, '/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmkR3tQm7QT9ji6Kt3dTR6MK4/erosion-scripts')
import er_chain as E
z = 1e-9
E.run("no dirty: rigorous cap lemma (0.327)", model='rig', nl_mult=z)
for cut in (5.5, 2 * E.l0, 7.0):
    E.run("no dirty: ANNULAR caps, cut=%.2f" % cut, model='ann', cut=cut, nl_mult=z)
for kap in (0.5, 0.5713, 0.6143, 0.8, 1.0):
    E.run("no dirty: tree caps kappa=%.4f, cut=2l0" % kap, model=('tree', kap), nl_mult=z)
E.run("no dirty: ANNULAR caps, cut=2l0, all rows", rows=E.ROWS, model='ann', nl_mult=z)
for m in (0.1, 0.3):
    E.run("dirty x%.1f: ANNULAR caps, cut=2l0" % m, model='ann', nl_mult=m)
