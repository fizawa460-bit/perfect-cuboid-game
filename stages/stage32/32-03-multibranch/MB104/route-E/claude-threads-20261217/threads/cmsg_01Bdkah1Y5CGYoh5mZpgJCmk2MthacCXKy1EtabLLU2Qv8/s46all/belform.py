import sys
from bel_tree import check
from construct import isprime
def legs(m,a):
    r=m-a
    return ["01","20"+"1020"*(r//2-1),"12"+"0212"*(a//2-1)+"02"]
def edges(m,a):
    e=[];nxt=1
    for leg in legs(m,a):
        prev=0
        for ch in leg: e.append((prev,nxt,int(ch)));prev=nxt;nxt+=1
    return e,nxt
tot=ok=0;bad=[]
for p in range(13,int(sys.argv[1])+1,4):
    if not isprime(p): continue
    m=(p-1)//2
    for a in range(2,m,2):
        e,n=edges(m,a);assert n==p
        tot+=1
        if check(p,a,e): ok+=1
        else: bad.append((p,a))
print(tot,ok,bad[:10])
