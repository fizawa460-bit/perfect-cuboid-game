#!/bin/bash
# resumable 2D-part runner: each instance once; results in resN2.txt
cd /home/user/s44/c2N; touch resN2.txt
ls inst2/*.pkl | while read f; do b=$(basename $f .pkl); grep -q "^$b " resN2.txt || echo $f; done | \
  xargs -P ${P:-2} -I{} sh -c 'timeout ${TO:-20000} python3 run2d.py {} >> resN2.txt 2>> run2d.err || echo "$(basename {} .pkl) ERROR" >> resN2.txt'
