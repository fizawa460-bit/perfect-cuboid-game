#!/bin/sh
# worker w of 4: shards s with s%4==w; skip finished
w=$1
s=$w
while [ $s -lt 289 ]; do
  if ! grep -q tested sh/$s.done 2>/dev/null; then
    ./pf4 13 17 4 $s $((s+1)) > sh/$s.tmp 2> sh/$s.err && cat sh/$s.err sh/$s.tmp > sh/$s.done
  fi
  s=$((s+4))
done
