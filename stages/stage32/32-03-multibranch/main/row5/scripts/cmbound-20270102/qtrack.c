/* Quad-precision path tracker for the slack-0 cover system of mono.py (System.FJ), 2026-12-31.
   stdin: n K ys[K] fixed(3 complex) L(2n+2 complex) NV vertices(NV x 6 complex values; inf index has W=(1,0))
          NC, then NC start vectors u (m complex each, as re im pairs)
   stdout: per cover: status(1 ok/0 fail) then m complex numbers (re im, %.34Qe) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <quadmath.h>
#include <complex.h>
typedef __float128 R; typedef __complex128 C;
static int n,K,m,ys[64],INF=1; static C fixedc[3],L[64];
static R cab(C z){ R a=crealq(z),b=cimagq(z); return a*a+b*b; }
static void readc(C*z){ char a[128],b[128]; if(scanf("%127s %127s",a,b)!=2){fprintf(stderr,"read\n");exit(1);} __real__ *z=strtoflt128(a,NULL); __imag__ *z=strtoflt128(b,NULL); }
/* W: values for finite y, (1,0) for INF */
static void wpair(const C*Wv,int y,C*y0,C*y1){ if(y==INF){*y0=1;*y1=0;} else {*y0=Wv[y];*y1=1;} }
static void evalFJ(const C*u,const C*Wv,const C*dWv,C*F,C*J,C*Fd){
  const C*p=u,*q=u+n+1; C c[64];
  for(int k=0;k<3;k++) c[k]=fixedc[k]; for(int k=3;k<K;k++) c[k]=u[2*n+2+k-3];
  if(J) memset(J,0,sizeof(C)*m*m);
  for(int k=0;k<K;k++){
    C y0,y1; wpair(Wv,ys[k],&y0,&y1);
    C V[64],D[64],D2[64]; V[0]=1; for(int i=1;i<=n;i++) V[i]=V[i-1]*c[k];
    D[0]=0; for(int i=1;i<=n;i++) D[i]=i*V[i-1]; D2[0]=D2[1]=0; for(int i=2;i<=n;i++) D2[i]=(R)(i*(i-1))*V[i-2];
    C Pv=0,Qv=0,Pd=0,Qd=0,Pdd=0,Qdd=0;
    for(int i=0;i<=n;i++){ Pv+=V[i]*p[i]; Qv+=V[i]*q[i]; Pd+=D[i]*p[i]; Qd+=D[i]*q[i]; Pdd+=D2[i]*p[i]; Qdd+=D2[i]*q[i]; }
    F[k]=y1*Pv-y0*Qv; F[K+k]=y1*Pd-y0*Qd;
    if(J){ for(int i=0;i<=n;i++){ J[k*m+i]=y1*V[i]; J[k*m+n+1+i]=-y0*V[i]; J[(K+k)*m+i]=y1*D[i]; J[(K+k)*m+n+1+i]=-y0*D[i]; }
      if(k>=3){ J[k*m+2*n+2+k-3]=y1*Pd-y0*Qd; J[(K+k)*m+2*n+2+k-3]=y1*Pdd-y0*Qdd; } }
    if(Fd){ C d0,d1; if(ys[k]==INF){d0=0;d1=0;} else {d0=dWv[ys[k]];d1=0;} Fd[k]=d1*Pv-d0*Qv; Fd[K+k]=d1*Pd-d0*Qd; }
  }
  C s=0; for(int i=0;i<2*n+2;i++) s+=u[i]*L[i]; F[2*K]=s-1; if(Fd) Fd[2*K]=0;
  if(J) for(int i=0;i<2*n+2;i++) J[2*K*m+i]=L[i];
}
static int solve(C*A,C*b){ /* in place, A m x m, b m */
  for(int col=0;col<m;col++){
    int piv=col; R best=cab(A[col*m+col]); for(int r=col+1;r<m;r++){ R v=cab(A[r*m+col]); if(v>best){best=v;piv=r;} }
    if(best==0) return 0;
    if(piv!=col){ for(int j=0;j<m;j++){ C t=A[col*m+j]; A[col*m+j]=A[piv*m+j]; A[piv*m+j]=t; } C t=b[col]; b[col]=b[piv]; b[piv]=t; }
    C inv=1/A[col*m+col];
    for(int r=col+1;r<m;r++){ C f=A[r*m+col]*inv; if(f==0) continue; for(int j=col;j<m;j++) A[r*m+j]-=f*A[col*m+j]; b[r]-=f*b[col]; }
  }
  for(int r=m-1;r>=0;r--){ C s=b[r]; for(int j=r+1;j<m;j++) s-=A[r*m+j]*b[j]; b[r]=s/A[r*m+r]; }
  return 1;
}
static R nrm(const C*v,int k){ R s=0; for(int i=0;i<k;i++) s+=cab(v[i]); return sqrtq(s); }
static R scl(const C*u){ R mx=0; for(int i=0;i<m;i++){ R a=cabsq(u[i]); if(a>mx) mx=a; } return 1+mx; }
static C *JJ,*FF,*FD;
static int vel(const C*u,const C*Wv,const C*dWv,C*out){ evalFJ(u,Wv,dWv,FF,JJ,FD); for(int i=0;i<m;i++) out[i]=-FD[i]; return solve(JJ,out); }
static int newton(C*u,const C*Wv,int its,R*dfirst,R*dlast){
  C dx[64];
  for(int it=0;it<its;it++){ evalFJ(u,Wv,NULL,FF,JJ,NULL); for(int i=0;i<m;i++) dx[i]=FF[i]; if(!solve(JJ,dx)) return 0;
    R d=nrm(dx,m)/scl(u); for(int i=0;i<m;i++) u[i]-=dx[i]; if(getenv("QDBG2")){ fprintf(stderr," it %d d %g |F| %g :",it,(double)d,(double)nrm(FF,m)); for(int i=0;i<m;i++) fprintf(stderr," %.0e",(double)cabsq(FF[i])); fprintf(stderr,"\n");} if(it==0)*dfirst=d; *dlast=d; }
  return 1;
}

