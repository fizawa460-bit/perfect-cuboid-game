# Z10: 標数 p で「脚2(次数p、c=2、良い)」と「脚1(次数p-1、余り0)」の組で、
# 奇点の一致(ラベル=対が同じ)が 2p+1 個以上のものを探す(ラベルの型は問わない、ゆるい探索)
import sys, itertools, cypari2
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
p=int(sys.argv[1]); k=int(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else p; m=(n-1)//2; d1=n-1
q=p**k
g=pari(f"ffgen({q},'u)"); w=pari.ffprimroot(g); els=[0*g]+[w**j for j in range(q-1)]
I=[e for e in els if e*e+1==0][0]
x=pari('x')
pairs=[('0','inf'),(1*g**0,-1*g**0),(I,-I)]
def pair_of(val):  # val: 'inf' or ff element
    if val=='inf' or val==0*g: return 0
    if val==g**0 or val==-g**0: return 1
    if val==I or val==-I: return 2
    return None
def good_leg2(N,D):
    W=N*D+2*x*(pari.deriv(N,'x')*D-N*pari.deriv(D,'x'))
    F=x**4*N**8-D**8
    if F%W!=0: return None
    if N.polcoef(0)==0 or D.polcoef(0)==0: return None
    for a,b in [(N,D),(W,N*D),(W,pari.deriv(W,'x')),(N,pari.deriv(N,'x')),(D,pari.deriv(D,'x'))]:
        if pari.poldegree(pari.gcd(a,b))>0: return None
    R=F/W**2
    if pari.poldegree(pari.gcd(R,pari.deriv(R,'x')))>0 or pari.poldegree(pari.gcd(R,W))>0: return None
    return R

def leg1_ok(A,B,G,Ib,d1):
    Wr=pari.deriv(A,'x')*B-A*pari.deriv(B,'x')
    if pari.poldegree(Wr)<0: return False
    if pari.poldegree(pari.gcd(Wr,pari.deriv(Wr,'x')))>0: return False
    H=A*B*(A**4-B**4)
    if H%Wr!=0: return False
    if pari.poldegree(Wr)<2*d1-2:
        if pari.poldegree(Wr)<2*d1-3: return False
        a_,b_=A.polcoef(d1),B.polcoef(d1); val='inf' if b_==0 else a_/b_
        if not (val=='inf' or val==0*G or val==G**0 or val==-G**0 or val==Ib or val==-Ib): return False
    return True
legs=[]
for a in itertools.product(range(q),repeat=m):
    N=x**m+sum(els[a[j]]*x**j for j in range(m))
    for b in itertools.product(range(q),repeat=m):
        D=x**m+sum(els[b[j]]*x**j for j in range(m))
        R=good_leg2(N,D)
        if R is not None: legs.append((N,D,R))
print('good leg2 over F_%d:'%q,len(legs),flush=True)
def roots_ext(R):
    # R の根を分解体で(次数 = 因子次数の lcm)
    fa=pari.factor(R)[0]; L=1
    for f in fa: L=pari.lcm(L,pari.poldegree(f))
    return int(L)
for (N,D,R) in legs:
    L=roots_ext(R); K=k*L
    G=pari(f"ffgen({p**K},'v)")
    emb=pari.ffembed(g,G)
    mp_=lambda e: pari.ffmap(emb,e)
    Nb=pari.ffmap(emb,N); Db=pari.ffmap(emb,D); Rb=pari.ffmap(emb,R); Ib=mp_(I)
    rts=list(pari.polrootsmod(Rb)) if False else [ -f.polcoef(0) for f in pari.factor(Rb)[0]]
    O2=[('fin',r) for r in rts]+[('fin',0*G),('inf',None)]
    def f2(pt):
        if pt[0]=='inf': return 'inf'
        v=pt[1]; dd=pari.subst(Db,'x',v)
        return 'inf' if dd==0 else v*pari.subst(Nb,'x',v)**2/dd**2
    lab2=[]
    for pt in O2:
        val=f2(pt)
        if val=='inf' or val==0*G: lab2.append(0)
        elif val==G**0 or val==-G**0: lab2.append(1)
        elif val==Ib or val==-Ib: lab2.append(2)
        else: lab2.append(None)
    assert None not in lab2, lab2
    vals_by_pair=[[('fin',0*G),('inf',None)],[('fin',G**0),('fin',-G**0)],[('fin',Ib),('fin',-Ib)]]
    best=0; found=[]
    n2=len(O2)
    import itertools as it2
    seenS=set()
    for EX in it2.combinations(range(n2),n2-(2*n+1)):
      rest=[j for j in range(n2) if j not in EX]
      S=tuple(rest[:2*d1+1])
      if S in seenS: continue
      seenS.add(S)
      if True:
        for ch in itertools.product(range(2),repeat=2*d1+1):
                rows=[]
                for idx,c in zip(S,ch):
                    pt=O2[idx]; y=vals_by_pair[lab2[idx]][c]
                    # 同次: 点 (s:t)、値 (y1:y0)、条件 A(s,t)*y0 - B(s,t)*y1 = 0
                    s,t=(pt[1],G**0) if pt[0]=='fin' else (G**0,0*G)
                    y1,y0=(y[1],G**0) if y[0]=='fin' else (G**0,0*G)
                    mon=[s**j*t**(d1-j) for j in range(d1+1)]
                    rows.append([y0*mm for mm in mon]+[-y1*mm for mm in mon])
                Mx=pari.matrix(len(rows),2*d1+2,[e for r in rows for e in r])
                ker=pari.matker(Mx)
                if int(pari.matsize(ker)[1])!=1: continue
                v=ker[:,0] if False else [ker[j,0] for j in range(2*d1+2)]
                A=sum(v[j]*x**j for j in range(d1+1)); B=sum(v[d1+1+j]*x**j for j in range(d1+1))
                if pari.poldegree(pari.gcd(A,B))>0 or max(int(pari.poldegree(A)),int(pari.poldegree(B)))<d1: continue
                # 脚1の分岐点が B の上か: 臨界値の検査は省略し、一致数だけ数える
                cnt=0
                for idx,pt in enumerate(O2):
                    if pt[0]=='inf':
                        a_,b_=A.polcoef(d1),B.polcoef(d1)
                    else:
                        a_,b_=pari.subst(A,'x',pt[1]),pari.subst(B,'x',pt[1])
                    if b_==0: val='inf'
                    else: val=a_/b_
                    if val=='inf' or val==0*G: l=0
                    elif val==G**0 or val==-G**0: l=1
                    elif val==Ib or val==-Ib: l=2
                    else: l=None
                    if l==lab2[idx]: cnt+=1
                if cnt>best: best=cnt
                if cnt>=2*n+1: found.append((str(A),str(B),cnt,'LEG1-OK' if leg1_ok(A,B,G,Ib,d1) else 'not-remainder0'))
    print('leg2',N,D,'O2',n2,'best coincidences',best,'need',2*n+1,'found',len(found),flush=True)
    from collections import Counter
    print('   leg1 validity',Counter(f[3] for f in found),flush=True)
    for f in [f for f in found if f[3]=='LEG1-OK'][:3]: print('   ',f)
