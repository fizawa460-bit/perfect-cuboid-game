// Exhaustive certified search: for every leg (cover F, 3 simple points -> inf,2,-2) enumerate all
// involutions b with |O ∩ bO| >= |O|-4 (via a fully good V4-orbit among the first five), using
// rigorous complex disk arithmetic (midpoint-radius, rounding bounded by u=2^-52 as in fork_cert/disk.py).
#include <stdio.h>
#include <stdlib.h>
#include <complex.h>
#include <math.h>
#include <string.h>
typedef double complex cx;
typedef struct {cx c; double r;} Dk;
static const double U=2.220446049250313e-16, SAFE=1+1e-13, TINY=1e-300;
static int fail_inv=0;
static inline Dk dk(cx c,double r){Dk d={c,r};return d;}
static inline Dk add(Dk a,Dk b){cx c=a.c+b.c; return dk(c,(a.r+b.r+U*cabs(c))*SAFE+TINY);}
static inline Dk sub(Dk a,Dk b){cx c=a.c-b.c; return dk(c,(a.r+b.r+U*cabs(c))*SAFE+TINY);}
static inline Dk neg(Dk a){return dk(-a.c,a.r);}
static inline Dk mul(Dk a,Dk b){cx c=a.c*b.c; double A=cabs(a.c),B=cabs(b.c); return dk(c,(A*b.r+a.r*B+a.r*b.r+4*U*A*B)*SAFE+TINY);}
static inline Dk scal(Dk a,double s){return dk(a.c*s,fabs(s)*a.r*(1+2*U)+TINY);}  // s exact power of 2 used only
static inline int inv(Dk a,Dk*o){double A=cabs(a.c); if(A<=a.r*(1+1e-12)) return 0; double den=A*A-a.r*a.r; cx c=conj(a.c)/den;
  double denlo=A*A*(1-8*U)-a.r*a.r*(1+8*U); if(denlo<=0) return 0; *o=dk(c,(a.r/denlo+16*U*cabs(c))*SAFE+TINY); return 1;}
static inline int dvd(Dk a,Dk b,Dk*o){Dk ib; if(!inv(b,&ib)) return 0; *o=mul(a,ib); return 1;}
// sqrt of a disk not containing 0: returns one root disk; the other root is its negative.
// |sqrt(c+d)-sqrt(c)| <= r/sqrt(2|c|-r) for the root on the same side (see fork_gapB.md).
static inline int dsqrt(Dk a,Dk*o){double A=cabs(a.c); if(a.r>=A*(1-1e-12)) return 0; cx s=csqrt(a.c);
  double e=a.r/sqrt((2*A-a.r)*(1-4*U)); *o=dk(s,(e+8*U*cabs(s))*SAFE+TINY); return 1;}
static inline int isect(Dk a,Dk b){return cabs(a.c-b.c)*(1-4*U) <= (a.r+b.r)*SAFE;}
// T_{a,b,c}(t) = ((t-a)(c-b))/((t-b)(c-a)) ; Tinv_{a,b,c}(l) = (a(c-b) - l b(c-a))/((c-b) - l(c-a))
static inline int Tp(Dk a,Dk b,Dk c,Dk t,Dk*o){return dvd(mul(sub(t,a),sub(c,b)),mul(sub(t,b),sub(c,a)),o);}
static inline int Tinv(Dk a,Dk b,Dk c,Dk l,Dk*o){Dk cb=sub(c,b),ca=sub(c,a); return dvd(sub(mul(a,cb),mul(l,mul(b,ca))),sub(cb,mul(l,ca)),o);}
static int NO; static Dk O[64]; static int ord[64]; static double rmaxO;
static int cmpre(const void*x,const void*y){double a=creal(O[*(int*)x].c),b=creal(O[*(int*)y].c); return a<b?-1:a>b;}
// membership: returns 1 if disk R intersects some O disk (inconclusive/pass), 0 if certified outside O
static inline int inO(Dk R){
  if(!(R.r<1e3) || !isfinite(creal(R.c))||!isfinite(cimag(R.c))) return 1;
  double lo=creal(R.c)-R.r-rmaxO-1e-12*(1+fabs(creal(R.c))), hi=creal(R.c)+R.r+rmaxO+1e-12*(1+fabs(creal(R.c)));
  int L=0,H=NO; while(L<H){int M=(L+H)/2; if(creal(O[ord[M]].c)<lo) L=M+1; else H=M;}
  for(int k=L;k<NO && creal(O[ord[k]].c)<=hi;k++) if(isect(R,O[ord[k]])) return 1;
  return 0;}
