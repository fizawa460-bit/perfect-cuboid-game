/* quad-precision monodromy of f=P/Q along the fixed loops of monodromy.py (same W0, R, FIN, loop_path).
   stdin: n, p[0..n], q[0..n] (re im strings), W0 (re im), R, then 5 finite values v (re im)
   stdout: for each of the 5 loops, the permutation sigma (root k at start -> index of its end root) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <quadmath.h>
#include <complex.h>
typedef __float128 R; typedef __complex128 C;
static int n; static C p[32],q[32];
static R ab(C z){ return cabsq(z); }
static void rd(C*z){ char a[80],b[80]; if(scanf("%79s %79s",a,b)!=2) exit(1); __real__ *z=strtoflt128(a,NULL); __imag__ *z=strtoflt128(b,NULL); }
static void poly(C w,C*c){ for(int i=0;i<=n;i++) c[i]=p[i]-w*q[i]; }
static C ev(const C*c,C z,C*d){ C v=c[n],dv=0; for(int i=n-1;i>=0;i--){ dv=dv*z+v; v=v*z+c[i]; } *d=dv; return v; }
static int aberth(const C*c,C*z,int deg){ for(int it=0;it<20000;it++){ R ch=0; for(int i=0;i<deg;i++){ C d; C v=ev(c,z[i],&d); C r=v/d; C s=0; for(int j=0;j<deg;j++) if(j!=i) s+=1/(z[i]-z[j]); C dz=r/(1-r*s); z[i]-=dz; if(ab(dz)/(1+ab(z[i]))>ch) ch=ab(dz)/(1+ab(z[i]));} if(ch<1e-17Q) return 1; if(getenv("QDBG")&&it%2000==0) fprintf(stderr,"it %d ch %g\n",it,(double)ch); } if(getenv("QDBG")) fprintf(stderr,"aberth ch %g\n",(double)0); return 0; }
/* move roots from w0 to w1: Newton from previous positions, accept if each root converges, all distinct, and moves < 0.3*min sep */
static int stepto(C w0,C w1,C*z,int depth){
  C c[32]; poly(w1,c); C zn[32];
  for(int i=0;i<n;i++){ C x=z[i]; for(int it=0;it<60;it++){ C d; C v=ev(c,x,&d); C dx=v/d; x-=dx; if(ab(dx)<1e-30Q*(1+ab(x))) break; } zn[i]=x; }
  int ok=1;
  for(int i=0;i<n&&ok;i++){
    if(isnanq(crealq(zn[i]))){ ok=0; break; }
    R s0=1e30Q,s1=1e30Q; for(int j=0;j<n;j++) if(j!=i){ R a=ab(z[i]-z[j]); if(a<s0) s0=a; R b=ab(zn[i]-zn[j]); if(b<s1) s1=b; }
    if(s1<1e-29Q*(1+ab(zn[i]))) ok=0;
    else if(ab(zn[i]-z[i])>0.25Q*(s0<s1?s0:s1)) ok=0;
  }
  if(ok){ memcpy(z,zn,sizeof(C)*n); return 1; }
  if(depth>60) return 0;
  C wm=(w0+w1)/2; return stepto(w0,wm,z,depth+1) && stepto(wm,w1,z,depth+1);
}
int main(){
  if(scanf("%d",&n)!=1) return 1; for(int i=0;i<=n;i++) rd(&p[i]); for(int i=0;i<=n;i++) rd(&q[i]);
  C W0; rd(&W0); char t[80]; if(scanf("%79s",t)!=1) return 1; R Rr=strtoflt128(t,NULL); C V[5]; for(int k=0;k<5;k++) rd(&V[k]);
  /* degree drop? require |p[n]-w q[n]| not tiny along paths (root at infinity). handled as failure */
  C c[32]; poly(W0,c); C z0[32]; for(int i=0;i<n;i++) rd(&z0[i]);
  if(!aberth(c,z0,n)){ printf("FAIL aberth\n"); return 0; }
  for(int k=0;k<5;k++){
    C v=V[k]; C dir=(W0-v)/cabsq(W0-v); C e=v+Rr*dir; int M=60;
    C z[32]; memcpy(z,z0,sizeof(C)*n); int ok=1; C wprev=W0;
    C pts[4*60*2+200]; int np=0;
    for(int i=1;i<M;i++) pts[np++]=W0+(e-W0)*((R)i/(M-1));
    R a0=atan2q(cimagq(dir),crealq(dir));
    for(int i=1;i<4*M;i++) pts[np++]=v+Rr*cexpq((C)_Complex_I*(a0+2*M_PIq*i/(4*M-1)));
    for(int i=M-2;i>=0;i--) pts[np++]=W0+(e-W0)*((R)i/(M-1));
    for(int i=0;i<np&&ok;i++){ ok=stepto(wprev,pts[i],z,0); wprev=pts[i]; }
    if(!ok){ printf("FAIL loop %d\n",k); return 0; }
    for(int i=0;i<n;i++){ int best=-1; R bd=1e30Q; for(int j=0;j<n;j++){ R d=ab(z[i]-z0[j]); if(d<bd){bd=d;best=j;} } printf("%d ",best); }
    printf("\n");
  }
  return 0;
}
