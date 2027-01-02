#!/bin/bash
# usage: run1.sh T TL SEEDT
cd /tmp/gg2/fork_gap624c; T=$1; TAG=$(echo $T | tr -d ,); DD=/tmp/gg2/fork_gap624c_data
echo "=== $T $(date +%T)"
python3 -u mono3.py $T $2 $DD/mono3_$TAG.pkl $3 2>&1 | grep -v Warn | grep -E "RESULT|no growth|seeds" 
python3 -u certall2.py $DD/mono3_$TAG.pkl t$TAG 2>&1 | grep -E "TUPLE|ALL|FAIL|AMBIG|distinct"
grep -q "^ALL OK" certall2_t$TAG.log && (cd $DD && ./gapx 6 1 simple6_t$TAG.bin surv6_t$TAG.txt | tail -1)
echo "=== end $(date +%T)"
