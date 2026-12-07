S=/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0
while ! grep -q ALLDONE /tmp/g3/p1.log; do sleep 30; done
cd /tmp/g3/w10
for sd in 2 3; do
PAR=4 NOENDGAME=1 timeout 1500 python3 $S/degree9-20261121/mono_par.py 10 0,2,3,5,4,4 --rules $S/fastmono-20261119/aut_rules_7_222222.pkl --loops 0 --seedtries 40 --seed $sd --maxtime 1500 >> log_023544.txt 2>&1
echo "0,2,3,5,4,4 p1b seed$sd $(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_023544.txt | tail -1)" >> p1.txt
grep -q 'weighted 4[0-9][0-9][0-9]' <(tail -1 p1.txt) && break
done
echo P1BDONE >> /tmp/g3/p1.log
