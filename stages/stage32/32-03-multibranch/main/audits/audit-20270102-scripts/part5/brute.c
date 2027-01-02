// Audit: independent numeric brute force of the gap lemma (not rigorous; checks the conclusion by a different enumeration).
// For every leg (ordered or unordered triple of simple points -> inf,2,-2) build O by solving z^4 - w z^2 + 1 = 0,
// and for every orbit among the first five and every ordered triple (u,v,w) of distinct O points take the Mobius
// b: x->u, -x->v, 1/x->w. Keep b if b is an involution and |{t in O : b(t) in O}| >= |O|-4 (numeric, chordal tol).
// Count distinct such b per leg and classify them: V4 / N(V4)\V4 (octahedral involutions) / other.
#include <stdio.h>
#include <stdlib.h>
#include <complex.h>
#include <math.h>
#include <string.h>
typedef double complex cx;
static double chd(cx a,cx b){ if(!isfinite(creal(a))||!isfinite(cimag(a))) return 2/sqrt(1+cabs(b)*cabs(b));
  return 2*cabs(a-b)/sqrt((1+cabs(a)*cabs(a))*(1+cabs(b)*cabs(b)));}
typedef struct{cx a,b,c,d;} Mb;
static cx ap(Mb M,cx z){ return (M.a*z+M.b)/(M.c*z+M.d); }
static Mb to01inf(cx p,cx q,cx r){ // sends p->0, q->inf, r->1
  Mb M={ (r-q), -p*(r-q), (r-p), -q*(r-p)}; return M; }
