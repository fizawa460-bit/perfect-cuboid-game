#!/bin/bash
# label k1 km ki kmi -> types 6 kmi k1 ki 6 km
run(){ k1=$1; km=$2; ki=$3; kmi=$4; f=big/13t_$k1$km$ki$kmi; [ -s $f.txt ] && grep -q centralizer $f.txt && return; ./czc 13 6 $kmi $k1 $ki 6 $km 5 60000000 > $f.txt 2> $f.err; }
export -f run
for S in "0 1 5 6" "0 2 4 6" "0 3 4 5" "1 2 3 6" "1 2 4 5"; do set -- $S; a=$1;b=$2;c=$3;d=$4
 echo "$a $b $c $d"; echo "$a $c $b $d"; echo "$a $d $b $c"; done | xargs -P 3 -L 1 bash -c 'run $0 $1 $2 $3'
