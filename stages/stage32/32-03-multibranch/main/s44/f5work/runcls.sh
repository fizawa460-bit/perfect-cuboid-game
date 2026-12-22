#!/bin/bash
# $1 list file "mode id"; verify all 32 parity classes
while read mode id; do
  tag=$([ $mode = group ] && echo g$id || echo h$id)
  python3 mkgrp2.py $mode $id > /dev/null 2>&1
  nb=0; ax=0; tot=0
  for f in /tmp/c_${tag}_*.pkl; do
    python3 export.py $f ${f%.pkl}.txt >/dev/null
    r=$(timeout 900 /home/user/s44/cprove/prove ${f%.pkl}.txt 1 2>/dev/null | tail -1)
    [ -z "$r" ] && r="timeout"
    case "$r" in *"bad 0"*) ;; *) nb=$((nb+1)); echo "  FAILCLASS $tag $(basename $f) $r";; esac
    a=$(echo $r | sed -n 's/.*axis2d \([0-9]*\).*/\1/p'); ax=$((ax+${a:-0})); tot=$((tot+1))
    rm -f $f ${f%.pkl}.txt
  done
  echo "$mode $id badclasses $nb axis2d $ax"
done < $1
