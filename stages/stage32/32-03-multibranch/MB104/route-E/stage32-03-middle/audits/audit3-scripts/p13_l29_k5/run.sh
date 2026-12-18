#!/bin/sh
# resumable: p=13, l=29, k=5 split into 400 chunks; each finished chunk is saved as c_<s>.txt
# rerun this script to continue; missing chunks are recomputed. Needs: gcc -O2 -o ol ../ol.c
D=/mnt/project-files/audit3-scripts/p13_l29_k5
OL=${OL:-/home/user/aud3/ol_run}
seq 0 399 | xargs -P4 -I{} sh -c "[ -f $D/c_{}.txt ] || { $OL 13 29 odd 5 {} 400 > $D/tmp_{}.txt && mv $D/tmp_{}.txt $D/c_{}.txt; }"
