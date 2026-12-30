import sys
from collections import Counter
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'twist.py')).read()
src=src.replace("    res={}\n","    return L,X,canon,word,gens\n    res={}\n",1)
ns={}; exec(compile(src,'tw','exec'),ns)
n=int(sys.argv[1]); t=tuple(int(c) for c in sys.argv[2])
L,X,canon,word,gens=ns['run'](n,t)
pairs=[(j,k) for j in range(6) for k in range(j+1,6)]
for (j,k),w in zip(pairs,gens):
    if t[j]==t[k] or t[j]==0 or t[k]==0: continue
    p=[X[canon(word(s,w))] for s in L]
    seen=set();cl=Counter()
    for i in range(len(p)):
        if i in seen: continue
        m=i;l=0
        while m not in seen: seen.add(m);m=p[m];l+=1
        cl[l]+=1
    print((j,k),(t[j],t[k]),sorted(cl.items()))