static void oddpoints(const C*u,const C*Wv){
  const C*p=u,*q=u+n+1; C c[64];
  for(int k=0;k<3;k++) c[k]=fixedc[k]; for(int k=3;k<K;k++) c[k]=u[2*n+2+k-3];
  for(int y=0;y<6;y++){
    C y0,y1; wpair(Wv,y,&y0,&y1); C g[64]; int deg=n;
    for(int i=0;i<=n;i++) g[i]=y1*p[i]-y0*q[i];
    R mx=0; for(int i=0;i<=n;i++){ R a=cabsq(g[i]); if(a>mx) mx=a; }
    for(int k=0;k<K;k++) if(ys[k]==y){ for(int rep=0;rep<2;rep++){ /* divide by (z-c) : g = (z-c) h */
        C h[64]; h[deg-1]=g[deg]; for(int i=deg-1;i>=1;i--) h[i-1]=g[i]+c[k]*h[i]; for(int i=0;i<deg;i++) g[i]=h[i]; deg--; } }
    int ninf=0; while(deg>0 && cabsq(g[deg])<1e-26Q*mx){ deg--; ninf++; }
    C z[64]; for(int i=0;i<deg;i++) z[i]=0.4Q*cexpq((C)_Complex_I*(0.7Q+2*M_PIq*i/deg))*(1+0.1Q*i);
    for(int it=0;it<400 && deg>0;it++){ R chg=0;
      for(int i=0;i<deg;i++){ C v=g[deg]; for(int j=deg-1;j>=0;j--) v=v*z[i]+g[j]; C den=g[deg]; for(int j=0;j<deg;j++) if(j!=i) den*=(z[i]-z[j]); C dz=v/den; z[i]-=dz; R a=cabsq(dz); if(a>chg) chg=a; }
      if(chg<1e-32Q) break; }
    printf("label %d deg %d inf %d\n",y,deg,ninf);
    for(int i=0;i<deg;i++){ char a[64],b[64]; quadmath_snprintf(a,64,"%.34Qe",crealq(z[i])); quadmath_snprintf(b,64,"%.34Qe",cimagq(z[i])); printf("%s %s\n",a,b); }
  }
}
int main(){
  if(scanf("%d %d",&n,&K)!=2) return 1; for(int k=0;k<K;k++) if(scanf("%d",&ys[k])!=1) return 1;
  for(int k=0;k<3;k++) readc(&fixedc[k]); for(int i=0;i<2*n+2;i++) readc(&L[i]);
  m=2*(n+1)+K-3; JJ=malloc(sizeof(C)*m*m); FF=malloc(sizeof(C)*m); FD=malloc(sizeof(C)*m);
  int NV; if(scanf("%d",&NV)!=1) return 1; C*V=malloc(sizeof(C)*6*NV);
  for(int v=0;v<NV;v++) for(int y=0;y<6;y++) readc(&V[v*6+y]);
  int NC; if(scanf("%d",&NC)!=1) return 1;
  R dmax=1e-4Q, hmin=1e-13Q;
  for(int ci=0;ci<NC;ci++){
    C u[64],k1[64],k2[64],k3[64],k4[64],ut[64],up[64],Wa[6],Wm[6],dW[6]; for(int i=0;i<m;i++) readc(&u[i]);
    R df=0,dl=0; int ok=newton(u,V,40,&df,&dl) && dl<1e-18Q; if(getenv("QDBG")) fprintf(stderr,"init df %g dl %g\n",(double)df,(double)dl);
    long steps=0;
    for(int v=0;ok&&v<NV-1;v++){
      for(int y=0;y<6;y++){ Wa[y]=V[v*6+y]; dW[y]=V[(v+1)*6+y]-Wa[y]; }
      R s=0,h=1;
      while(s<1-1e-30Q && ok){
        if(h>1-s) h=1-s; steps++;
        #define WAT(t) for(int y=0;y<6;y++) Wm[y]=Wa[y]+(t)*dW[y]
        int good=1;
        WAT(s); good&=vel(u,Wm,dW,k1);
        for(int i=0;i<m;i++) ut[i]=u[i]+h/2*k1[i]; WAT(s+h/2); good&=vel(ut,Wm,dW,k2);
        for(int i=0;i<m;i++) ut[i]=u[i]+h/2*k2[i]; good&=vel(ut,Wm,dW,k3);
        for(int i=0;i<m;i++) ut[i]=u[i]+h*k3[i]; WAT(s+h); good&=vel(ut,Wm,dW,k4);
        if(good){ for(int i=0;i<m;i++) up[i]=u[i]+h/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]);
          R d1,d2; good=newton(up,Wm,4,&d1,&d2) && d1<dmax && (d2<1e-14Q || d2<1e-4Q*d1) && !isnanq(d2); }
        if(good){ memcpy(u,up,sizeof(C)*m); s+=h; h=h*1.6Q; if(h>1) h=1; }
        else { h*=0.5Q; if(h<hmin){ ok=0; if(getenv("QDBG3")){ C c[64]; for(int k=0;k<3;k++) c[k]=fixedc[k]; for(int k=3;k<K;k++) c[k]=u[2*n+2+k-3]; R md=1e9; int ia=0,ib=0; for(int a=0;a<K;a++) for(int bb=a+1;bb<K;bb++){ R dd=cabsq(c[a]-c[bb]); if(dd<md){md=dd;ia=a;ib=bb;} } R mx=0; for(int a=0;a<K;a++){ if(cabsq(c[a])>mx) mx=cabsq(c[a]); } fprintf(stderr,"FAIL vertex %d/%d s %g mind %g labels %d %d max|c| %g\n",v,NV,(double)s,(double)md,ys[ia],ys[ib],(double)mx);} } }
      }
    }
    printf("%d %ld\n",ok,steps);
    for(int i=0;i<m;i++){ char a[64],b[64]; quadmath_snprintf(a,64,"%.34Qe",crealq(u[i])); quadmath_snprintf(b,64,"%.34Qe",cimagq(u[i])); printf("%s %s\n",a,b); }
    if(ok) oddpoints(u,&V[(NV-1)*6]);
    fflush(stdout);
  }
  return 0;
}
