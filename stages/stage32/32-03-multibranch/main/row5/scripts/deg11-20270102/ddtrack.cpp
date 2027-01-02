// Hybrid quad / double-quad (~68 digits) path tracker for the slack-0 cover system (same I/O as qtrack.c). 2027-01-02.
// Each step tries __float128 first (strict acceptance); if that fails it retries the same step in double-quad.
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
extern "C" {
#include <quadmath.h>
}
typedef __float128 Q;
struct DD { Q hi, lo; DD():hi(0),lo(0){} DD(Q a):hi(a),lo(0){} DD(int a):hi(a),lo(0){} DD(Q a,Q b):hi(a),lo(b){} };
static inline DD qts(Q a,Q b){ Q s=a+b; return DD(s,b-(s-a)); }
static inline DD ts(Q a,Q b){ Q s=a+b, bb=s-a; return DD(s,(a-(s-bb))+(b-bb)); }
static inline DD operator+(DD a,DD b){ DD s=ts(a.hi,b.hi); DD t=ts(a.lo,b.lo); s.lo+=t.hi; s=qts(s.hi,s.lo); s.lo+=t.lo; return qts(s.hi,s.lo); }
static inline DD operator-(DD a){ return DD(-a.hi,-a.lo); }
static inline DD operator-(DD a,DD b){ return a+(-b); }
static inline DD operator*(DD a,DD b){ Q p=a.hi*b.hi; Q e=fmaq(a.hi,b.hi,-p); e+=a.hi*b.lo+a.lo*b.hi; return qts(p,e); }
static inline DD operator/(DD a,DD b){ Q q1=a.hi/b.hi; DD r=a-b*DD(q1); Q q2=r.hi/b.hi; r=r-b*DD(q2); Q q3=r.hi/b.hi; DD s=qts(q1,q2); return s+DD(q3); }
static inline Q toq(DD a){ return a.hi+a.lo; } static inline Q toq(Q a){ return a; }
template<class T> struct Cx { T r,i; Cx():r(0),i(0){} Cx(T a):r(a),i(0){} Cx(T a,T b):r(a),i(b){} };
template<class T> inline Cx<T> operator+(Cx<T> a,Cx<T> b){ return Cx<T>(a.r+b.r,a.i+b.i); }
template<class T> inline Cx<T> operator-(Cx<T> a,Cx<T> b){ return Cx<T>(a.r-b.r,a.i-b.i); }
template<class T> inline Cx<T> operator-(Cx<T> a){ return Cx<T>(-a.r,-a.i); }
template<class T> inline Cx<T> operator*(Cx<T> a,Cx<T> b){ return Cx<T>(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r); }
template<class T> inline Cx<T> operator*(T s,Cx<T> b){ return Cx<T>(s*b.r,s*b.i); }
template<class T> inline Cx<T> operator/(Cx<T> a,Cx<T> b){ T d=b.r*b.r+b.i*b.i; return Cx<T>((a.r*b.r+a.i*b.i)/d,(a.i*b.r-a.r*b.i)/d); }
template<class T> inline Q ab2(Cx<T> a){ Q x=toq(a.r),y=toq(a.i); return x*x+y*y; }
template<class T> inline Cx<T> cvt(Cx<DD> a); template<> inline Cx<Q> cvt<Q>(Cx<DD> a){ return Cx<Q>(toq(a.r),toq(a.i)); } template<> inline Cx<DD> cvt<DD>(Cx<DD> a){ return a; }
template<class T> inline Cx<DD> up(Cx<T> a); template<> inline Cx<DD> up<Q>(Cx<Q> a){ return Cx<DD>(DD(a.r),DD(a.i)); } template<> inline Cx<DD> up<DD>(Cx<DD> a){ return a; }
typedef Cx<DD> CD;
static int n,K,m,ys[64],INF=1; static CD fixedc[3],L[64];
static DD rdd(const char*s){ Q h=strtoflt128(s,NULL); /* second pass for low part via decimal residual is skipped: inputs are quad-exact */ return DD(h); }
static void readc(CD*z){ char a[160],b[160]; if(scanf("%159s %159s",a,b)!=2){fprintf(stderr,"read\n");exit(1);} *z=CD(rdd(a),rdd(b)); }
template<class T> static void wpair(const Cx<T>*Wv,int y,Cx<T>*y0,Cx<T>*y1){ if(y==INF){*y0=Cx<T>(T(1));*y1=Cx<T>(T(0));} else {*y0=Wv[y];*y1=Cx<T>(T(1));} }
template<class T> static void evalFJ(const Cx<T>*u,const Cx<T>*Wv,const Cx<T>*dWv,Cx<T>*F,Cx<T>*J,Cx<T>*Fd){
  const Cx<T>*p=u,*q=u+n+1; Cx<T> c[64];
  for(int k=0;k<3;k++) c[k]=cvt<T>(fixedc[k]); for(int k=3;k<K;k++) c[k]=u[2*n+2+k-3];
  if(J) for(int i=0;i<m*m;i++) J[i]=Cx<T>();
  for(int k=0;k<K;k++){
    Cx<T> y0,y1; wpair(Wv,ys[k],&y0,&y1);
    Cx<T> V[64],D[64],D2[64]; V[0]=Cx<T>(T(1)); for(int i=1;i<=n;i++) V[i]=V[i-1]*c[k];
    D[0]=Cx<T>(); for(int i=1;i<=n;i++) D[i]=T(i)*V[i-1]; D2[0]=D2[1]=Cx<T>(); for(int i=2;i<=n;i++) D2[i]=T(i*(i-1))*V[i-2];
    Cx<T> Pv,Qv,Pd,Qd,Pdd,Qdd;
    for(int i=0;i<=n;i++){ Pv=Pv+V[i]*p[i]; Qv=Qv+V[i]*q[i]; Pd=Pd+D[i]*p[i]; Qd=Qd+D[i]*q[i]; Pdd=Pdd+D2[i]*p[i]; Qdd=Qdd+D2[i]*q[i]; }
    F[k]=y1*Pv-y0*Qv; F[K+k]=y1*Pd-y0*Qd;
    if(J){ for(int i=0;i<=n;i++){ J[k*m+i]=y1*V[i]; J[k*m+n+1+i]=-(y0*V[i]); J[(K+k)*m+i]=y1*D[i]; J[(K+k)*m+n+1+i]=-(y0*D[i]); }
      if(k>=3){ J[k*m+2*n+2+k-3]=y1*Pd-y0*Qd; J[(K+k)*m+2*n+2+k-3]=y1*Pdd-y0*Qdd; } }
    if(Fd){ Cx<T> d0= ys[k]==INF? Cx<T>() : dWv[ys[k]]; Fd[k]=-(d0*Qv); Fd[K+k]=-(d0*Qd); }
  }
  Cx<T> s; for(int i=0;i<2*n+2;i++) s=s+u[i]*cvt<T>(L[i]); F[2*K]=s-Cx<T>(T(1)); if(Fd) Fd[2*K]=Cx<T>();
  if(J) for(int i=0;i<2*n+2;i++) J[2*K*m+i]=cvt<T>(L[i]);
}
template<class T> static int solve(Cx<T>*A,Cx<T>*b){
  for(int col=0;col<m;col++){
    int piv=col; Q best=ab2(A[col*m+col]); for(int r=col+1;r<m;r++){ Q v=ab2(A[r*m+col]); if(v>best){best=v;piv=r;} }
    if(best==0) return 0;
    if(piv!=col){ for(int j=0;j<m;j++){ Cx<T> t=A[col*m+j]; A[col*m+j]=A[piv*m+j]; A[piv*m+j]=t; } Cx<T> t=b[col]; b[col]=b[piv]; b[piv]=t; }
    Cx<T> inv=Cx<T>(T(1))/A[col*m+col];
    for(int r=col+1;r<m;r++){ Cx<T> f=A[r*m+col]*inv; if(ab2(f)==0) continue; for(int j=col;j<m;j++) A[r*m+j]=A[r*m+j]-f*A[col*m+j]; b[r]=b[r]-f*b[col]; }
  }
  for(int r=m-1;r>=0;r--){ Cx<T> s=b[r]; for(int j=r+1;j<m;j++) s=s-A[r*m+j]*b[j]; b[r]=s/A[r*m+r]; }
  return 1;
}
template<class T> static Q nrm(const Cx<T>*v){ Q s=0; for(int i=0;i<m;i++) s+=ab2(v[i]); return sqrtq(s); }
template<class T> static Q scl(const Cx<T>*u){ Q mx=0; for(int i=0;i<m;i++){ Q a=sqrtq(ab2(u[i])); if(a>mx) mx=a; } return 1+mx; }
template<class T> static int vel(const Cx<T>*u,const Cx<T>*Wv,const Cx<T>*dWv,Cx<T>*out){ std::vector<Cx<T>> J(m*m),F(m),Fd(m); evalFJ(u,Wv,dWv,F.data(),J.data(),Fd.data()); for(int i=0;i<m;i++) out[i]=-Fd[i]; return solve(J.data(),out); }
template<class T> static int newton(Cx<T>*u,const Cx<T>*Wv,int its,Q*dfirst,Q*dlast){
  std::vector<Cx<T>> J(m*m),F(m);
  for(int it=0;it<its;it++){ evalFJ(u,Wv,(const Cx<T>*)0,F.data(),J.data(),(Cx<T>*)0); if(!solve(J.data(),F.data())) return 0;
    Q d=nrm(F.data())/scl(u); for(int i=0;i<m;i++) u[i]=u[i]-F[i]; if(it==0)*dfirst=d; *dlast=d; if(d<1e-64Q && it>0) break; }
  return 1;
}
// one RK4+Newton step in type T from state U (dd) ; returns 1 and writes UP if accepted
template<class T> static int step(const CD*U,const CD*Wa0,const CD*dW0,Q s,Q h,CD*UP,Q dmax,Q tol){
  Cx<T> u[64],k1[64],k2[64],k3[64],k4[64],ut[64],upv[64],Wm[6],Wa[6],dW[6];
  for(int i=0;i<m;i++) u[i]=cvt<T>(U[i]); for(int y=0;y<6;y++){ Wa[y]=cvt<T>(Wa0[y]); dW[y]=cvt<T>(dW0[y]); }
  auto WAT=[&](Q t){ for(int y=0;y<6;y++) Wm[y]=Wa[y]+Cx<T>(T(t))*dW[y]; };
  int good=1; T hh=T(h);
  WAT(s); good&=vel(u,Wm,dW,k1);
  for(int i=0;i<m;i++) ut[i]=u[i]+Cx<T>(hh/T(2))*k1[i]; WAT(s+h/2); good&=vel(ut,Wm,dW,k2);
  for(int i=0;i<m;i++) ut[i]=u[i]+Cx<T>(hh/T(2))*k2[i]; good&=vel(ut,Wm,dW,k3);
  for(int i=0;i<m;i++) ut[i]=u[i]+Cx<T>(hh)*k3[i]; WAT(s+h); good&=vel(ut,Wm,dW,k4);
  if(!good) return 0;
  for(int i=0;i<m;i++) upv[i]=u[i]+Cx<T>(hh/T(6))*(k1[i]+Cx<T>(T(2))*k2[i]+Cx<T>(T(2))*k3[i]+k4[i]);
  Q d1,d2; if(!newton(upv,Wm,5,&d1,&d2)) return 0;
  if(!(d1<dmax && (d2<tol || d2<1e-4Q*d1)) || isnanq(d2)) return 0;
  for(int i=0;i<m;i++) UP[i]=up<T>(upv[i]);
  return 1;
}
template<class T> static void oddpoints(const Cx<T>*u,const Cx<T>*Wv){
  const Cx<T>*p=u,*q=u+n+1; Cx<T> c[64];
  for(int k=0;k<3;k++) c[k]=cvt<T>(fixedc[k]); for(int k=3;k<K;k++) c[k]=u[2*n+2+k-3];
  for(int y=0;y<6;y++){
    Cx<T> y0,y1; wpair(Wv,y,&y0,&y1); Cx<T> g[64]; int deg=n;
    for(int i=0;i<=n;i++) g[i]=y1*p[i]-y0*q[i];
    Q mx=0; for(int i=0;i<=n;i++){ Q a=ab2(g[i]); if(a>mx) mx=a; }
    for(int k=0;k<K;k++) if(ys[k]==y){ for(int rep=0;rep<2;rep++){ Cx<T> h[64]; h[deg-1]=g[deg]; for(int i=deg-1;i>=1;i--) h[i-1]=g[i]+c[k]*h[i]; for(int i=0;i<deg;i++) g[i]=h[i]; deg--; } }
    int ninf=0; while(deg>0 && ab2(g[deg])<1e-40Q*mx){ deg--; ninf++; }
    Cx<T> z[64]; for(int i=0;i<deg;i++){ __complex128 w=0.4Q*cexpq((__complex128)(1.0Qi*(0.7Q+2*M_PIq*i/deg)))*(1+0.1Q*i); z[i]=Cx<T>(T(crealq(w)),T(cimagq(w))); }
    for(int it=0;it<600 && deg>0;it++){ Q chg=0;
      for(int i=0;i<deg;i++){ Cx<T> v=g[deg]; for(int j=deg-1;j>=0;j--) v=v*z[i]+g[j]; Cx<T> den=g[deg]; for(int j=0;j<deg;j++) if(j!=i) den=den*(z[i]-z[j]); Cx<T> dz=v/den; z[i]=z[i]-dz; Q a=ab2(dz); if(a>chg) chg=a; }
      if(chg<1e-110Q) break; }
    printf("label %d deg %d inf %d\n",y,deg,ninf);
    for(int i=0;i<deg;i++){ char a[64],b[64]; quadmath_snprintf(a,64,"%.34Qe",toq(z[i].r)); quadmath_snprintf(b,64,"%.34Qe",toq(z[i].i)); printf("%s %s\n",a,b); }
  }
}
static void pr(DD x){ char a[64],b[64]; quadmath_snprintf(a,64,"%.34Qe",x.hi); quadmath_snprintf(b,64,"%.34Qe",x.lo); printf("%s %s",a,b); }
int main(){
  if(scanf("%d %d",&n,&K)!=2) return 1; for(int k=0;k<K;k++) if(scanf("%d",&ys[k])!=1) return 1;
  for(int k=0;k<3;k++) readc(&fixedc[k]); for(int i=0;i<2*n+2;i++) readc(&L[i]);
  m=2*(n+1)+K-3;
  int NV; if(scanf("%d",&NV)!=1) return 1; std::vector<CD> V(6*NV);
  for(int v=0;v<NV;v++) for(int y=0;y<6;y++) readc(&V[v*6+y]);
  int NC; if(scanf("%d",&NC)!=1) return 1;
  Q dmax=1e-4Q, hmin=1e-14Q; int dbg=getenv("DDBG")!=0;
  for(int ci=0;ci<NC;ci++){
    CD u[64],upv[64],Wa[6],dW[6]; for(int i=0;i<m;i++) readc(&u[i]);
    Q df=0,dl=0; int ok=newton<DD>(u,&V[0],30,&df,&dl) && dl<1e-40Q; if(dbg) fprintf(stderr,"init df %g dl %g\n",(double)df,(double)dl);
    long steps=0,ddsteps=0;
    for(int v=0;ok&&v<NV-1;v++){
      for(int y=0;y<6;y++){ Wa[y]=V[v*6+y]; dW[y]=V[(v+1)*6+y]-Wa[y]; }
      Q s=0,h=1;
      while(s<1-1e-30Q && ok){
        if(h>1-s) h=1-s; steps++;
        int good=step<Q>(u,Wa,dW,s,h,upv,dmax,1e-14Q);
        if(!good && h<1e-3Q){ good=step<DD>(u,Wa,dW,s,h,upv,dmax,1e-40Q); if(good) ddsteps++; }
        if(good){ memcpy(u,upv,sizeof(CD)*m); s+=h; h=h*1.6Q; if(h>1) h=1; }
        else { h*=0.5Q; if(h<hmin){ ok=0; fprintf(stderr,"FAIL vertex %d/%d s %g\n",v,NV,(double)s);} }
      }
      if(dbg && v%50==0) fprintf(stderr,"v %d steps %ld dd %ld\n",v,steps,ddsteps);
    }
    if(ok){ Q a,b; newton<DD>(u,&V[(NV-1)*6],8,&a,&b); }
    printf("%d %ld\n",ok,steps);
    for(int i=0;i<m;i++){ char a[64],b[64]; quadmath_snprintf(a,64,"%.34Qe",toq(u[i].r)); quadmath_snprintf(b,64,"%.34Qe",toq(u[i].i)); printf("%s %s\n",a,b); }
    if(ok) oddpoints<DD>(u,&V[(NV-1)*6]);
    fprintf(stderr,"done ok %d steps %ld ddsteps %ld\n",ok,steps,ddsteps);
    fflush(stdout);
  }
  return 0;
}
