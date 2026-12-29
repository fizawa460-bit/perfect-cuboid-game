#!/bin/bash
# usage: bash run_legs.sh n  -> lineA/logs/legs_n.log, lineA/logs/prim_n_<type>.txt  (uses ../gg1-check/legs.c)
n=$1; D=$(cd "$(dirname "$0")" && pwd); mkdir -p $D/logs /tmp/gg1
[ -x /tmp/gg1/legs ] || gcc -O2 -o /tmp/gg1/legs $D/../gg1-check/legs.c
python3 -c "
import itertools
n=$n
for k in itertools.combinations_with_replacement(range(n//2+1),6):
    if sum(k)==2*n-2: print(' '.join(map(str,k)))
" | xargs -P 4 -L 1 bash -c 't=$(echo "$@"|tr -d " "); /tmp/gg1/legs '$n' "$@" > '$D'/logs/prim_'$n'_$t.txt 2>'$D'/logs/sum_'$n'_$t.txt' _
cat $D/logs/sum_${n}_*.txt > $D/logs/legs_$n.log; rm $D/logs/sum_${n}_*.txt
find $D/logs -name "prim_${n}_*.txt" -size 0 -delete
