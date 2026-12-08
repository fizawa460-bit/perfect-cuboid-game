S=/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0
cd /tmp/g4/w10
while pgrep -f "mono_par.py 10 1,2,3,4,4,4" >/dev/null; do sleep 30; done
grep -q "^1,2,3,4,4,4 pass2" p1.txt || echo "1,2,3,4,4,4 pass2 $(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_123444.txt | tail -1) $(date +%T)" >> p1.txt
for p in 1,2,3,4,4,4 0,3,3,4,4,4 1,2,3,3,4,5 1,2,3,4,3,5 1,2,3,4,5,3 0,3,3,3,4,5 0,3,3,4,3,5 0,3,3,4,5,3; do t=$(echo $p|tr -d ,)
  grep -q "^$p p2 " p1.txt && continue
  PAR=4 HPENDGAME=1 timeout 7200 python3 $S/degree9-20261121/mono_par.py 10 $p --rules $S/fastmono-20261119/aut_rules_7_222222.pkl --loops 0 --seedtries 3 --maxtime 7000 >> log_$t.txt 2>&1
  echo "$p p2 $(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_$t.txt | tail -1) $(date +%T)" >> p1.txt
  cp -f ckpt_dir_10_$t.pkl /mnt/project-files/e44-g4/w10/ 2>/dev/null; cp -f p1.txt /mnt/project-files/e44-g4/w10/
done
echo GEN10P2DONE >> p1.txt
