#!/bin/bash
# usage: rung2.sh id  ; stops after MAXF failing classes. env GRP JS TO MAXF
id=$1; d=/tmp/rg_$id; mkdir -p $d; rm -f $d/*.err
python3 -c "
import sys,os; sys.argv=['x','group','$id']
exec(open('mkgrp2.py').read().replace(\"fn=f'/tmp/c_{name}_\",\"fn=f'$d/c_{name}_\"))
" > $d/files.txt 2>$d/mk.err
nb=0; ok=0
for f in $(cat $d/files.txt); do
  if [ $nb -ge ${MAXF:-3} ]; then rm -f $f; continue; fi
  python3 export.py $f ${f%.pkl}.txt >/dev/null || { echo "EXPORTFAIL $f"; nb=$((nb+1)); continue; }
  r=$(timeout ${TO:-300} /home/user/s44/cprove/prove ${f%.pkl}.txt 1 2>${f%.pkl}.err | tail -1)
  [ -z "$r" ] && r="timeout"
  case "$r" in *"bad 0"*) ok=$((ok+1)); rm -f ${f%.pkl}.err ;; *) nb=$((nb+1)); [ "$r" = timeout ] && mv ${f%.pkl}.err ${f%.pkl}.tmo;; esac
  rm -f $f ${f%.pkl}.txt
done
echo "group $id ok $ok bad $nb"
