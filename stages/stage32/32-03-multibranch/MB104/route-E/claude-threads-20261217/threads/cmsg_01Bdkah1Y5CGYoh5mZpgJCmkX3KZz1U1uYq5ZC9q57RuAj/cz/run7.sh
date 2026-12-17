p=7; m=3
for k1 in 0 1 2 3; do for km in 0 1 2 3; do for ki in 0 1 2 3; do
 kmi=$((2*m-k1-km-ki)); if [ $kmi -ge 0 ] && [ $kmi -le $m ]; then
  echo "== label $k1 $km $ki $kmi"; timeout 300 python3 cz.py $p $m $kmi $k1 $ki $m $km | grep -v "^ cyc"
 fi; done; done; done
