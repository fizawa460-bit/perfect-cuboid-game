# usage: pipe_p.sh tag n jc0 files...   (self-match A == B, parallel)
set -e; cd /tmp/g4m; T=$1; n=$2; J=$3; shift 3; F="$*"
python3 match3p.py $n $J P${T}.pkl $F
python3 postf.py $n $n P${T}.pkl $F -- $F | grep -v Warn | head -1
mv P${T}_nt.pkl f${T}_nt_b.pkl
python3 refine.py $n $n $J f${T}_nt_b.pkl $F -- $F 2>&1 | grep -v Warn | tail -3
python3 critres.py $n $n f${T}_nt_b_r.pkl $F -- $F 2>&1 | grep -v Warn | grep "crit residual >"
python3 -c "
import pickle; o=pickle.load(open('f${T}_nt_b_r_c.pkl','rb'))
c=sorted(set((x[3],x[4],x[5]) for x in o if x[1]>1e-2)); print('cand',len(c)); pickle.dump(c,open('cand$T.pkl','wb'))"
[ -s cand$T.pkl ] && python3 hp3.py $n $n $J cand$T.pkl $F -- $F 2>&1 | grep -v Warn | tail -2
echo PIPEDONE $T
