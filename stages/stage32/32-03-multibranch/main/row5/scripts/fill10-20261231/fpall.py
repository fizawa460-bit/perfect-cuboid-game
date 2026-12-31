import pickle,glob,itertools,numpy as np
def jl(a,b,c,d):
    lam=((a-c)*(b-d))/((a-d)*(b-c)); return 256*(lam**2-lam+1)**3/(lam**2*(lam-1)**2)
def fp(W,d):
    v=sorted([jl(*q) for q in itertools.combinations(W,4)],key=lambda z:(round(z.real,3),round(z.imag,3)))
    w=sorted([jl(d,*q) for q in itertools.combinations(W,3)],key=lambda z:(round(z.real,3),round(z.imag,3)))
    return np.array([sum(v),sum(np.array(v)**2)/1e6,sum(w),sum(np.array(w)**2)/1e6])
for p in ['015435','015444','015453','015543']:
    files=pickle.load(open('qlist_%s.pkl'%p,'rb'))+(['/mnt/project-files/.task-notes/cmsg_01Bdkah1Y5CGYoh5mZpgJCmk85Jod3XkaNX3wRRArVYFNT/genus2/fill10/q_c6_015444_%04d.pkl'%k for k in (124,125)] if p=='015444' else [])
    F=[]; T=[]
    for f in files:
        D=pickle.load(open(f,'rb')); F.append(fp(np.array(D['W']),D['d'])); T.append(D['tuple'])
    clash=0
    for i in range(len(F)):
        for j in range(i+1,len(F)):
            if np.max(np.abs(F[i]-F[j])/np.maximum(1,np.abs(F[j])))<1e-6: clash+=1
    print(p,'records',len(F),'distinct tuples',len(set(T)),'fingerprint clashes',clash)