// generic Mobius p->q evaluated at t; returns 0 if inconclusive
static inline int mob(Dk*p,Dk*q,Dk t,Dk*o){Dk l; if(!Tp(p[0],p[1],p[2],t,&l)) return 0; return Tinv(q[0],q[1],q[2],l,o);}

static const double INVM[9][8]={
{0,1,0,0,0,0,0,-1},{0,0,1,0,-1,0,0,0},
{0,0.70710678118654757,0,0.70710678118654757,0,0.70710678118654757,0,-0.70710678118654757},
{0,0.70710678118654746,0.70710678118654746,0,-0.70710678118654746,0,0,-0.70710678118654746},
{0,0,0.70710678118654746,0.70710678118654746,-0.70710678118654746,0.70710678118654746,0,0},
{0,0.70710678118654757,0,-0.70710678118654757,0,-0.70710678118654757,0,-0.70710678118654757},
{0,0,0.70710678118654746,-0.70710678118654746,-0.70710678118654746,-0.70710678118654746,0,0},
{0,0,0,1,0,1,0,0},
{0,0.70710678118654746,-0.70710678118654746,0,0.70710678118654746,0,0,-0.70710678118654746}};
// returns index of octahedral involution near b (from centers), or -1
static int classify(int mode,int*pi,int*qi,int xi){
  cx B[4];
  if(mode==1){ cx x=O[xi].c; cx M[4]={1,-x,1,x}; cx Mi[4]={x,x,-1,1}; // inverse up to det
    cx D_[4]={-1,0,0,1}; cx T1[4]={D_[0]*M[0],D_[0]*M[1],D_[3]*M[2],D_[3]*M[3]};
    B[0]=Mi[0]*T1[0]+Mi[1]*T1[2]; B[1]=Mi[0]*T1[1]+Mi[1]*T1[3]; B[2]=Mi[2]*T1[0]+Mi[3]*T1[2]; B[3]=Mi[2]*T1[1]+Mi[3]*T1[3];
  } else { cx a=O[pi[0]].c,b=O[pi[1]].c,c=O[pi[2]].c; cx Mp[4]={c-b,-a*(c-b),c-a,-b*(c-a)};
    a=O[qi[0]].c;b=O[qi[1]].c;c=O[qi[2]].c; cx Mq[4]={c-b,-a*(c-b),c-a,-b*(c-a)}; cx Qi[4]={Mq[3],-Mq[1],-Mq[2],Mq[0]};
    B[0]=Qi[0]*Mp[0]+Qi[1]*Mp[2]; B[1]=Qi[0]*Mp[1]+Qi[1]*Mp[3]; B[2]=Qi[2]*Mp[0]+Qi[3]*Mp[2]; B[3]=Qi[2]*Mp[1]+Qi[3]*Mp[3]; }
  cx det=B[0]*B[3]-B[1]*B[2]; cx sq=csqrt(det); for(int i=0;i<4;i++) B[i]/=sq;
  for(int k=0;k<9;k++){ for(int sg=-1;sg<=1;sg+=2){ double mx=0; for(int i=0;i<4;i++){ cx v=INVM[k][2*i]+I*INVM[k][2*i+1]; double d=cabs(B[i]-sg*v); if(d>mx) mx=d;} if(mx<1e-6) return k; } }
  return -1;}

