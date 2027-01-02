#!/bin/bash
# Rerun the N(V4)-survivor exactness check (symfix.py, with the two audit checks) from the compact bundle, in a
# fresh directory.  With --gapx also rerun the gap enumeration itself for the two n=24 tuples from reps_*.json.gz
# (~3 + ~6 min) and compare its survivor list with the bundled one.
# usage: bash reproduce_sym_from_bundle.sh [--gapx] [WORKDIR]
set -e
HERE=$(cd "$(dirname "$0")" && pwd); SRC=$(cd "$HERE/.." && pwd)
GAPX=0; if [ "$1" = "--gapx" ]; then GAPX=1; shift; fi
W=${1:-$(mktemp -d)}; mkdir -p "$W"; cd "$W"
cp "$SRC"/symfix.py "$SRC"/symcore.py "$SRC"/disk.py "$SRC"/fx.py "$SRC"/exactgrp.py "$SRC"/gapx.c "$HERE"/*.json.gz .
echo "workdir $W"
python3 -I exactgrp.py
for b in bundle_*.json.gz; do
  python3 -I symfix.py "bundle:$b" "result_${b%.json.gz}.json" | tail -n 1
done
if [ $GAPX = 1 ]; then
  gcc -O2 -o gapx gapx.c -lm
  for T in t022222 t112222; do
    python3 -I - "$T" <<'PY'
import sys, json, gzip, hashlib, numpy as np
T=sys.argv[1]; R=json.load(gzip.open(f'reps_{T}.json.gz','rt'))
buf=b''.join(np.array([[c[0],c[1],r] for c,r,k in zip(rep['c'],rep['r'],rep['mult']) if k==1],float).tobytes() for rep in R['reps'])
open(f'simple6_{T}.bin','wb').write(buf)
h=hashlib.sha256(buf).hexdigest(); print(T,'rebuilt gap input sha256 matches original:',h==R['gap_input_sha256'])
assert h==R['gap_input_sha256']
PY
    ./gapx 6 1 simple6_$T.bin surv6_$T.txt | tail -n 1
    python3 -I - "$T" <<'PY'
import sys, json, gzip
T=sys.argv[1]; B=json.load(gzip.open(f'bundle_{T}.json.gz','rt'))
new=sorted(tuple(map(int,l.split()[1:6])) for l in open(f'surv6_{T}.txt') if l.startswith('L '))
old=sorted((int(k),)+tuple(t) for k,v in B['need'].items() for t in v)
print(T,'fresh gapx survivor legs identical to bundle:',new==old, len(new))
assert new==old
PY
    python3 -I symfix.py "json:reps_$T.json.gz:surv6_$T.txt" "result_fresh_$T.json" | tail -n 1
  done
fi
python3 -I - <<'PY'
import json, glob
ok=True
for f in sorted(glob.glob('result_*.json')):
    r=json.load(open(f)); s=r['stats']
    good=r['check1a_exact_nu'] and not r['bad'] and s['legnu_ok']==s['legnu'] and s['ident_ok']==s['covers'] and s['ident_rev_ok']==s['covers'] and s['sig_not_rot']==0
    ok&=good; print(f, 'OK' if good else 'FAIL', s)
print('ALL OK' if ok else 'NOT ALL OK')
PY
