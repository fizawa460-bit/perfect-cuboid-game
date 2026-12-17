#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll L;
static inline ll md(ll x){x%=L; return x<0?x+L:x;}
static ll pw(ll b,ll e){ll r=1;b=md(b);while(e){if(e&1)r=r*b%L;b=b*b%L;e>>=1;}return r;}
static ll inv(ll a){return pw(a,L-2);}
static int deg(const ll*a,int d){while(d>=0&&a[d]==0)d--;return d;}
static int pmul(const ll*a,int da,const ll*b,int db,ll*c){for(int i=0;i<=da+db;i++)c[i]=0;for(int i=0;i<=da;i++)if(a[i])for(int j=0;j<=db;j++)c[i+j]=(c[i+j]+a[i]*b[j])%L;return da+db;}
static int prem(ll*a,int da,const ll*b,int db){ll iv=(b[db]==1)?1:inv(b[db]);
  for(int i=da;i>=db;i--){ll c=a[i]*iv%L;if(c){for(int j=0;j<=db;j++)a[i-db+j]=md(a[i-db+j]-c*b[j]);}}
  return deg(a,db-1);}
static int gcddeg(const ll*x,int dx,const ll*y,int dy){ll a[64],b[64],t[64];int da=deg(x,dx),db=deg(y,dy);
  memcpy(a,x,sizeof(ll)*(dx+1));memcpy(b,y,sizeof(ll)*(dy+1));
  if(db<0)return da; while(1){int dr=prem(a,da,b,db); if(dr<0)return db;
    memcpy(t,b,sizeof(ll)*(db+1)); memcpy(b,a,sizeof(ll)*(dr+1)); memcpy(a,t,sizeof(ll)*(db+1)); da=db; db=dr;}}
static ll ev(const ll*a,int d,ll x){ll r=0;for(int i=d;i>=0;i--)r=(r*x+a[i])%L;return r;}
static void wr(const ll*N,const ll*D,int k,ll*W){ // W = N D + 4y(N'D - N D'), deg N<=k
  ll Np[16],Dp[16],T1[32],T2[32]; for(int i=0;i<k;i++){Np[i]=N[i+1]*(i+1)%L;Dp[i]=D[i+1]*(i+1)%L;}
  pmul(N,k,D,k,W); pmul(Np,k-1,D,k,T1); pmul(N,k,Dp,k-1,T2);
  for(int i=0;i<=2*k-1;i++){ll c=md(T1[i]-T2[i])*4%L; W[i+1]=(W[i+1]+c)%L;}}
static void sdiv(const ll*W,int dw,ll r,ll*S){ll c=W[dw]; S[dw-1]=c; for(int i=dw-1;i>=1;i--){c=(W[i]+c*r)%L; S[i-1]=c;}}
int main(int argc,char**argv){L=atoll(argv[1]);const int k=3; ll rmin=argc>2?atoll(argv[2]):1, rmax=argc>3?atoll(argv[3]):L-1;
  ll cnt=0; ll D[8],Dp[8],Nb[8],E[8],N[8],W0[20],W1[20],S0[20],S1[20],S[20],Sp[20],P[64],Pj[5][64],tmp[64],tmp2[64],Nbp[5][40],Ep[5][40];
  for(ll r=rmin;r<=rmax;r++){
    ll rpw[16]; rpw[0]=1; for(int i=1;i<16;i++) rpw[i]=rpw[i-1]*r%L;
    ll ir=inv(r); ll fr[4]; int nf=0; for(ll z=1;z<L;z++) if(pw(z,4)==ir) fr[nf++]=z; if(!nf) continue;
    E[0]=rpw[2]; E[1]=md(-2*r); E[2]=1; E[3]=0;
    // powers of E
    Ep[0][0]=1; for(int j=1;j<=4;j++) pmul(Ep[j-1],2*(j-1),E,2,Ep[j]);
    for(ll idx=0;idx<L*L*L;idx++){ ll q=idx; for(int i=0;i<k;i++){D[i]=q%L;q/=L;} D[k]=1;
      if(D[0]==0) continue; ll Dr=ev(D,k,r); if(!Dr) continue;
      for(int i=0;i<k;i++)Dp[i]=D[i+1]*(i+1)%L; ll Dpr=ev(Dp,k-1,r);
      ll D2[16],D4[32]; pmul(D,k,D,k,D2); pmul(D2,2*k,D2,2*k,D4);
      ll i4rD=inv(4*r%L*Dr%L);
      for(int f=0;f<nf;f++){ ll v=fr[f]*Dr%L;
        ll u=md(4*r%L*v%L*Dpr - v*Dr)*i4rD%L;
        // Nb: a2=0
        Nb[3]=1; Nb[2]=0; Nb[1]=md(u-3*rpw[2]); Nb[0]=md(v-rpw[3]-Nb[1]*r);
        wr(Nb,D,k,W0); { ll Ez[8]={E[0],E[1],E[2],0}; wr(Ez,D,k,W1);} // W1 linear part (E deg 2 padded to deg 3)
        if(ev(W0,6,r)||ev(W1,6,r)){fprintf(stderr,"bugW\n");return 1;}
        sdiv(W0,6,r,S0); sdiv(W1,6,r,S1); // S1 has S1[5]=0
        // powers of Nb
        Nbp[0][0]=1; for(int j=1;j<=4;j++) pmul(Nbp[j-1],3*(j-1),Nb,3,Nbp[j]);
        static const int bin[5]={1,4,6,4,1};
        for(int j=0;j<=4;j++){ pmul(Nbp[4-j],3*(4-j),Ep[j],2*j,tmp); int dt=3*(4-j)+2*j; 
          for(int i=0;i<=13;i++)Pj[j][i]=0; for(int i=0;i<=dt;i++) Pj[j][i+1]=tmp[i]*bin[j]%L; }
        for(int i=0;i<=12;i++) Pj[0][i]=(Pj[0][i]+D4[i])%L;
        for(ll a2=0;a2<L;a2++){
          for(int i=0;i<=5;i++) S[i]=(S0[i]+a2*S1[i])%L;
          for(int i=0;i<=13;i++){ ll c=Pj[4][i]; for(int j=3;j>=0;j--) c=(c*a2+Pj[j][i])%L; P[i]=c; }
          if(prem(P,13,S,5)>=0) continue;
          for(int i=0;i<=3;i++) N[i]=(Nb[i]+a2*E[i])%L;
          if(N[0]==0) continue;
          if(ev(S,5,r)==0) continue;
          if(gcddeg(N,k,D,k)>0) continue;
          for(int i=0;i<5;i++)Sp[i]=S[i+1]*(i+1)%L; if(gcddeg(S,5,Sp,4)>0) continue;
          cnt++; printf("SOL r=%lld N=%lld %lld %lld D=%lld %lld %lld\n",r,N[0],N[1],N[2],D[0],D[1],D[2]);
        }}}}
  printf("TOTAL %lld %lld %lld %lld\n",L,rmin,rmax,cnt); return 0;}
