import pickle,sys
from collections import Counter
f=sys.argv[1]
sh,ex=pickle.load(open(f+'.shapes.pkl','rb'))
n=Counter(); tot=Counter()
for k in sh:
    c=ex[k]
    if 'sh:Z:Z' not in k: continue
    S=c[4]
    dz=[x for x in S if x[1]=='Z/Z'][0][3]
    n[dz]+=1; tot[dz]+=sh[k]
print(f,dict(n),dict(tot))
