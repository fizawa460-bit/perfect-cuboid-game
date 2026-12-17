import pickle,sys
PR=int(sys.argv[1]);Q=int(sys.argv[2])
def inv(a): return pow(a%PR,PR-2,PR)
def fr(a,b): return a*inv(b)%PR
def sym(x):
    x%=PR; return x if x<PR//2 else x-PR
def rat(x):  # try small rational reconstruction
    x%=PR
    for den in range(1,2000):
        n=x*den%PR
        if n<10**9: return (n,den)
        if PR-n<10**9: return (n-PR,den)
    return None
alpha={'empty':[fr(-3,2),fr(-1,2),fr(1,2),fr(3,2)],'one':[fr(5,2),fr(-1,2),fr(1,2),fr(-5,2)]}
target={'empty':[0,5,22,60,92,150,264,280],'one':[0,13,70,156,316,390,840,728]}
out={}
for name in ('empty','one'):
    res=pickle.load(open('br_%s_%d_%d.pkl'%(name,PR,Q),'rb'))
    cL=[0]*(Q+1)
    for r in range(4):
        for s in range(4):
            eps=1 if s%2==0 else -1
            for n in range(Q+1):
                cL[n]=(cL[n]+2*eps*(8*res[(2,1,r,s)][n]+4*alpha[name][r]*res[(1,1,r,s)][n]))%PR
    print(name,[rat(v) for v in cL[:9]])
    T=target[name]
    k=fr(T[1],1)*inv(cL[1])%PR
    print(' kappa',rat(k),'pred',[sym(k*v) for v in cL[:9]],'target',T)
    out[name]=(k,cL)
pickle.dump(out,open('cL_%d_%d.pkl'%(PR,Q),'wb'))
