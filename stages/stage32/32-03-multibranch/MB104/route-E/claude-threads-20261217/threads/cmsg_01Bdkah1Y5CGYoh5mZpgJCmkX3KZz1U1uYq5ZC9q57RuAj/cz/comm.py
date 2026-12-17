import pickle,sys
types,L,P=pickle.load(open(sys.argv[1],'rb'));N=len(L);n=len(L[0][0])
def mul(a,b): return tuple(b[a[i]] for i in range(n))
def com(a,b): return mul(a,b)==mul(b,a)
def trans(gs):
    s={0};st=[0]
    while st:
        x=st.pop()
        for g in gs:
            y=g[x]
            if y not in s: s.add(y);st.append(y)
    return len(s)==n
fix=[i for i in range(N) if P['X1'][i]==i]
c=[i for i,t in enumerate(L) if com(t[3],t[4]) and com(t[0],t[1])]
print('Fix(X1)',len(fix),'commuting',len(c),'same set',set(fix)==set(c))
bad=[i for i in fix if i not in set(c)]
for i in bad[:3]:
    t=L[i];print('fixed not commuting; main side transitive?',trans([t[2],t[5],mul(t[3],t[4]),mul(t[0],t[1])]))
ntr=sum(1 for i in c if not trans([L[i][2],L[i][5],mul(L[i][3],L[i][4]),mul(L[i][0],L[i][1])]))
print('commuting with main side intransitive',ntr)
