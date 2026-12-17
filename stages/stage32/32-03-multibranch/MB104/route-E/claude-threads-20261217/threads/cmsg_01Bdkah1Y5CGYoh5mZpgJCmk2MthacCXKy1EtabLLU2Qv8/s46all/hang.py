import sys
from tree import check,linepat
from construct import isprime
def hangtree(m,a,c):
    sw=False
    if c<a: a,c=c,a;sw=True
    s="01"*(m-c)+"0201"*((c-a)//2)+"02"+"1202"*(a//2-1)
    L=len(s);assert L==2*m-2
    v=2*(m-a)
    e=[(i,i+1,int(s[i])) for i in range(L)]
    c1=3-int(s[v-1])-int(s[v]); c2=[x for x in (0,1,2) if x!=c1][1]
    e+= [(v,L+1,c1),(L+1,L+2,c2)]
    if sw: e=[(u,w,{0:1,1:0,2:2}[k]) for (u,w,k) in e]
    return e
if __name__=="__main__":
  P=int(sys.argv[1]);res={'reg_ok':0,'reg_bad':[],'all_ok':0,'all':0}
  for p in range(5,P+1,2):
      if not isprime(p): continue
      m=(p-1)//2
      for a in range(2,m+1,2):
          for c in range(2,m+1,2):
              if 2*m-a-c<2: continue
              ok=check(p,hangtree(m,a,c),a,c)
              res['all']+=1;res['all_ok']+=ok
              if a+c>m+1:
                  if ok: res['reg_ok']+=1
                  else: res['reg_bad'].append((p,a,c))
  print(P,res['all_ok'],'/',res['all'],'region ok',res['reg_ok'],'bad',res['reg_bad'][:10],len(res['reg_bad']))
  