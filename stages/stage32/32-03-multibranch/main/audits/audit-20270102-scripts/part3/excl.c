// Independent re-check of the progression exclusion (#2008 step 4) with rectangular interval arithmetic
// and directed rounding (fesetround). Input (stdin): m, ncovers, then per cover: n=2m+4 lines "re im rad".
#include <stdio.h>
#include <stdlib.h>
#include <fenv.h>
#include <math.h>
#pragma STDC FENV_ACCESS ON
typedef struct { double lo, hi; } I;
typedef struct { I re, im; } Z;
static double dn_add(double a,double b){ fesetround(FE_DOWNWARD); volatile double r=a+b; fesetround(FE_TONEAREST); return r; }
static double up_add(double a,double b){ fesetround(FE_UPWARD); volatile double r=a+b; fesetround(FE_TONEAREST); return r; }
static double dn_mul(double a,double b){ fesetround(FE_DOWNWARD); volatile double r=a*b; fesetround(FE_TONEAREST); return r; }
static double up_mul(double a,double b){ fesetround(FE_UPWARD); volatile double r=a*b; fesetround(FE_TONEAREST); return r; }
static double dn_div(double a,double b){ fesetround(FE_DOWNWARD); volatile double r=a/b; fesetround(FE_TONEAREST); return r; }
static double up_div(double a,double b){ fesetround(FE_UPWARD); volatile double r=a/b; fesetround(FE_TONEAREST); return r; }
static I iadd(I a,I b){ I r={dn_add(a.lo,b.lo),up_add(a.hi,b.hi)}; return r; }
static I ineg(I a){ I r={-a.hi,-a.lo}; return r; }
static I isub(I a,I b){ return iadd(a,ineg(b)); }
static I imul(I a,I b){ double p[4]={dn_mul(a.lo,b.lo),dn_mul(a.lo,b.hi),dn_mul(a.hi,b.lo),dn_mul(a.hi,b.hi)};
  double q[4]={up_mul(a.lo,b.lo),up_mul(a.lo,b.hi),up_mul(a.hi,b.lo),up_mul(a.hi,b.hi)};
  I r={p[0],q[0]}; for(int i=1;i<4;i++){ if(p[i]<r.lo) r.lo=p[i]; if(q[i]>r.hi) r.hi=q[i]; } return r; }
static I isq(I a){ I r; if(a.lo>=0){ r.lo=dn_mul(a.lo,a.lo); r.hi=up_mul(a.hi,a.hi);} else if(a.hi<=0){ r.lo=dn_mul(a.hi,a.hi); r.hi=up_mul(a.lo,a.lo);} else { r.lo=0; double x=up_mul(a.lo,a.lo),y=up_mul(a.hi,a.hi); r.hi=x>y?x:y; } return r; }
static int BAD=0;
static I idiv(I a,I b){ if(b.lo<=0 && b.hi>=0){ BAD=1; I r={-INFINITY,INFINITY}; return r; }
  double p[4]={dn_div(a.lo,b.lo),dn_div(a.lo,b.hi),dn_div(a.hi,b.lo),dn_div(a.hi,b.hi)};
  double q[4]={up_div(a.lo,b.lo),up_div(a.lo,b.hi),up_div(a.hi,b.lo),up_div(a.hi,b.hi)};
  I r={p[0],q[0]}; for(int i=1;i<4;i++){ if(p[i]<r.lo) r.lo=p[i]; if(q[i]>r.hi) r.hi=q[i]; } return r; }
static Z zadd(Z a,Z b){ Z r={iadd(a.re,b.re),iadd(a.im,b.im)}; return r; }
static Z zsub(Z a,Z b){ Z r={isub(a.re,b.re),isub(a.im,b.im)}; return r; }
static Z zmul(Z a,Z b){ Z r={isub(imul(a.re,b.re),imul(a.im,b.im)), iadd(imul(a.re,b.im),imul(a.im,b.re))}; return r; }
static Z zdiv(Z a,Z b){ I n=iadd(isq(b.re),isq(b.im)); Z cb={b.re,ineg(b.im)}; Z t=zmul(a,cb); Z r={idiv(t.re,n),idiv(t.im,n)}; return r; }
static Z zc(double re,double im){ Z r={{re,re},{im,im}}; return r; }
static int meet(Z a,Z b){ return !(a.re.hi<b.re.lo||b.re.hi<a.re.lo||a.im.hi<b.im.lo||b.im.hi<a.im.lo); }
int main(){
  int m,nc; if(scanf("%d %d",&m,&nc)!=2) return 1; int n=2*m+4; long long tot=0,notexcl=0,wide=0; double maxw=0;
  for(int cv=0;cv<nc;cv++){
    Z P[16];
    for(int i=0;i<n;i++){ double a,b,r; if(scanf("%lf %lf %lf",&a,&b,&r)!=3) return 1; r=r*(1+1e-12)+1e-300;
      P[i].re.lo=dn_add(a,-r); P[i].re.hi=up_add(a,r); P[i].im.lo=dn_add(b,-r); P[i].im.hi=up_add(b,r); }
    for(int a=0;a<n;a++) for(int b=0;b<n;b++) for(int c=b+1;c<n;c++){ if(b==a||c==a) continue;
      Z za=P[a],zb=P[b],zc_=P[c]; Z two=zc(2,0);
      Z al=zdiv(zmul(two,zsub(zadd(zb,zc_),zmul(two,za))),zsub(zb,zc_));
      Z be=zsub(zmul(two,zsub(zb,za)),zmul(al,zb));
      Z Y[16]; int nr=0;
      for(int i=0;i<n;i++){ if(i==a||i==b||i==c) continue; Y[nr++]=zdiv(zadd(zmul(al,P[i]),be),zsub(P[i],za)); }
      for(int j=0;j<nr;j++){ tot++;
        Z c1=Y[j], d0=zc(2,0), d1=c1; int excluded=0;
        for(int k=2;k<=4*m+1;k++){ Z d2=zsub(zmul(c1,d1),d0); d0=d1; d1=d2;
          if(k%2==1){ double w=d1.re.hi-d1.re.lo; if(w>maxw) maxw=w;
            int any=0; for(int i=0;i<nr;i++){ if(i==j) continue; if(meet(d1,Y[i])){any=1;break;} }
            if(!any){ excluded=1; break; } } }
        if(!excluded) notexcl++; } }
  }
  printf("combinations %lld  not excluded %lld  division-by-interval-containing-0 %d  max prediction width %.3g\n",tot,notexcl,BAD,maxw);
  return 0; }
