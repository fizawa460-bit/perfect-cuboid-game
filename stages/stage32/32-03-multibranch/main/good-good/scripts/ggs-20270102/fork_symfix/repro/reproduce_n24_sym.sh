#!/bin/bash
# From-scratch reproduction of the two n=24 tuples that have survivors in N(V4)\V4 ([0,2,2,2,2,2] and
# [1,1,2,2,2,2]): exact class counts -> monodromy search -> certification/completeness/representatives ->
# gap enumeration -> exactness of the N(V4) survivors with the two audit checks (symfix.py).
# Uses only scripts in the repo folder good-good/scripts/ggs-20270102/ (fork_gap624, fork_gap624b, fork_gap624c,
# fork_symfix).  The scripts contain the absolute path /tmp/gg2 of the original run; they are copied to WORKDIR
# and that path is rewritten to WORKDIR (the repo itself is not modified).
# usage: bash reproduce_n24_sym.sh [WORKDIR]      (run from anywhere; ~35-40 min, one process, < 1.5 GB)
# The monodromy search is randomised: the covers come out in a different order than in the original run, so
# survivor indices differ; what must reproduce is: distinct = classes, ALL OK, and symfix ALL OK.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); S=$(cd "$HERE/../.." && pwd)      # .../scripts/ggs-20270102
W=${1:-$(mktemp -d)}; mkdir -p "$W"; W=$(cd "$W" && pwd)
for d in fork_gap624 fork_gap624b fork_gap624c fork_symfix; do rm -rf "$W/$d"; cp -r "$S/$d" "$W/$d"; done
grep -rl --include='*.py' --include='*.sh' --include='*.c' '/tmp/gg2' "$W" | xargs sed -i "s#/tmp/gg2#$W#g"
mkdir -p "$W/fork_gap624c_data"; cd "$W/fork_gap624"
echo "[1/5] exact class counts (hurcls6.py 6)  $(date +%T)"
python3 hurcls6.py 6 | tail -n 2
# cert.py (whose first half certx.py/certall2.py execute) loads these two files at import time but only uses them in
# its own main loop, which is not run here; they are stubs on purpose.  Completeness uses the class count that
# mono3.py takes from hurcls_js6.pkl (computed above).
python3 - <<'PY'
import pickle; pickle.dump({'covers':{},'repidx':{}},open('covers6.pkl','wb')); pickle.dump({6:{}},open('hurcls.pkl','wb'))
PY
cd "$W/fork_gap624c"; DD="$W/fork_gap624c_data"
gcc -O2 -o "$DD/gapx" gapx.c -lm
for T in 0,2,2,2,2,2 1,1,2,2,2,2; do
  TAG=$(echo $T | tr -d ,)
  # KNOWN LIMITATION (tested 2027-01-02): mono3.py stops as soon as its numerical dedupe counts >= the class count.
  # In a fresh run in the test environment it stopped at 602 candidates = 584 rigorously distinct of 588 for
  # [0,2,2,2,2,2] (undetected numerical duplicates), so certall2 says NOT ALL OK and this script stops there.
  # Restarting from the 584 via mono3's INIT argument did not help (its stabiliser closure again adds undetected
  # duplicates).  The original run's time limits were not recorded.  The completeness check is what matters:
  # nothing is accepted unless certall2 proves distinct == classes.  For a rerun that does not depend on the
  # randomised search use reproduce_sym_from_bundle.sh --gapx (bit-identical gap inputs).
  echo "[2/5] monodromy $T  $(date +%T)"
  python3 -u mono3.py $T 2400 $DD/mono3_$TAG.pkl 300 2>&1 | grep -E "RESULT|no growth" || true
  echo "[3/5] certification $T  $(date +%T)"
  python3 -u certall2.py $DD/mono3_$TAG.pkl t$TAG 2>&1 | grep -E "TUPLE|^ALL OK|NOT ALL OK|FAIL|AMBIG" || true
  grep -qx "ALL OK" certall2_t$TAG.log || { echo "certification not ALL OK for $T (see KNOWN LIMITATION)"; exit 1; }
  echo "[4/5] gap enumeration $T  $(date +%T)"
  (cd $DD && ./gapx 6 1 simple6_t$TAG.bin surv6_t$TAG.txt | tail -n 1)
  echo "[5/5] N(V4) survivors $T  $(date +%T)"
  (cd "$W/fork_symfix" && python3 -I symfix.py "cert:$DD/cert_t$TAG.pkl:$DD/surv6_t$TAG.txt" "$W/result_scratch_t$TAG.json" | tail -n 1)
done
python3 -I - "$W" <<'PY'
import json, glob, sys
ok=True
for f in sorted(glob.glob(sys.argv[1]+'/result_scratch_*.json')):
    r=json.load(open(f)); s=r['stats']
    good=r['check1a_exact_nu'] and not r['bad'] and s['legnu_ok']==s['legnu'] and s['ident_ok']==s['covers'] and s['ident_rev_ok']==s['covers'] and s['sig_not_rot']==0
    ok&=good; print(f,'OK' if good else 'FAIL',s)
print('ALL OK' if ok else 'NOT ALL OK')
PY
