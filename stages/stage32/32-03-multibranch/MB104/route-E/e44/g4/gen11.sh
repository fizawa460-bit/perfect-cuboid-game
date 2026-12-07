S=/home/user/perfect-cuboid-game/stages/stage32/32-03-multibranch/MB104/route-E/slack0
cd /tmp/g4/w11
for pass in 1; do
for p in 0,3,4,4,4,5 1,2,4,4,4,5; do t=$(echo $p|tr -d ,)
  grep -q "^$p full" p1.txt 2>/dev/null && continue; grep -q "^$p pass$pass " p1.txt 2>/dev/null && continue
  PAR=4 NOENDGAME=1 timeout 28800 python3 $S/degree9-20261121/mono_par.py 11 $p --rules $S/fastmono-20261119/aut_rules_7_222222.pkl --loops 0 --seedtries 40 --seed $((pass+1)) --maxtime 28500 >> log_$t.txt 2>&1
  L=$(grep -o 'covers [0-9]* weighted [0-9.]*/[0-9.]*' log_$t.txt | tail -1); echo "$p pass$pass $L $(date +%T)" >> p1.txt
  echo "$L" | awk '{split($4,a,"/"); if (a[1]>=a[2]) exit 0; else exit 1}' && echo "$p full" >> p1.txt
  mkdir -p /mnt/project-files/e44-g4/w11 && rm -f /mnt/project-files/e44-g4/w11/ckpt_dir_11_$t.pkl.part*; split -b 400M -d ckpt_dir_11_$t.pkl /mnt/project-files/e44-g4/w11/ckpt_dir_11_$t.pkl.part; md5sum ckpt_dir_11_$t.pkl > /mnt/project-files/e44-g4/w11/ckpt_dir_11_$t.md5; cp -f p1.txt /mnt/project-files/e44-g4/w11/
done; done
echo GEN11DONE >> p1.txt
