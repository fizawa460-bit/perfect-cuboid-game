S=/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0
while ! grep -q P1BDONE /tmp/g3/p1.log; do sleep 30; done
cd /tmp/g3/w11
for p in 1,1,4,4,5,5 1,1,4,5,4,5 0,2,4,5,4,5 0,2,4,4,5,5; do t=$(echo $p|tr -d ,)
PAR=4 NOENDGAME=1 timeout 2400 python3 $S/degree9-20261121/mono_par.py 11 $p --rules $S/fastmono-20261119/aut_rules_7_222222.pkl --loops 0 --seedtries 3 --maxtime 2400 >> log_$t.txt 2>&1
echo "$p p1c $(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_$t.txt | tail -1)" >> p1.txt
done
echo P1CDONE >> /tmp/g3/p1.log