static long long nV4idxfail=0,nNidfail=0;
static const int V4IDX[3][4]={{1,0,3,2},{2,3,0,1},{3,2,1,0}}; // -z, 1/z, -1/z on positions within an orbit
static int v4of(int cl){return cl==0?0:(cl==7?1:(cl==1?2:-1));}
// check index-exactness: mode0 data p->q equals V4 element action on indices
static int v4exact(int mode,int*pi,int*qi,int cl){ if(mode!=0) return 0; int e=v4of(cl); if(e<0) return 0;
  for(int s=0;s<3;s++){ int t=pi[s]; int img=(t/4)*4+V4IDX[e][t%4]; if(img!=qi[s]) return 0;} return 1;}
static cx mobmat(const double*M,cx z){cx a=M[0]+I*M[1],b=M[2]+I*M[3],c=M[4]+I*M[5],d=M[6]+I*M[7]; return (a*z+b)/(c*z+d);}
static double chd(cx a,cx b){return 2*cabs(a-b)/sqrt((1+cabs(a)*cabs(a))*(1+cabs(b)*cabs(b)));}
// numeric identification: nu(O[pi[s]]) nearest is qi[s] with margin
static int nuident(int mode,int*pi,int*qi,int xi,int mxi,int cl){
  int P[3],Q[3]; if(mode==1){P[0]=xi;Q[0]=xi;P[1]=mxi;Q[1]=mxi;P[2]=-1;} else for(int s=0;s<3;s++){P[s]=pi[s];Q[s]=qi[s];}
  for(int s=0;s<3;s++){ if(P[s]<0) continue; cx v=mobmat(INVM[cl],O[P[s]].c); double d1=1e9,d2=1e9; int bi=-1;
    for(int u=0;u<NO;u++){ double d=chd(v,O[u].c); if(d<d1){d2=d1;d1=d;bi=u;} else if(d<d2) d2=d; }
    if(bi!=Q[s]||d1>1e-7||d2<1e-4) return 0; }
  return 1;}
static int legmask; static long long nV4=0,nN=0,nX=0,nlegN=0;
long long nleg=0,ncand=0,npass2=0,nsurv=0,nbadleg=0;
FILE*fs;
// full check: count certified-bad points. ptsidx p[3] indices with images qidx. mode 0 generic p->q, mode 1 fixed pts x,-x

static int adjn[64], adj[64][64], matchu[64], seenu[64];
static void adjO(Dk R,int t){ adjn[t]=0;
  if(!(R.r<1e3) || !isfinite(creal(R.c))||!isfinite(cimag(R.c))){ for(int u=0;u<NO;u++) adj[t][adjn[t]++]=u; return; }
  for(int u=0;u<NO;u++) if(isect(R,O[u])) adj[t][adjn[t]++]=u; }
static int aug(int t){ for(int k=0;k<adjn[t];k++){ int u=adj[t][k]; if(seenu[u]) continue; seenu[u]=1; if(matchu[u]<0||aug(matchu[u])){matchu[u]=t; return 1;} } return 0; }
static int maxmatch(void){ for(int u=0;u<NO;u++) matchu[u]=-1; int c=0; for(int t=0;t<NO;t++){ memset(seenu,0,sizeof(seenu)); c+=aug(t);} return c; }
int DBG=0;
static int fullcheck(int mode,int*pi,int*qi,int xi,int mxi,int*goodcnt){
  for(int t=0;t<NO;t++){
    Dk R; int ok;
    if(mode==0){ int known=-1; for(int s=0;s<3;s++) if(t==pi[s]) known=qi[s]; if(known>=0){adjn[t]=1; adj[t][0]=known; continue;}
      Dk p[3]={O[pi[0]],O[pi[1]],O[pi[2]]}, q[3]={O[qi[0]],O[qi[1]],O[qi[2]]}; ok=mob(p,q,O[t],&R);}
    else { if(t==xi||t==mxi){adjn[t]=1; adj[t][0]=t; continue;} Dk s; ok=dvd(sub(O[t],O[xi]),add(O[t],O[xi]),&s); if(ok){ s=neg(s); Dk one=dk(1,0);
        ok=dvd(mul(O[xi],add(one,s)),sub(one,s),&R);} }
    if(!ok){ adjn[t]=NO; for(int u=0;u<NO;u++) adj[t][u]=u; } else adjO(R,t);
  }
  int good=maxmatch(); int bad=NO-good;
  *goodcnt=good; return bad;}
