# S43 general: types inf (2^m,1), 0 (2^r,1^{n-2r}), 2 (4^{a/2},2^{m-a},1), -2 (4^{c/2},2^{m-c},1); a,c even <=m, a+c+2r=2m, r>=1
from base import comp,ctype,trans
def seq(m,a,c):
    A,C=a//2,c//2;r=m-A-C
    big,small=('12','0') if A>=C else ('0','12')
    B,S=max(A,C),min(A,C)
    xs=['1']+[big,small]*S+([big]+['1',big]*(B-S-1) if B>S else [])
    xs+=['1']*(m-len(xs))
    assert len(xs)==m and xs.count('1')==r
    return xs
def build(n,xs):
    s=[list(range(n)) for _ in range(4)]
    for j,x in enumerate(xs):
        u=2*j
        for ch in x: c=int(ch);s[c][u]=u+1;s[c][u+1]=u
        s[3][u+1]=u+2;s[3][u+2]=u+1
    return s
def ty(L): return tuple(sorted(L,reverse=True))
cnt=bad=0
for n in range(5,202,2):
    m=(n-1)//2
    for a in range(0,m+1,2):
        for c in range(0,m+1,2):
            if (2*m-a-c)%2 or 2*m-a-c<2: continue
            r=(2*m-a-c)//2
            xs=seq(m,a,c);s=build(n,xs)
            g=[comp(s[0],s[1]),comp(s[1],s[2]),comp(s[2],s[3]),comp(s[3],s[0])]
            ok=(ctype(g[0])==ty([2]*m+[1]) and ctype(g[1])==ty([2]*r+[1]*(n-2*r))
                and ctype(g[2])==ty([4]*(a//2)+[2]*(m-a)+[1]) and ctype(g[3])==ty([4]*(c//2)+[2]*(m-c)+[1]) and trans(g))
            cnt+=1;bad+=not ok
            if not ok and bad<5: print("bad",n,a,c,xs)
print("checked",cnt,"bad",bad)
