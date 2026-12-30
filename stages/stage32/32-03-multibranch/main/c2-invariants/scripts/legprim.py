# 1本の脚のモノドロミー群（S_n の中、g_j で生成）が原始的か（= 脚が分解しないか）
import sys, random
import os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from mono import primitive
src=open(os.path.join(HERE,'twist.py')).read()
src=src.replace("    seedt=canon(tuple(gs+[ginf]))\n","    return gs+[ginf]\n",1)
ns={}; exec(compile(src,'tw','exec'),ns)
n=int(sys.argv[1])
for spec in sys.argv[2:]:
    t=tuple(int(c) for c in spec)
    res=set()
    for seed in range(1,40):
        gs=ns['run'](n,t,seed=seed)
        if gs: res.add(primitive(n,[list(g) for g in gs]))
    print(n,spec,'leg primitive values seen:',res)
