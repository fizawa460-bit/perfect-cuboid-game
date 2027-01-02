# After covers{m}.pkl: (1) extra Newton batches per tuple must find no new cover; (2) min separation of keys.
import sys,time; m=int(sys.argv[1]); NB=int(sys.argv[2])
sys.argv=['x',str(m),'1']
src=open('covers.py').read().split('out={}\nt0=time.time()')[0]
exec(src)
exec(open('covers.py').read().split('out={}\nt0=time.time()')[1].split('for k in sorted(reps')[0])
d=pickle.load(open(f'covers{m}.pkl','rb'))['covers']
for tt,lst in d.items():
    keys=[]
    for P,Q,_ in lst:
        r=analysePQ(P,Q,tt); keys.append(key_of(r[3],r[4]))
    keys=np.array(keys)
    sep=min((abs(keys[i]-keys[j])/(1+abs(keys[i])) for i in range(len(keys)) for j in range(i)),default=np.inf)
    br=[i for i in range(6) if ind[tt[i]]>0]
    norms=[setupAB(tt,A,B2) for A in br for B2 in br if A!=B2]
    new=0; conv=0
    for b in range(NB):
        A,Bb,M,Mi,rest=norms[b%len(norms)]
        for X in newton_batch(rest,2000):
            r=analyse(X,tt,A,Bb,M,Mi)
            if r is None: continue
            conv+=1
            kv=key_of(r[3],r[4])
            if np.min(np.abs(keys-kv)/(1+abs(kv)))>1e-6: new+=1
    print(tt,len(lst),'minsep %.2e'%sep,'extra valid sols',conv,'NEW',new,flush=True)
