import sys,pickle
def comps(s,t,n):
    # components of graph with edges from involutions s,t ; return list of (size, pattern)
    seen=set();out=[]
    for v in range(n):
        if v in seen: continue
        comp=[v];seen.add(v);st=[v]
        while st:
            x=st.pop()
            for g in (s,t):
                y=g[x]
                if y not in seen: seen.add(y);comp.append(y);st.append(y)
        k=len(comp)
        fs=sum(1 for x in comp if s[x]==x);ft=sum(1 for x in comp if t[x]==x)
        if k==1: out.append('P1')
        elif fs==0 and ft==0: out.append('C%d'%k)
        else: out.append('P%d%s'%(k,'s' if fs>ft else ('t' if ft>fs else '=')))  # endpoints fixed by s => fold on s-side? 
    return sorted(out)
for fn in sys.argv[1:]:
    L=pickle.load(open(fn,'rb'));print(fn)
    for k in L:
        s=[list(x) for x in k];n=len(s[0])
        print(' ',[sum(1 for x in range(n) if g[x]==x) for g in s],'|',
              ' '.join(c for c in comps(s[0],s[1],n) if c[0]=='P' and c!='P1'),'|',
              ' '.join(c for c in comps(s[1],s[2],n) if c[0]=='P' and c!='P1'),'|',
              ' '.join(c for c in comps(s[2],s[0],n) if c[0]=='P' and c!='P1'))