static int UNORD=0;
int main(int argc,char**argv){ if(argc>2) UNORD=atoi(argv[2]);
  int m=atoi(argv[1]); int N=2*m+4; char fn[256]; sprintf(fn,"/tmp/gg2/fork_gap624/simple%d.bin",m);
  FILE*f=fopen(fn,"rb"); fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); int ncov=sz/(N*3*8);
  double*buf=malloc(sz); fread(buf,1,sz,f); fclose(f);
  sprintf(fn,"/tmp/gg2/fork_gap624/surv%d.txt",m); fs=fopen(fn,"w");
  NO=4*(2*m+1); int need=NO-4;
  long long ninconclO=0;
  for(int cv=0;cv<ncov;cv++){ long long X0=nX,I0=nV4idxfail,N0=nNidfail,B0=nbadleg;
    Dk S[32]; for(int i=0;i<N;i++) S[i]=dk(buf[(cv*N+i)*3]+I*buf[(cv*N+i)*3+1],buf[(cv*N+i)*3+2]);
    for(int a=0;a<N;a++) for(int bb=0;bb<N;bb++) for(int cc=bb+1;cc<N;cc++){ if(bb==a||cc==a) continue; if(UNORD && !(a<bb)) continue;
      nleg++;
      Dk za=S[a],zb=S[bb],zc=S[cc]; Dk al,be,tmp; int ok=1;
      ok&=dvd(scal(sub(add(zb,zc),scal(za,2)),2),sub(zb,zc),&al);
      be=sub(scal(sub(zb,za),2),mul(al,zb));
      int no=0;
      for(int i=0;i<N && ok;i++){ if(i==a||i==bb||i==cc) continue;
        Dk w; ok&=dvd(add(mul(al,S[i]),be),sub(S[i],za),&w); if(!ok) break;
        // z+1/z = P = sqrt(w+2), z-1/z = Mm = sqrt(w-2); orbit = {±(P+Mm)/2, ±(P-Mm)/2} for any branches
        Dk P,Mm,A,Bq,z1,iz1; ok&=dsqrt(add(w,dk(2,0)),&P); if(!ok)break; ok&=dsqrt(sub(w,dk(2,0)),&Mm); if(!ok)break;
        A=scal(add(P,Mm),0.5); Bq=scal(sub(P,Mm),0.5);
        if(cabs(A.c)>=cabs(Bq.c)){ z1=A; ok&=inv(A,&iz1); if(!ok)break; Dk t2; if(inv(Bq,&t2)){} 
          if(Bq.r<iz1.r && cabs(Bq.c-iz1.c)<=Bq.r+iz1.r){} } else { iz1=Bq; ok&=inv(Bq,&z1); if(!ok)break; }
        O[no++]=z1; O[no++]=neg(z1); O[no++]=iz1; O[no++]=neg(iz1);}
      DBG=(getenv("DBGLEG")&&cv==2&&a==0&&bb==2&&cc==5);
      if(DBG) for(int i=0;i<no;i++) fprintf(stderr,"O%d %g %g r %g\n",i,creal(O[i].c),cimag(O[i].c),O[i].r);
      if(!ok||no!=NO){ nbadleg++; fprintf(fs,"BADLEG %d %d %d %d\n",cv,a,bb,cc); continue;}
      // O disks pairwise disjoint (else labels not exact)
      rmaxO=0; for(int i=0;i<NO;i++){ if(O[i].r>rmaxO) rmaxO=O[i].r; for(int j=0;j<i;j++) if(isect(O[i],O[j])) ok=0;}
      if(!ok){ nbadleg++; fprintf(fs,"OVERLAPLEG %d %d %d %d\n",cv,a,bb,cc); continue;}
      for(int i=0;i<NO;i++) ord[i]=i; qsort(ord,NO,sizeof(int),cmpre);
      legmask=0;
      for(int k=0;k<5;k++){
        int xi=4*k,mxi=4*k+1,ixi=4*k+2,mixi=4*k+3; Dk x=O[xi],mx=O[mxi],ix=O[ixi],mix=O[mixi];
        for(int j=0;j<NO;j++){
          if(j==xi){ // b fixes x
            for(int l=0;l<NO;l++){ if(l==xi) continue; ncand++;
              int pass=1; Dk R;
              if(l==mxi){ // fixed points x,-x: b(t)=T^{-1}(-T(t)), T=(t-x)/(t+x)
                Dk tt[2]={ix,mix}; for(int s=0;s<2&&pass;s++){ Dk v; if(!dvd(sub(tt[s],x),add(tt[s],x),&v)){continue;} v=neg(v); Dk one=dk(1,0);
                  if(!dvd(mul(x,add(one,v)),sub(one,v),&R)) continue; if(!inO(R)) pass=0;}
                if(pass){ npass2++; int g; int pi[3]={0},qi[3]={0}; int bad=fullcheck(1,pi,qi,xi,mxi,&g);
                  if(bad<5){ nsurv++; int cl=classify(1,pi,qi,xi); if(cl==0||cl==1||cl==7){ nV4++; if(!v4exact(1,pi,qi,cl)) nV4idxfail++; } else if(cl>=0){nN++; legmask|=1<<cl; if(!nuident(1,pi,qi,xi,mxi,cl)) nNidfail++;} else {nX++; fprintf(fs,"X %d %d %d %d k%d FIX %d %d good %d\n",cv,a,bb,cc,k,xi,mxi,g);}} }
              } else {
                Dk p[3]={x,mx,O[l]}, q[3]={x,O[l],mx}; int pi[3]={xi,mxi,l},qi[3]={xi,l,mxi};
                int tl[2]={mixi,ixi};
                for(int s=0;s<2&&pass;s++){ int t=tl[s]; if(t==l) continue; if(!mob(p,q,O[t],&R)) continue; if(!inO(R)) pass=0;}
                if(pass){ npass2++; int g; int bad=fullcheck(0,pi,qi,xi,mxi,&g);
                  if(bad<5){ nsurv++; int cl=classify(0,pi,qi,xi); if(cl==0||cl==1||cl==7){ nV4++; if(!v4exact(0,pi,qi,cl)) nV4idxfail++; } else if(cl>=0){nN++; legmask|=1<<cl; if(!nuident(0,pi,qi,xi,mxi,cl)) nNidfail++;} else {nX++; fprintf(fs,"X %d %d %d %d k%d GEN %d %d %d %d %d %d good %d\n",cv,a,bb,cc,k,pi[0],pi[1],pi[2],qi[0],qi[1],qi[2],g);}} }
              }
            }
          } else if(j==mxi){ // b swaps x,-x ; enumerate u=b(1/x)
            for(int uu=0;uu<NO;uu++){ if(uu==xi||uu==mxi) continue; ncand++;
              Dk p[3]={x,mx,ix}, q[3]={mx,x,O[uu]}; int pi[3]={xi,mxi,ixi},qi[3]={mxi,xi,uu}; int pass=1; Dk R;
              if(uu!=mixi){ if(mob(p,q,mix,&R) && !inO(R)) pass=0; }
              if(pass){ npass2++; int g; int bad=fullcheck(0,pi,qi,xi,mxi,&g);
                if(bad<5){ nsurv++; int cl=classify(0,pi,qi,xi); if(cl==0||cl==1||cl==7){ nV4++; if(!v4exact(0,pi,qi,cl)) nV4idxfail++; } else if(cl>=0){nN++; legmask|=1<<cl; if(!nuident(0,pi,qi,xi,mxi,cl)) nNidfail++;} else {nX++; fprintf(fs,"X %d %d %d %d k%d GEN %d %d %d %d %d %d good %d\n",cv,a,bb,cc,k,pi[0],pi[1],pi[2],qi[0],qi[1],qi[2],g);}} }
            }
          } else { // x'=O[j] not in {x,-x}; y'=O[l], l not in {j, x}
            Dk xp=O[j];
            // precompute lambda for tests t in {mix, ix}: lam = T_{x,mx,xp}(t); image = (P - y' Qc)/(R - y')
            int tl[2]={mixi,ixi}; Dk Pp[2],Qc[2],Rr[2]; int okt[2]; Dk P0=mul(xp,x);
            for(int s=0;s<2;s++){ int t=tl[s]; okt[s]=0; if(t==j) continue; Dk lam; if(!Tp(x,mx,xp,O[t],&lam)) continue;
              Pp[s]=P0; Qc[s]=add(xp,mul(lam,sub(x,xp))); Rr[s]=add(mul(x,sub(dk(1,0),lam)),mul(lam,xp)); okt[s]=1;}
            for(int l=0;l<NO;l++){ if(l==j||l==xi) continue; ncand++;
              int pass=1; Dk y=O[l],R;
              for(int s=0;s<2&&pass;s++){ if(!okt[s]) continue; if(tl[s]==l) continue; // b(t)=b(y')?? no: t==l means b(y')? handled: t is test pt; if t==l then b(t)=b(y') = -x in O
                if(!dvd(sub(Pp[s],mul(y,Qc[s])),sub(Rr[s],y),&R)) continue; if(!inO(R)) pass=0;}
              if(pass){ npass2++; int pi[3]={xi,mxi,j},qi[3]={j,l,xi}; int g; int bad=fullcheck(0,pi,qi,xi,mxi,&g);
                if(bad<5){ nsurv++; int cl=classify(0,pi,qi,xi); if(cl==0||cl==1||cl==7){ nV4++; if(!v4exact(0,pi,qi,cl)) nV4idxfail++; } else if(cl>=0){nN++; legmask|=1<<cl; if(!nuident(0,pi,qi,xi,mxi,cl)) nNidfail++;} else {nX++; fprintf(fs,"X %d %d %d %d k%d GEN %d %d %d %d %d %d good %d\n",cv,a,bb,cc,k,pi[0],pi[1],pi[2],qi[0],qi[1],qi[2],g);}} }
            }
          }
        }
      }
      if(legmask){ nlegN++; fprintf(fs,"L %d %d %d %d %d\n",cv,a,bb,cc,legmask);}
    }
    fprintf(fs,"C %d X %lld V4idxfail %lld NVidfail %lld badleg %lld\n",cv,nX-X0,nV4idxfail-I0,nNidfail-N0,nbadleg-B0);
    if(cv%50==0){fprintf(stderr,"cv %d legs %lld cand %lld pass2 %lld surv %lld badleg %lld\n",cv,nleg,ncand,npass2,nsurv,nbadleg);}
  }
  fprintf(fs,"DONE m %d legs %lld cand %lld pass2 %lld surv %lld badleg %lld V4 %lld NV4 %lld X %lld legsN %lld V4idxfail %lld NVidfail %lld\n",m,nleg,ncand,npass2,nsurv,nbadleg,nV4,nN,nX,nlegN,nV4idxfail,nNidfail); fclose(fs);
  printf("DONE m %d legs %lld cand %lld pass2 %lld surv %lld badleg %lld V4 %lld NV4 %lld X %lld legsN %lld V4idxfail %lld NVidfail %lld\n",m,nleg,ncand,npass2,nsurv,nbadleg,nV4,nN,nX,nlegN,nV4idxfail,nNidfail);
}
