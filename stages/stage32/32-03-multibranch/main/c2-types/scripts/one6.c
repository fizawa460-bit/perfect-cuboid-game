// Count F_l-rational degree-6 covers P^1->P^1 with ramification type t over B={0,inf,1,-1,i,-i}
// (t = number of double points over each point; all indices <= 2), for types with two points of k=3.
// usage: ./mir6 ell iota k0 kinf k1 km1 ki kmi     (iota^2 = -1 mod ell)
// Output: N = sum over F_l-rational covers (weighted 1/|Aut_F|), i.e. Frobenius-fixed points of the layer.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static ll L;
static ll md(ll a){ a%=L; if(a<0)a+=L; return a; }
static ll pw(ll a, ll e){ ll r=1; a=md(a); while(e){ if(e&1) r=r*a%L; a=a*a%L; e>>=1;} return r; }
static ll iv(ll a){ return pw(a,L-2); }
// polys as arrays of coeffs low->high, degree tracked
static int deg(ll *a,int n){ for(int d=n;d>=0;d--) if(a[d]) return d; return -1; }
static int pgcd(ll *a,int da, ll *b,int db, ll *g){ // returns degree of gcd, g monic
  ll A[16],B[16]; memcpy(A,a,sizeof(ll)*(da+1)); memcpy(B,b,sizeof(ll)*(db+1));
  da=deg(A,da); db=deg(B,db);
  while(db>=0){ // A mod B
    ll inv=iv(B[db]);
    while(da>=db && da>=0){ ll q=A[da]*inv%L; for(int k=0;k<=db;k++) A[da-db+k]=md(A[da-db+k]-q*B[k]); da=deg(A,da); }
    // swap
    ll T[16]; int dt=da; memcpy(T,A,sizeof(ll)*(da+1>0?da+1:1)); memcpy(A,B,sizeof(ll)*(db+1)); da=db; memcpy(B,T,sizeof(ll)*(dt+1>0?dt+1:1)); db=dt;
  }
  if(da<0) return -1;
  ll inv=iv(A[da]); for(int k=0;k<=da;k++) g[k]=A[k]*inv%L; return da;
}
// structure of binary sextic form F (coeffs F[0..6] = coeff of x^k y^(6-k)): returns number of double roots, or -1 if bad (root mult>=3 or zero form)
static int dbl(ll *F){
  int d=deg(F,6); if(d<0) return -1; int minf=6-d; if(minf>=3) return -1;
  int nd=(minf==2);
  if(d<=0) return nd;
  ll Fp[7]; for(int k=1;k<=d;k++) Fp[k-1]=F[k]*k%L;
  ll g[8]; int dg=pgcd(F,d,Fp,d-1,g);
  if(dg<=0) return nd;
  ll gp[8]; for(int k=1;k<=dg;k++) gp[k-1]=g[k]*k%L;
  ll h[8]; int dh=pgcd(g,dg,gp,dg-1,h);
  if(dh>0) return -1; // triple root
  return nd+dg;
}
// resultant check of binary cubics S,T: nonzero iff no common root (incl. infinity). Use Sylvester 6x6 det.
static ll det(ll M[6][6]){ ll A[6][6]; memcpy(A,M,sizeof(A)); ll r=1; for(int c=0;c<6;c++){ int p=-1; for(int i=c;i<6;i++) if(A[i][c]){p=i;break;} if(p<0) return 0; if(p!=c){ for(int j=0;j<6;j++){ll t=A[c][j];A[c][j]=A[p][j];A[p][j]=t;} r=md(-r);} r=r*A[c][c]%L; ll inv=iv(A[c][c]); for(int i=c+1;i<6;i++){ ll f=A[i][c]*inv%L; for(int j=c;j<6;j++) A[i][j]=md(A[i][j]-f*A[c][j]); } } return r; }
static int coprime(ll *S, ll *T){ ll M[6][6]; memset(M,0,sizeof(M)); for(int r=0;r<3;r++) for(int k=0;k<4;k++){ M[r][r+k]=S[3-k]; M[r+3][r+k]=T[3-k]; } return det(M)!=0; }
int main(int argc,char**argv){
  L=atoll(argv[1]); ll io=atoll(argv[2]); int k[6]; for(int r=0;r<6;r++) k[r]=atoi(argv[3+r]);
  // target points as (num,den) projective: 0, inf, 1, -1, i, -i
  ll P[6][2]={{0,1},{1,0},{1,1},{md(-1),1},{md(io),1},{md(-io),1}};
  int a=-1; for(int r=0;r<6;r++) if(k[r]==3){ a=r; break; }
  if(a<0){ printf("need a k=3 point\n"); return 1; }
  ll val[6]; int isinf[6]={0};
  for(int r=0;r<6;r++){ if(r==a){isinf[r]=1; continue;}
    if(P[a][1]==0){ if(P[r][1]==0){isinf[r]=1;} else val[r]=P[r][0]; }
    else { if(P[r][1]==0){ val[r]=0; } else { ll d=md(P[r][0]-P[a][0]); val[r]=iv(d); } } }
  // S reps
  ll SR[3][4]; ll stab[3]={6,2,3};
  // (a) x y (x-y): coeffs of x^k y^(3-k): x^2 y - x y^2 -> [0, -1, 1, 0]
  ll s0[4]={0,md(-1),1,0}; memcpy(SR[0],s0,sizeof(s0));
  ll nu=2; while(pw(nu,(L-1)/2)==1) nu++;
  // (b) y (x^2 - nu y^2): x^2 y - nu y^3 -> [ -nu, 0, 1, 0]
  ll s1[4]={md(-nu),0,1,0}; memcpy(SR[1],s1,sizeof(s1));
  // (c) irreducible monic cubic x^3 + p x + q  (y-homog): find one
  int found=0; for(ll p=0;p<L && !found;p++) for(ll q=1;q<L && !found;q++){ int root=0; for(ll x=0;x<L;x++) if(md(x*x%L*x+p*x+q)==0){root=1;break;} if(!root){ SR[2][0]=q; SR[2][1]=p; SR[2][2]=0; SR[2][3]=1; found=1; } }
  double total=0; long cnts[3]={0,0,0};
  for(int si=0;si<3;si++){
    ll *S=SR[si]; ll S2[7]={0}; for(int i=0;i<4;i++) for(int j=0;j<4;j++) S2[i+j]=md(S2[i+j]+S[i]*S[j]);
    long cnt=0; ll N[7];
    // order points: check cheapest first
    for(N[0]=0;N[0]<L;N[0]++) for(N[1]=0;N[1]<L;N[1]++) for(N[2]=0;N[2]<L;N[2]++) for(N[3]=0;N[3]<L;N[3]++)
    for(N[4]=0;N[4]<L;N[4]++) for(N[5]=0;N[5]<L;N[5]++) for(N[6]=0;N[6]<L;N[6]++){
      int ok=1;
      for(int r=0;r<6 && ok;r++){ if(r==a) continue;
        ll F[7]; for(int m=0;m<7;m++) F[m]=md(N[m]-val[r]*S2[m]);
        if(dbl(F)!=k[r]) ok=0; }
      if(!ok) continue;
      // coprime N,S: N must not vanish at roots of S -> resultant via checking F for some r with k=0? use gcd test
      { ll A[7]; for(int m=0;m<7;m++) A[m]=N[m]; ll Sx[4]; for(int m=0;m<4;m++) Sx[m]=S[m];
        int dA=deg(A,6), dS=deg(Sx,3); int infA=(dA<6), infS=(dS<3);
        if(infA&&infS) continue;
        ll g[8]; int dg=(dA>=0&&dS>=0)?pgcd(A,dA,Sx,dS,g):-1; if(dg>0) continue; }
      cnt++;
    }
    cnts[si]=cnt; total += (double)cnt/stab[si];
  }
  printf("ell=%lld iota=%lld t=(%d,%d,%d,%d,%d,%d) N=%.4f  [%ld %ld %ld]\n",L,io,k[0],k[1],k[2],k[3],k[4],k[5],total,cnts[0],cnts[1],cnts[2]);
  return 0;
}
