S=/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0
run1(){ w=$1; n=$2; p=$3; t=$(echo $p|tr -d ,); cd $w; SEEDARG=; [ -f seeds_${n}_$t.pkl ] && SEEDARG="--seedfile seeds_${n}_$t.pkl"
  grep -q "^$p final" done.txt 2>/dev/null && return
  PAR=4 NOENDGAME=1 timeout ${TMAX:-1500} python3 $S/degree9-20261121/mono_par.py $n $p --rules $S/fastmono-20261119/aut_rules_7_222222.pkl --loops 0 --seedtries 3 --maxtime ${TMAX:-1500} $SEEDARG >> log_$t.txt 2>&1
  echo "$p p1only $(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_$t.txt | tail -1)" >> p1.txt; }
for p in 0,2,3,4,4,5 0,2,3,4,5,4 0,2,3,5,3,5 0,2,3,5,4,4 0,2,4,4,4,4 1,1,3,3,5,5 1,1,3,4,4,5 1,1,3,5,3,5 1,1,3,5,4,4 1,1,4,4,4,4; do run1 /tmp/g3/w10 10 $p; done
for p in 0,2,4,4,5,5 0,2,4,5,4,5 1,1,4,4,5,5 1,1,4,5,4,5; do run1 /tmp/g3/w11 11 $p; done
echo ALLDONE >> /tmp/g3/p1.log
