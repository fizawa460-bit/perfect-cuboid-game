#!/bin/bash
# rerun corrected (F) checker on Lemma-N survivors, main-main deg zeta>=2, r=2,3,4
cd /tmp/wwx/fork3_recheck
for r in 2 3 4; do
 for row in row34 row6 row5; do
  if [ $r = 4 ]; then base=survive; else base=survive_out; fi
  if [ $row = row34 ]; then pk=${base}_row34_$r; else pk=${base}_row6_$r; fi
  if [ $row = row5 ]; then scr=filled2x_5.py; else scr=filled2x.py; fi
  for OUTv in 0 1; do for RH in 0 1; do for SB in 0 1; do
   tag=${row}_r${r}_O${OUTv}_R${RH}_S${SB}
   env HFIX=1 RR=$r $( [ $OUTv = 1 ] && echo OUT=1 ) $( [ $RH = 1 ] && echo RHOLE=1 ) $( [ $SB = 1 ] && echo SBOUND=1 ) python3 -I $scr $pk $row 2 > logs/$tag.txt
  done; done; done
  # baseline: original rule (no HFIX, no OUT, no RHOLE, no SBOUND)
  env RR=$r python3 -I $scr $pk $row 2 > logs/${row}_r${r}_base.txt
 done
done
echo DONE
