import sys,subprocess,random,flint
gb,p=sys.argv[1],int(sys.argv[2])
s=open(gb).read(); body=s[s.index('['):s.rindex(']')+1].strip('[]:\n ').replace('^1','')
V=[v.strip() for v in s.split("#variable order:")[1].split("\n")[0].split(",")]
res=[]
for trial in range(int(sys.argv[3]) if len(sys.argv)>3 else 3):
  co=[random.randrange(1,p) for v in V]
  lf='+'.join(f'{c}*{v}' for c,v in zip(co,V))
  scr=f'''ring S=({p}),({",".join(V)}),dp; ideal G={body}; G=std(G);
ideal B=kbase(G); int d=size(B); poly t={lf}; int i,j; poly q; matrix A[d][d];
for(i=1;i<=d;i++){{ q=reduce(t*B[i],G); while(q!=0){{ for(j=1;j<=d;j++){{ if(leadmonom(q)==B[j]){{A[j,i]=leadcoef(q); break;}} }} q=q-lead(q); }} }}
link l=":w A.txt"; write(l,string(d)); string row; for(i=1;i<=d;i++){{ row=""; for(j=1;j<=d;j++){{ row=row+string(A[i,j])+" "; }} write(l,row); }} close(l); quit;'''
  open('mm.sing','w').write(scr); subprocess.run(['Singular','-q','mm.sing'],check=True)
  L=open('A.txt').read().split('\n'); d=int(L[0]); A=[[int(x)%p for x in L[1+i].split()] for i in range(d)]
  M=flint.nmod_mat(A,p); cp=M.charpoly()
  g=cp.gcd(cp.derivative()); sq=cp.degree()-g.degree()
  res.append(sq); print('trial',trial,'deg',cp.degree(),'sqfree deg',sq,flush=True)
print('max distinct', max(res))
