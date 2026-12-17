#!/bin/bash
run(){ k1=$1; km=$2; ki=$3; kmi=$4; f=big/17t_$k1$km$ki$kmi; grep -q centralizer $f.txt 2>/dev/null && return; timeout 5400 ./czc 17 8 $kmi $k1 $ki 8 $km 5 120000000 > $f.txt 2> $f.err; }
export -f run
tail -n +2 trio17b.lst | xargs -P 1 -L 1 bash -c 'run $0 $1 $2 $3'
