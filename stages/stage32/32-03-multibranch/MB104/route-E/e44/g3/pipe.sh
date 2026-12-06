# usage: pipe.sh tag nA nB jc0 "filesA" "filesB"
set -e; cd /tmp/g3m; T=$1; nA=$2; nB=$3; J=$4; FA="$5"; FB="$6"
python3 match3f.py $nA $nB $J f$T.pkl $FA -- $FB
python3 postf.py $nA $nB f$T.pkl $FA -- $FB | grep -v Warn | head -1
python3 refilt.py $nA $nB $J f${T}_nt.pkl $FA -- $FB | tail -1
python3 refine.py $nA $nB $J f${T}_nt_b.pkl $FA -- $FB 2>&1 | grep -v Warn | tail -3
python3 critres.py $nA $nB f${T}_nt_b_r.pkl $FA -- $FB 2>&1 | grep -v Warn | grep "crit residual >"
python3 -c "
import pickle; o=pickle.load(open('f${T}_nt_b_r_c.pkl','rb'))
c=sorted(set((x[3],x[4],x[5]) for x in o if x[1]>1e-2)); print('cand',len(c)); pickle.dump(c,open('cand$T.pkl','wb'))"
[ -s cand$T.pkl ] && python3 hp3.py $nA $nB $J cand$T.pkl $FA -- $FB 2>&1 | grep -v Warn | tail -2
echo PIPEDONE $T
