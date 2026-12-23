#!/bin/bash
# resumable: runs every instance in $1 not yet listed in $2, 3 at a time
dir=$1; res=$2; touch $res
ls $dir/*.pkl | while read f; do b=$(basename $f .pkl); grep -q "^$b " $res || echo $f; done | \
  xargs -P ${P:-3} -I{} bash -c 'TO=${TO:-3600} /home/user/s44/c2B/runB.sh {} >> '"$res"
