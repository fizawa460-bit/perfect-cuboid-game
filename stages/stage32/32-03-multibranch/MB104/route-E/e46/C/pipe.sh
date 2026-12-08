#!/bin/bash
# usage: pipe.sh n prof Ntr D
n=$1; prof=$2; N=$3; D=$4; tag=$(echo $prof|tr -d ,)
python3 solve.py $n $prof $N 2>/dev/null && python3 check.py sols_${n}_${tag}.pkl && python3 hp.py sols_${n}_${tag}.pkl 80 && python3 hp.py sols_${n}_${tag}_hp80.pkl 700 >/dev/null; mv sols_${n}_${tag}_hp80_hp700.pkl sols_${n}_${tag}_hp700.pkl
python3 wpoly.py sols_${n}_${tag}_hp700.pkl $D 0
