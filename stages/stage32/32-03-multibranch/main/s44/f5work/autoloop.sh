#!/bin/bash
# auto cutting-plane loop. starts by waiting for current run (round R with groups_ratR.pkl, runR.txt)
R=$1; MAXR=${2:-12}
cd /home/user/s44/f4p
while [ $R -le $MAXR ]; do
  while pgrep -f "rung2.sh" >/dev/null; do sleep 30; done
  echo "=== round $R done $(date)" >> autoloop.log
  cat run$R.txt >> autoloop.log
  # passed groups -> FIX
  python3 - $R <<'PY'
import pickle,sys
R=sys.argv[1]
G,_=pickle.load(open(f'groups_rat{R}.pkl','rb')); cls=pickle.load(open('clusters.pkl','rb'))
FIX=pickle.load(open('/home/user/s44/fast/fix.pkl','rb'))
for l in open(f'run{R}.txt'):
    p=l.split()
    if len(p)>5 and p[0]=='group' and p[5]=='0':
        ci=int(p[1])-1000; mem=set(cls[ci]); FIX[ci]={h:v for h,v in G[int(p[1])].items() if h not in mem}
pickle.dump(FIX,open('/home/user/s44/fast/fix.pkl','wb'))
print('fixed',len(FIX))
PY
  NF=$(python3 -c "import pickle;print(len(pickle.load(open('/home/user/s44/fast/fix.pkl','rb'))))")
  echo "fixed $NF" >> autoloop.log
  if [ "$NF" -ge 36 ]; then echo "ALL GROUPS PASSED" >> autoloop.log; cp groups_rat$R.pkl groups_final.pkl; exit 0; fi
  ./cutround.sh $R >> autoloop.log 2>&1
  (cd /home/user/s44/fast && FIX=fix.pkl timeout 9000 python3 clp3.py 400 > clp3.log 2>&1)
  grep -E "infeasible|objective" /home/user/s44/fast/clp3.log >> autoloop.log
  if grep -q infeasible /home/user/s44/fast/clp3.log; then echo "LP INFEASIBLE" >> autoloop.log; exit 1; fi
  N=$((R+1))
  python3 mkgr4.py /home/user/s44/fast/clp3_sol.pkl /home/user/s44/fast/fix.pkl 1.03 groups_rat$N.pkl >> autoloop.log 2>&1 || exit 2
  python3 -c "
import pickle; F=pickle.load(open('/home/user/s44/fast/fix.pkl','rb'))
print('\n'.join(str(1000+c) for c in range(36) if c not in F))" > /tmp/todo$N
  rm -rf /tmp/rg_*
  GRP=groups_rat$N.pkl JS=40 TO=90 MAXF=1 sh -c "cat /tmp/todo$N | xargs -P4 -I{} ./rung2.sh {} > run$N.txt 2>&1"
  R=$N
done
