#!/bin/bash
cd /tmp/gg2/fork_gap624b
for spec in "0,2,1,2,2,3 600" "0,2,1,3,2,2 600" "0,3,1,2,2,2 600" "1,1,1,2,2,3 900"; do
  set -- $spec; T=$1; TL=$2; TAG=$(echo $T | tr -d ,)
  echo "=== $T $(date +%T)"
  NOCERT=1 NSEED=12 timeout 400 python3 -u finder2.py 150 $T 11 seed_$TAG.pkl 2>&1 | grep -E "RESULT"
  timeout $((TL+300)) python3 -u mono.py $T $TL seed_$TAG.pkl mono_$TAG.pkl > mono_$TAG.log 2>&1; grep RESULT mono_$TAG.log
  timeout 1500 python3 -u certall.py mono_$TAG.pkl t$TAG 2>&1 | grep -E "TUPLE|ALL|FAIL|AMBIG"
  ./gapx 6 1 simple6_t$TAG.bin surv6_t$TAG.txt | tail -1
done
echo "=== end $(date +%T)"
