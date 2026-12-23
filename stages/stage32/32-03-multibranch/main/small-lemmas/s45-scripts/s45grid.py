import sys
from tree import check,linepat
from hang import hangtree
N=int(sys.argv[1]); tot=ok=0; bad=[]
for n in range(5,N+1,2):
    m=(n-1)//2
    for a in range(0,m+1,2):
        for c in range(0,m+1,2):
            if 2*m-a-c<2 or (a==0 and c==0): continue
            s=linepat(m,a,c)
            if s is not None:
                e=[(i,i+1,int(ch)) for i,ch in enumerate(s)]
            elif a>=2 and c>=2:
                e=hangtree(m,a,c)
            else:
                bad.append((n,a,c,'none'));continue
            tot+=1
            if check(n,e,a,c): ok+=1
            else: bad.append((n,a,c))
print(N,"types",tot,"ok",ok,"bad",bad[:10],len(bad))