static Mb invm(Mb M){ Mb R={M.d,-M.b,-M.c,M.a}; return R; }
static Mb comp(Mb A,Mb B){ Mb R={A.a*B.a+A.b*B.c, A.a*B.b+A.b*B.d, A.c*B.a+A.d*B.c, A.c*B.b+A.d*B.d}; return R; }
int main(int argc,char**argv){
  int m=atoi(argv[1]); int unord=atoi(argv[2]); const char*fn=argv[3]; double tol=1e-7;
  int N=2*m+4, NO=4*(2*m+1);
  FILE*f=fopen(fn,"rb"); fseek(f,0,SEEK_END); long sz=ftell(f); fseek(f,0,SEEK_SET); int ncov=sz/(N*3*8);
  double*buf=malloc(sz); if(fread(buf,1,sz,f)!=(size_t)sz) return 1; fclose(f);
  // octahedral involutions: V4: -z, 1/z, -1/z ; others: 6 rotations by pi about edge axes
  // build all 24 rotations from generators and keep those of order 2
  Mb rots[64]; int nr=0; Mb gI={I,0,0,1}, gR={1,1,-1,1}; rots[nr++]=(Mb){1,0,0,1};
  for(int it=0;it<6;it++){ int n0=nr; for(int i=0;i<n0;i++){ Mb c2[2]={comp(gI,rots[i]),comp(gR,rots[i])};
      for(int s=0;s<2;s++){ int dup=0; for(int j=0;j<nr;j++){ int eq=1; cx tz[3]={0.3+0.1*I,-0.7+0.2*I,1.3-0.4*I};
          for(int k=0;k<3;k++) if(chd(ap(c2[s],tz[k]),ap(rots[j],tz[k]))>1e-9) eq=0; if(eq){dup=1;break;} } if(!dup) rots[nr++]=c2[s]; } } }
  int ninv=0; Mb invs[16]; int isV4[16];
  for(int i=0;i<nr;i++){ Mb M2=comp(rots[i],rots[i]); cx tz=0.3+0.1*I; cx id=1; int eq=chd(ap(M2,tz),tz)<1e-9 && chd(ap(rots[i],tz),tz)>1e-6;
    if(eq){ invs[ninv]=rots[i]; cx a=ap(rots[i],tz); isV4[ninv]=(chd(a,-tz)<1e-9||chd(a,1/tz)<1e-9||chd(a,-1/tz)<1e-9); ninv++; } (void)id; }
  fprintf(stderr,"rotations %d involutions %d\n",nr,ninv);
  long long legs=0,nV4=0,nN=0,nX=0,legsN=0,legsX=0; cx O[64];
  for(int cv=0;cv<ncov;cv++){ cx S[32]; for(int i=0;i<N;i++) S[i]=buf[(cv*N+i)*3]+I*buf[(cv*N+i)*3+1];
    for(int a=0;a<N;a++) for(int bb=0;bb<N;bb++) for(int cc=bb+1;cc<N;cc++){ if(bb==a||cc==a) continue; if(unord && !(a<bb)) continue;
      legs++;
      // Mobius L: S[a]->inf, S[bb]->2, S[cc]->-2 : compose to01inf(S[cc],S[a],S[bb]) (cc->0,a->inf,bb->1) with s -> 4s-2 ... 
      // s=0 -> -2, s=1 -> 2, inf->inf : w = 4 s - 2
      Mb L0=to01inf(S[cc],S[a],S[bb]); int no=0;
      for(int i=0;i<N;i++){ if(i==a||i==bb||i==cc) continue; cx s=ap(L0,S[i]); cx w=4*s-2;
        cx r=csqrt(w*w-4); cx z2=(w+r)/2; if(cabs(z2)<1) z2=(w-r)/2; cx z=csqrt(z2);  // |z2|>=1 root, other is 1/z2
        O[no++]=z; O[no++]=-z; O[no++]=1/z; O[no++]=-1/z; }
      // check O distinct numerically
      int found=0; int sig[4096][3]; int nsig=0; int legN=0,legX=0;
      for(int k=0;k<5;k++){ cx x=O[4*k];
        Mb A=to01inf(x,-x,1/x);
        for(int u=0;u<NO;u++) for(int v=0;v<NO;v++){ if(v==u) continue; for(int w=0;w<NO;w++){ if(w==u||w==v) continue;
          Mb B=to01inf(O[u],O[v],O[w]); Mb b=comp(invm(B),A);
          // involution test: b(u) = x
          if(chd(ap(b,O[u]),x)>tol) continue;
          if(u==4*k && v==4*k+1 && w==4*k+2) continue; // identity is not an involution
          int cnt=0,img[64]; for(int t=0;t<NO;t++){ cx y=ap(b,O[t]); img[t]=-1; for(int s=0;s<NO;s++) if(chd(y,O[s])<tol){img[t]=s;break;} if(img[t]>=0) cnt++; }
          if(cnt<NO-4) continue;
          // dedupe by images of points 0,1,2 of orbit k... use images of first three O points (may be -1)
          int key[3]={img[0],img[1],img[2]}; int key2[3]={img[4],img[5],img[6]}; int dup=0;
          for(int q=0;q<nsig;q++) if(sig[q][0]==key[0]&&sig[q][1]==key[1]&&sig[q][2]==key[2]) {dup=1;break;}
          if(dup) continue; (void)key2;
          // need a robust key: if some img are -1, use a second triple too (rare); here require all three defined or fall back
          memcpy(sig[nsig++],key,sizeof(key));
          int cl=-1; for(int q=0;q<ninv;q++){ int eq=1; for(int s=0;s<3;s++) if(chd(ap(b,O[s]),ap(invs[q],O[s]))>1e-6) eq=0; if(eq){cl=q;break;} }
          if(cl<0){ nX++; legX=1; fprintf(stdout,"X cv %d leg %d %d %d cnt %d\n",cv,a,bb,cc,cnt); }
          else if(isV4[cl]) nV4++; else { nN++; legN=1; }
          found++; } } }
      legsN+=legN; legsX+=legX; }
  }
  printf("BRUTE m %d unord %d legs %lld distinct_b: V4 %lld NV4 %lld other %lld ; legs with NV4 %lld, legs with other %lld\n",m,unord,legs,nV4,nN,nX,legsN,legsX);
  return 0; }
