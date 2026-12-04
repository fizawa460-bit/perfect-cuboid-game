"""E35 R09: r09_jvalues.py restricted to a list of cover indices (for the big class). usage: python3 -I r09_jsub.py all_n.pkl DPS out.pkl idx..."""
import sys
a = sys.argv; idxs = [int(x) for x in a[4:]]; out = a[3]
sys.argv = [a[0], a[1], a[2], '0', '1', out]
src = open(__file__.replace('r09_jsub.py', 'r09_jvalues.py')).read().replace("for ix in range(s, len(D['all']), S):", "for ix in IDXS:").replace("__file__.replace('r09_jvalues.py', 's3_fielddeg.py')", repr(__file__.replace('r09_jsub.py', 's3_fielddeg.py')))
IDXS = idxs; exec(src)
