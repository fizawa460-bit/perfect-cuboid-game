# 重複を除いた既知の脚を mono6.py の「種」（分解可能リストの形）にする
import pickle, sys, numpy as np
S='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/covers10/'
allseeds=[]
for s in sys.argv[1:]:
    d=pickle.load(open(S+f'c6_{s}.pkl','rb')); R=pickle.load(open(f'/tmp/g2/fp/{s}.pkl','rb'))
    reps=[]; keep=[]
    for r in R:
        if r[2] is None: continue
        v=np.concatenate([r[2],r[3]])
        if not any(np.all(np.abs(v-u)<=1e-6*(1+np.abs(u))) for u in reps): reps.append(v); keep.append(r[1])
    prof=d['prof']
    for ci in keep:
        x,an,au=d['covers'][ci]
        c=[z for y in range(6) for z in an[y][1]]
        allseeds.append((None,prof,np.array(x),np.array(c,complex)))
    print(s,len(keep))
pickle.dump(allseeds,open('/tmp/g2/seeds10.pkl','wb'))
