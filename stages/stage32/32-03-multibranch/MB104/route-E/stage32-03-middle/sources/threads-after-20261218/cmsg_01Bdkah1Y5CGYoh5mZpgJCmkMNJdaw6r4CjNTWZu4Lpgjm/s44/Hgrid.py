import itertools, sys
exec(open('valid.py').read().split("lam=tuple")[0])
t=int(sys.argv[1]); others=[int(x) for x in sys.argv[2].split(',')] if sys.argv[2]!='-' else []; M=int(sys.argv[3])
assert len(others)==t-1
A=[[0]*(M+1) for _ in range(M+1)]; D=[[0]*(M+1) for _ in range(M+1)]
ng=0
for pr in pairings(list(range(4*t+2))):
    G=build(t,pr)
    if G is None: continue
    fa=G['face_of'][G['L1']]; fb=G['face_of'][G['L2']]
    if fa==fb: continue
    ng+=1
    F=len(G['faces']); rest=[i for i in range(F) if i not in (fa,fb)]
    for perm in itertools.permutations(others):
        for a in range(1,M+1):
            for b in range(1,M+1):
                Ls=[0]*F; Ls[fa]=a; Ls[fb]=b
                for i,v in zip(rest,perm): Ls[i]=v
                x,y=counts(G,Ls); A[a][b]+=x; D[a][b]+=y
print("t",t,"others",others,"skeletons(diff)",ng)
def H(T,a,b): return T[a][b]-T[a-1][b]-T[a][b-1]+T[a-1][b-1]
print("A grid");[print(a,A[a][1:]) for a in range(1,M+1)]
print("D grid");[print(a,D[a][1:]) for a in range(1,M+1)]
bad=0
print("H even (i,j)=(a-1,b-1) vs H odd")
for a in range(1,M+1):
    print([ (H(A,a,b),H(D,a,b)) for b in range(1,M+1)])
    for b in range(1,M+1):
        if H(A,a,b)>H(D,a,b): bad+=1
print("pointwise H(2i,2j)>H(2i+1,2j+1) count",bad)
bad2=0
for a in range(2,M+1):
    for b in range(2,M+1):
        if H(A,a,b)>H(D,a-1,b-1): bad2+=1
print("H(2i,2j)>H(2i-1,2j-1) count",bad2)
