#!/bin/bash
# 1 つの素数 ell で: 連立方程式を作る → msolve → 消去多項式 → 因数分解
# 使い方: bash run_one.sh P K1 K2 K3 K4 ELL   例: bash run_one.sh 11 1 1 4 4 13
set -e
P=$1; K="$2 $3 $4 $5"; L=$6; T=$(echo $K | tr -d ' ')
python3 make_system.py --p $P --type $(echo $K | tr " " ",") --ell $L > sys_p${P}_${T}_l${L}.ms
/usr/bin/time -v msolve -P 1 -t ${THREADS:-8} -f sys_p${P}_${T}_l${L}.ms -o out_p${P}_${T}_l${L}.txt 2> time_p${P}_${T}_l${L}.log
python3 parse_msolve.py out_p${P}_${T}_l${L}.txt --vars sys_p${P}_${T}_l${L}.ms --json elim_p${P}_${T}_l${L}.json
python3 factor_degrees.py elim_p${P}_${T}_l${L}.json --save-factors degs_p${P}_${T}_l${L}.json
