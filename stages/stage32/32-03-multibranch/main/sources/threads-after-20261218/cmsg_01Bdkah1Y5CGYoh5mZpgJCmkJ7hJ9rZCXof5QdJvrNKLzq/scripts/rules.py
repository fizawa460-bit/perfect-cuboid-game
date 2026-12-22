import sys
data={}
for line in open(sys.argv[1]):
    t=line.split()
    if len(t)==3: data[(int(t[0]),int(t[1]))]=int(t[2])
for line in open(sys.argv[2]):
    t=line.split()
    if len(t)==3: data.setdefault((int(t[0]),int(t[1])),int(t[2]))
def cnt(n,k,cond):
    c=0
    x=1
    while x*x<n:
        w=1
        while x*x+k*w*w<=n:
            if x*x+k*w*w==n and cond(x,w): c+=1
            w+=1
        x+=1
    return c
odd=lambda x,w: x%2==1 and w%2==1
for a,k in [(4,8),(8,32),(12,72)]:
    bad=[];tested=[]
    for (n,aa),v in sorted(data.items()):
        if aa!=a: continue
        m=(n-1)//2
        if m-a<0: continue
        lhs=v%2; rhs=cnt(n,k,odd)%2
        tested.append(n)
        if lhs!=rhs: bad.append((n,v,cnt(n,k,odd)))
    print("a=",a,"k=",k,"tested",len(tested),min(tested),max(tested),"mismatch",bad)
