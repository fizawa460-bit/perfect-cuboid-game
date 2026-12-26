#!/bin/bash
# one corner instance, integrality-fixed; subset first, full on failure
f=$1; b=${f%.pkl}; n=$(basename $b)
grep -q "^$n .*fail 0 left 0" resK2.txt && exit 0
if [ ! -f $b.nosub ]; then
  [ -f $b.keep2 ] || timeout 3000 python3 subsetK2.py $f 150 > $b.sub.log 2>&1
  if [ -f $b.keep2 ]; then
    r=$(timeout 30000 python3 run2dk2.py $f 2>>runK2.err)
    echo "$r" >> resK2.txt
    case "$r" in *"fail 0 left 0"*) exit 0;; esac
    case "$r" in *" left 0 "*) [ -f $b.fail2subset ] && python3 recheck.py $b.fail2subset 4 2>>runK2.err | grep -q "left after rounding 0" && { echo "$n fail 0 left 0 (after rounding recheck of: $r)" >> resK2.txt; exit 0; };; esac
    touch $b.nosub
  fi
fi
r=$(FULL=1 timeout 60000 python3 run2dk2.py $f 2>>runK2.err); [ -z "$r" ] && r="$n ERROR"; echo "$r full" >> resK2.txt
