#!/bin/bash
set -u
mkdir -p /root/hstrat-methods
cp /mnt/c/Users/fizaw/m3_*.ms /root/hstrat-methods/
cd /root/hstrat-methods
for f in "$@"; do
  echo "=== $f ==="
  /usr/bin/time -f "elapsed %e s" timeout 120 msolve -f "$f" -o "$f.out" -e 5
  echo "exit $?"
  head -c 400 "$f.out" 2>/dev/null; echo
  cp "$f.out" /mnt/c/Users/fizaw/ 2>/dev/null
done
