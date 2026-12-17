#!/bin/bash
cd /home/user/audit/sneg
cat jobs.txt | xargs -P 4 -L 1 bash -c 'r=$(./hk2 $1 $2 ${@:3}); echo "$0 $1 $r" >> res.txt'
