// Row2 n=p+2 W-W case (ii), m=1, E=2: search degree-2 maps phi over F_{p^2}, phi = M o sq o Mp,
// Mp(z)=(z-c1)/(z-c2), M(w)=(y0 + yinf*lam*w)/(1+lam*w) (critical values y0,yinf in Bbar).
// Conditions: some bstar in Bbar, N in V4: phi(bstar)=N(bstar), bstar not critical, critical values != N(bstar);
// at >=4 of the other 5 Bbar points x: x not critical, phi(x) in Bbar with the same label.
#include <stdio.h>
#include <stdlib.h>
static int p; static int q;
typedef struct {int a,b;} F; // a + b*j, j^2 = nr (non-residue) ; INF flagged by a=-1
static int nr;
static F mk(int a,int b){F x={((a%p)+p)%p,((b%p)+p)%p};return x;}
static F add(F x,F y){return mk(x.a+y.a,x.b+y.b);}
static F sub(F x,F y){return mk(x.a-y.a,x.b-y.b);}
static F mul(F x,F y){return mk((long)x.a*y.a%p+(long)nr*((long)x.b*y.b%p),(long)x.a*y.b+(long)x.b*y.a);}
static long pw(long b,long e){long r=1;b%=p;while(e){if(e&1)r=r*b%p;b=b*b%p;e>>=1;}return r;}
static F inv(F x){ long n=((long)x.a*x.a - (long)nr*x.b%p*x.b)%p; n=(n+p)%p; long ni=pw(n,p-2); return mk(x.a*ni%p, (p-x.b)%p*ni%p);}
static int isz(F x){return x.a==0&&x.b==0;}
static int eq(F x,F y){return x.a==y.a&&x.b==y.b;}
static F INFv={-1,-1};
static int isinf(F x){return x.a==-1;}
static int same(F x,F y){ if(isinf(x)||isinf(y)) return isinf(x)&&isinf(y); return eq(x,y);}
F Bv[6]; int lab[6];
static int idxB(F x){for(int k=0;k<6;k++) if(same(x,Bv[k])) return k; return -1;}
static F sq(F x){ if(isinf(x)) return INFv; return mul(x,x);}
static F mp(F z,F c1,F c2){ // (z-c1)/(z-c2), c's may be INF
  if(isinf(z)){ if(isinf(c1)) return INFv; /* (inf-c1)/(inf-c2)=1 */ if(isinf(c2)) return INFv; return mk(1,0);}
  F num= isinf(c1)? mk(1,0): sub(z,c1);
  F den= isinf(c2)? mk(1,0): sub(z,c2);
  if(isz(den)) return INFv; return mul(num,inv(den));
}
static F Mm(F w,F y0,F yi,F lam){ // (y0 + yi*lam*w)/(1+lam*w); y0,yi may be INF
  if(isinf(w)){ return yi; }
  F lw=mul(lam,w);
  F den=add(mk(1,0),lw);
  if(isinf(y0)&&isinf(yi)) return INFv; // not used
  if(isinf(y0)){ // M(0)=inf: M(w) = (1 + yi*lam*w)/(lam*w)  (scaled form)
     if(isz(lw)) return INFv; return mul(add(mk(1,0),mul(yi,lw)),inv(lw));}
  if(isinf(yi)){ // M(inf)=inf: M(w)= y0 + lam*w
     return add(y0,lw);}
  if(isz(den)) return INFv; return mul(add(y0,mul(yi,lw)),inv(den));
}
static F V4(F x,int k){
  if(k==0) return x;
  if(k==1) return isinf(x)?INFv:mk(-x.a,-x.b);
  if(isinf(x)) return mk(0,0); if(isz(x)) return INFv;
  F y=inv(x); if(k==2) return y; return mk(-y.a,-y.b);
}
int main(int argc,char**argv){
  p=atoi(argv[1]);
  for(nr=2;nr<p;nr++) if(pw(nr,(p-1)/2)==p-1) break;
  // sqrt(-1) in F_{p^2}
  F I; int found=0;
  for(int a=0;a<p&&!found;a++) for(int b=0;b<p&&!found;b++){F x=mk(a,b); F s=mul(x,x); if(s.a==p-1&&s.b==0){I=x;found=1;}}
  Bv[0]=mk(0,0);Bv[1]=INFv;Bv[2]=mk(1,0);Bv[3]=mk(-1,0);Bv[4]=I;Bv[5]=mk(-I.a,-I.b);
  int L[6]={0,0,1,1,2,2}; for(int k=0;k<6;k++) lab[k]=L[k];
  q=p*p; F *all=malloc(sizeof(F)*(q+1)); int na=0;
  for(int a=0;a<p;a++) for(int b=0;b<p;b++) all[na++]=mk(a,b); all[na++]=INFv;
  long cnt=0, hits=0;
  for(int i=0;i<na;i++) for(int j=0;j<na;j++){ if(i==j) continue; F c1=all[i],c2=all[j];
    for(int y0=0;y0<6;y0++) for(int yi=0;yi<6;yi++){ if(y0==yi) continue;
      if(y0==1&&yi==1) continue;
      for(int l=0;l<na-1;l++){ F lam=all[l]; if(isz(lam)) continue; cnt++;
        F img[6]; int crit[6];
        for(int k=0;k<6;k++){ crit[k]= same(Bv[k],c1)||same(Bv[k],c2); img[k]=Mm(sq(mp(Bv[k],c1,c2)),Bv[y0],Bv[yi],lam);}
        for(int bs=0;bs<6;bs++){ if(crit[bs]) continue;
          for(int k4=0;k4<4;k4++){ F Nb=V4(Bv[bs],k4); if(!same(img[bs],Nb)) continue;
            if(same(Bv[y0],Nb)||same(Bv[yi],Nb)) continue;
            int good=0; for(int x=0;x<6;x++){ if(x==bs) continue; if(crit[x]) continue; int t=idxB(img[x]); if(t>=0&&lab[t]==lab[x]) good++; }
            if(good>=4){ hits++; if(hits<=5){ printf("hit bs=%d N=%d c1=(%d,%d) c2=(%d,%d) y0=%d yi=%d lam=(%d,%d) imgs:",bs,k4,c1.a,c1.b,c2.a,c2.b,y0,yi,lam.a,lam.b); for(int x=0;x<6;x++) printf(" %d",idxB(img[x])); printf("\n");} }
          }}
      }}
  }
  printf("p=%d maps tried %ld hits %ld\n",p,cnt,hits);
}
