import pickle,os,itertools,csv
D='/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/fill10/'
def jl(a,b,c,d):
    lam=((c-a)*(d-b))/((c-b)*(d-a)); t=lam*lam-lam+1; return 256*t**3/(lam*lam*(lam-1)**2)
def L0(d):
    if 'odd' in d: return [complex(float(a),float(b)) for y in (2,3,4,5) for a,b in d['odd'][y][0]]
    return [z for y in (2,3,4,5) for z in d['an'][y][0]]
recs=set(r['record'] for r in csv.DictReader(open('judge.csv')))
fs=sorted(x for x in os.listdir(D) if x.startswith(('q_','new_')))
sig={}
for f in fs:
    d=pickle.load(open(D+f,'rb'))
    try: L=L0(d)
    except Exception: continue
    if len(L)!=6: continue
    js=sorted((jl(*q) for q in itertools.combinations(L,4)),key=abs)[:8]
    sig[f]=(d['prof'],js)
def match(A,B):
    # multiset equality of complex j's (greedy)
    B=list(B); worst=0
    for a in A:
        k=min(range(len(B)),key=lambda k:abs(B[k]-a)); worst=max(worst,abs(B[k]-a)/abs(a)); B.pop(k)
    return worst
same=[];conj=[]
keys=list(sig)
for i in range(len(keys)):
    for j in range(i+1,len(keys)):
        a,b=keys[i],keys[j]
        if sig[a][0]!=sig[b][0]: continue
        if match(sig[a][1],sig[b][1])<1e-7: same.append((a,b))
        elif match(sig[a][1],[z.conjugate() for z in sig[b][1]])<1e-7: conj.append((a,b))
print('records',len(sig),'same-leg pairs',len(same),'conjugate pairs',len(conj))
sc=[(a,b) for a,b in same if a in recs and b in recs]
print('same-leg pairs BOTH in CSV:',sc)
# distinct legs among CSV q_/new_ records
import json
R={json.loads(l)['f']:json.loads(l) for l in open('all.jsonl') if l.strip()}
def bd(r): return 20*max(r['newton_last'],1e-32)/r['eps_L0']
for f in ['q_c6_015444_0024.pkl','q_c6_015444_0017.pkl','q_c6_015444_0016.pkl','q_c6_015444_0117.pkl','q_c6_015444_0026.pkl','q_c6_015444_0020.pkl','q_c6_015444_0018.pkl']:
    ps=[(b if a==f else a,'same') for a,b in same if f in (a,b)]+[(b if a==f else a,'conj') for a,b in conj if f in (a,b)]
    print(f,'partners:',[(p,k,'cert' if R[p]['score_q1000']>10*bd(R[p]) else 'UNC','eps %.1e'%R[p]['eps_L0']) for p,k in ps])
