# 背景の組みひも追跡の途中出力を指紋にかけ、fp/<形>.pkl に新しい脚だけ足す。使い方: python3 upd.py 015453
import pickle, numpy as np, sys, subprocess, shutil, os
G='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2'
s=sys.argv[1]
shutil.copy(f'{G}/run10t_{s}/c6_{s}.pkl', f'/tmp/g2/snap_{s}.pkl')
subprocess.run(['python3','/tmp/g2/fpx.py',f'/tmp/g2/snap_{s}.pkl',f'/tmp/g2/fp/new_{s}.pkl'],stdout=open(f'/tmp/g2/fp/new_{s}.log','w'),stderr=subprocess.STDOUT)
def key(r): return np.concatenate([r[2],r[3]])
old=pickle.load(open(f'/tmp/g2/fp/{s}.pkl','rb')); new=pickle.load(open(f'/tmp/g2/fp/new_{s}.pkl','rb'))
reps=[]
for r in old:
    if r[2] is None: continue
    v=key(r)
    if not any(np.all(np.abs(v-u)<=1e-6*(1+np.abs(u))) for u in reps): reps.append(v)
add=[]
for r in new:
    if r[2] is None: continue
    v=key(r)
    if not any(np.all(np.abs(v-u)<=1e-6*(1+np.abs(u))) for u in reps): reps.append(v); add.append(r)
for r in add: old.append(('run10t',)+tuple(r[1:]))
pickle.dump(old,open(f'/tmp/g2/fp/{s}.pkl','wb'))
iso=[r for r in add if r[4].get('comp_CM')]; bad=[r for r in add if not r[4]['ok']]
print(s,'distinct',len(reps),'added',len(add),'iso',len(iso),'notok',[(r[1],r[4].get('mind')) for r in bad])
