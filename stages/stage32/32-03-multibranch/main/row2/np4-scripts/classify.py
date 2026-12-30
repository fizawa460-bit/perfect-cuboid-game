import ast,sys,pickle
from collections import Counter,defaultdict
sh,ex=pickle.load(open('/tmp/np4/out_row2_4.log.shapes.pkl','rb'))
def info(c):
    s1,s2,edges,pairs,S,ns=c
    m=len(S);N=m+ns
    adj=defaultdict(list)
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    z=[i for i,x in enumerate(S) if x[1]=='Z/Z']
    if not z: return None
    z=z[0]
    # branches at zeta: which S points in each
    br=[]
    for nb in adj[z]:
        st=[(nb,z)];T=[]
        while st:
            x,p=st.pop()
            if x<m: T.append(S[x][1]+str(S[x][2]))
            for y in adj[x]:
                if y!=p: st.append((y,x))
        br.append(tuple(sorted(T)))
    return len(adj[z]),tuple(sorted(br))
cnt=Counter()
for i,(k,c) in enumerate(sorted(sh.items(),key=lambda t:('sh:Z:Z' not in t[0],t[0]))):
    r=info(ex[k])
    if r: cnt[r[0]]+=1; print(i,ex[k][0],ex[k][1],r)
print(cnt)
