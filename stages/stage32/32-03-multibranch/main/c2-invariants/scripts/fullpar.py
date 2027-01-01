import sys
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'realj.py')).read().split("if __name__=='__main__':")[0])
n=int(sys.argv[1]); T=tuple(int(c) for c in sys.argv[2])
X,canon,mul,word,gens=allX(n,T,tries=int(sys.argv[3]) if len(sys.argv)>3 else 3000)
L=sorted(X); idx={t:i for i,t in enumerate(L)}
r=len(T); pairs=[(j,k) for j in range(r) for k in range(j+1,r)]
odd=[]
for (j,k),w in zip(pairs,gens):
    p=[idx[canon(word(t,w))] for t in L]
    if sgn_perm(p): odd.append((j,k))
print(n,T,'|X|',len(L),'odd twists on full X',odd)
