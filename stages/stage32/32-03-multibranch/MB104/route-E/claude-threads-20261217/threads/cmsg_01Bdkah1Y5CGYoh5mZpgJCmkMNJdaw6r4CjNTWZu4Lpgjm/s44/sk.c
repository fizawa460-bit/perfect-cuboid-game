// Skeleton enumeration for e=2: single <X1,X2>-orbit O containing both 4-cycles.
// Build X1,X2 from chains, filter genus0 per orbit, classify, walk from deficits.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NM 48
typedef unsigned long long u64;
int n;
typedef struct {unsigned char a[NM],b[NM];} pair;
void cyctype(const unsigned char*p,int*c){memset(c,0,sizeof(int)*(NM+1));char seen[NM]={0};for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}c[l]++;}}
int isX(const unsigned char*p){int c[NM+1];cyctype(p,c);return c[4]==1&&c[1]==1&&4+2*c[2]+1==n;}
int isO(const unsigned char*p){int c[NM+1];cyctype(p,c);return c[1]==1&&2*c[2]+1==n;}
int diag(const unsigned char*p,int D[2][2]){char seen[NM]={0};for(int i=0;i<n;i++)if(!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}if(l==4){int a=i,b=p[a],c=p[b],d=p[c];D[0][0]=a;D[0][1]=c;D[1][0]=b;D[1][1]=d;return 1;}}return 0;}
void thenT(unsigned char*p,int u,int v){for(int i=0;i<n;i++){if(p[i]==u)p[i]=v;else if(p[i]==v)p[i]=u;}}
void Tthen(unsigned char*p,int u,int v){unsigned char t=p[u];p[u]=p[v];p[v]=t;}
int ind(const unsigned char*p,const char*inO){char seen[NM]={0};int s=0;for(int i=0;i<n;i++)if(inO[i]&&!seen[i]){int l=0,j=i;while(!seen[j]){seen[j]=1;j=p[j];l++;}s+=l-1;}return s;}
int genus0(const unsigned char*A,const unsigned char*B){unsigned char h[NM];for(int i=0;i<n;i++)h[i]=B[A[i]];
 int comp[NM];for(int i=0;i<n;i++)comp[i]=-1;int nc=0;
 for(int i=0;i<n;i++)if(comp[i]<0){int st[NM*2],sp=0;st[sp++]=i;comp[i]=nc;while(sp){int x=st[--sp];int nb[2]={A[x],B[x]};for(int k=0;k<2;k++)if(comp[nb[k]]<0){comp[nb[k]]=nc;st[sp++]=nb[k];}}nc++;}
 // A,B are bijections; orbits of <A,B> = closure under A,B forward (finite)
 for(int c=0;c<nc;c++){char inO[NM];int sz=0;for(int i=0;i<n;i++){inO[i]=comp[i]==c;sz+=inO[i];}
   if(ind(A,inO)+ind(B,inO)+ind(h,inO)!=2*sz-2)return 0;}
 return 1;}
int norb(const unsigned char*A,const unsigned char*B){int comp[NM];for(int i=0;i<n;i++)comp[i]=-1;int nc=0;
 for(int i=0;i<n;i++)if(comp[i]<0){int st[NM*2],sp=0;st[sp++]=i;comp[i]=nc;while(sp){int x=st[--sp];int nb[2]={A[x],B[x]};for(int k=0;k<2;k++)if(comp[nb[k]]<0){comp[nb[k]]=nc;st[sp++]=nb[k];}}nc++;}return nc;}
int edges(const unsigned char*X1,const unsigned char*X2,int*Q,pair*out,int*np){
 int D1[2][2],D2[2][2];diag(X1,D1);diag(X2,D2);int M=0;*Q=0;*np=0;
 for(int s1=0;s1<2;s1++)for(int s2=0;s2<2;s2++){int a0=D1[s1][0],a1=D1[s1][1],b0=D2[s2][0],b1=D2[s2][1];
   if(a0==b0||a0==b1||a1==b0||a1==b1)continue;M++;
   unsigned char x1[NM],x2[NM],q1[NM],q2[NM];memcpy(x1,X1,n);thenT(x1,a0,a1);memcpy(x2,X2,n);Tthen(x2,b0,b1);
   if(!isO(x1)||!isO(x2)){fprintf(stderr,"BUG x not in O\n");exit(1);}
   memcpy(q1,x1,n);thenT(q1,b0,b1);memcpy(q2,x2,n);Tthen(q2,a0,a1);
   if(isX(q1)&&isX(q2)){ if(!genus0(q1,q2)){fprintf(stderr,"partner not genus0?\n");}
     memcpy(out[*np].a,q1,n);memcpy(out[*np].b,q2,n);(*np)++;}else (*Q)++;}
 return M;}
// longest B-W chain & number of length-1 BW chains, computed from scratch
int inC(const unsigned char*P,int x){int l=0,j=x;do{j=P[j];l++;}while(j!=x&&l<6);return l==4;}
void bwstat(const unsigned char*A,const unsigned char*B,int*n1,int*Lmax,int*leafsum){
 *n1=0;*Lmax=0;*leafsum=0;int c1[4];int a0=-1;for(int i=0;i<n;i++)if(inC(A,i)){a0=i;break;}c1[0]=a0;for(int k=1;k<4;k++)c1[k]=A[c1[k-1]];
 for(int k=0;k<4;k++){int cur=c1[k],link=1,len=1;while(1){const unsigned char*L=link?B:A;if(inC(L,cur)){if(link){if(len==1)(*n1)++;if(len>*Lmax)*Lmax=len;}break;}if(L[cur]==cur){*leafsum+=len;break;}cur=L[cur];len++;link^=1;}}
 int c2[4];int b0=-1;for(int i=0;i<n;i++)if(inC(B,i)){b0=i;break;}c2[0]=b0;for(int k=1;k<4;k++)c2[k]=B[c2[k-1]];
 for(int k=0;k<4;k++){int cur=c2[k],link=0,len=1;while(1){const unsigned char*L=link?B:A;if(inC(L,cur))break;if(L[cur]==cur){*leafsum+=len;break;}cur=L[cur];len++;link^=1;}}
}

void skel(const unsigned char*A,const unsigned char*B,char*out,int rotB,int rotW){
 int c1[4],c2[4];int a0=-1,b0=-1;for(int i=0;i<n;i++){if(a0<0&&inC(A,i))a0=i;if(b0<0&&inC(B,i))b0=i;}
 c1[0]=a0;for(int k=1;k<4;k++)c1[k]=A[c1[k-1]];c2[0]=b0;for(int k=1;k<4;k++)c2[k]=B[c2[k-1]];
 int s1[4],s2[4];for(int k=0;k<4;k++){s1[k]=c1[(k+rotB)%4];s2[k]=c2[(k+rotW)%4];}
 char*o=out;o[0]=0;
 for(int side=0;side<2;side++)for(int k=0;k<4;k++){int p=side?s2[k]:s1[k];int link=side?0:1;
   int len=1;int cur=p;char endc;int endk=-1;
   while(1){ const unsigned char*L= link?B:A;
     if(inC(L,cur)){ endc= link?'W':'B'; for(int q=0;q<4;q++)if((link?s2[q]:s1[q])==cur)endk=q; break;}
     if(L[cur]==cur){ endc= link?'w':'b'; break;}
     cur=L[cur];len++;link^=1;}
   o+=sprintf(o,"%c%d-%c%d:%d ",side?'W':'B',k,endc,endk,len);}
}
void canon(const unsigned char*A,const unsigned char*B,char*best){char t[256];best[0]=0;
 for(int r1=0;r1<4;r1++)for(int r2=0;r2<4;r2++){skel(A,B,t,r1,r2);if(!best[0]||strcmp(t,best)<0)strcpy(best,t);}}
int printwalk=0;
int cls(const unsigned char*A,const unsigned char*B){int Q,np;pair pp[4];int M=edges(A,B,&Q,pp,&np);if(M==1&&Q==0)return 0;if(M==2&&Q==0)return 1;return 2;}
// ---- skeleton build
// ends: 0..3 = B slots, 4..7 = W slots, 8 = L1 (black leaf), 9 = L2 (white leaf)
int phi; int nends; int mate[10]; int len[10]; // len indexed by smaller end of chain
long long stat_cfg=0,stat_g0=0,ndef=0,nrel=0,nother=0,bad=0,endhist[6][6],defshape_bad=0,relshape_bad=0,relmono_bad=0,walkend_def=0,walklen[64];
int Kmax;
int firstlink(int end){ if(end<4)return 1; if(end<8)return 0; if(end==8)return 1; return 0;} // 1 = X2 link
int lastlinkneeded(int end){ // the link type arriving at this end from inside: B end: arrive via X2 (then X1 4-cycle) ; W: via X1 ; L1 (fixed by X1): via X2 ; L2: via X1
 if(end<4)return 1; if(end<8)return 0; if(end==8)return 1; return 0;}
void build_and_test(){
 // assign points
 unsigned char A[NM],B[NM];int slotpt[10];for(int i=0;i<NM;i++){A[i]=255;B[i]=255;}
 int N=0;
 for(int e=0;e<nends;e++){int f=mate[e];if(f<e)continue; int L=len[e];
   int base=N;N+=L; if(N>NM-1)return;
   // points base..base+L-1, from end e to end f; links alternate starting firstlink(e)
   int lk=firstlink(e);
   for(int i=0;i<L-1;i++){ if(lk){B[base+i]=base+i+1;B[base+i+1]=base+i;}else{A[base+i]=base+i+1;A[base+i+1]=base+i;} lk^=1;}
   // after L-1 links, the next link type is lk; it must be the "outgoing" link at end f, i.e. arriving needs lastlinkneeded(f) == previous link type = lk^1  ... check: if L==1 no links, prev link undefined -> condition: firstlink(e) == the link type that would continue = must equal NOT(firstlink(f)) ... simpler parity check below
   slotpt[e]=base; slotpt[f]=base+L-1;
   // parity: at end f, the link leaving end f inward is firstlink(f); walking from f the first link is the last link from e side, which is (firstlink(e) ^ ((L-2)&1)) for L>=2.
   if(L>=2){int lastl=firstlink(e)^((L-2)&1); if(lastl!=firstlink(f))return;}
   else { // L==1 : single point shared by both ends; its link types: at end e the point's 'other' structure... a single point with ends e and f: e uses one perm as cycle/fixed, f uses the other
     // ends e,f must be of different colours (one about X1, one about X2)
     int ce=(e<4||e==8)?1:2, cf=(f<4||f==8)?1:2; if(ce==cf)return; }
 }
 // B slots 0..3 form 4-cycle of A ; W slots form 4-cycle of B ; L1 fixed by A ; L2 fixed by B
 for(int k=0;k<4;k++){int p=slotpt[k],q=slotpt[(k+1)%4]; if(A[p]!=255)return; A[p]=q;}
 for(int k=0;k<4;k++){int p=slotpt[4+k],q=slotpt[4+(k+1)%4]; if(B[p]!=255&&B[p]!=q)return; }
 for(int k=0;k<4;k++){int p=slotpt[4+k],q=slotpt[4+(k+1)%4]; if(B[p]!=255)return; B[p]=q;}
 if(phi){ if(A[slotpt[8]]!=255)return; A[slotpt[8]]=slotpt[8]; if(B[slotpt[9]]!=255)return; B[slotpt[9]]=slotpt[9]; }
 else { A[N]=N;B[N]=N;N++; }
 n=N;
 for(int i=0;i<n;i++)if(A[i]==255||B[i]==255)return;
 // check bijection
 {char sa[NM]={0},sb[NM]={0};for(int i=0;i<n;i++){if(sa[A[i]]++||sb[B[i]]++)return;}}
 stat_cfg++;
 if(!isX(A)||!isX(B))return;
 if(!genus0(A,B))return; stat_g0++;
 int Q,np;pair pp[4];int M=edges(A,B,&Q,pp,&np);
 int n1,Lm,ls;bwstat(A,B,&n1,&Lm,&ls);
 if(M==1&&Q==0){ndef++; if(!(n1==3&&Lm==1))defshape_bad++;
   // walk
   unsigned char qa[NM],qb[NM],ca[NM],cb[NM];memcpy(qa,A,n);memcpy(qb,B,n);memcpy(ca,pp[0].a,n);memcpy(cb,pp[0].b,n);int L=1;int prevL=Lm;
   if(printwalk&&n>=printwalk){char st[256];canon(A,B,st);printf("D %s\n",st);}
   while(1){int Q2,np2;pair p2[4];int M2=edges(ca,cb,&Q2,p2,&np2);int c2,l2,s2;bwstat(ca,cb,&c2,&l2,&s2);
     if(printwalk&&n>=printwalk){char st[256];canon(ca,cb,st);printf("  M=%d Q=%d %s\n",M2,Q2,st);}
     if(M2==2&&Q2==0){ if(l2!=prevL+2)relmono_bad++; prevL=l2;
       int t;for(t=0;t<np2;t++)if(!(memcmp(p2[t].a,qa,n)==0&&memcmp(p2[t].b,qb,n)==0))break; if(t==np2){bad++;break;}
       memcpy(qa,ca,n);memcpy(qb,cb,n);memcpy(ca,p2[t].a,n);memcpy(cb,p2[t].b,n);L++; if(L>200){bad++;break;} continue;}
     if(M2==1&&Q2==0)walkend_def++;
     endhist[M2][Q2]++; if(L<64)walklen[L]++; break;}
 }
 else if(M==2&&Q==0){nrel++; if(!(n1==2&&Lm>=3))relshape_bad++;}
 else nother++;
}
void choose_len(int e){ // iterate chains in order
 if(e==nends){build_and_test();return;}
 int f=mate[e]; if(f<e){choose_len(e+1);return;}
 for(int L=1;L<=Kmax;L++){len[e]=L;choose_len(e+1);}
}
void match(int used){ int e=0;while(e<nends&&((used>>e)&1))e++; if(e==nends){choose_len(0);return;}
 for(int f=e+1;f<nends;f++)if(!((used>>f)&1)){ if(e==8&&f==9)continue; mate[e]=f;mate[f]=e;match(used|1<<e|1<<f);} }
int main(int argc,char**argv){Kmax=atoi(argv[1]);if(argc>2)printwalk=atoi(argv[2]);
 for(phi=0;phi<=1;phi++){nends=phi?10:8;match(0);}
 printf("Kmax %d: configs %lld genus0 %lld | deficits %lld relays %lld other %lld\n",Kmax,stat_cfg,stat_g0,ndef,nrel,nother);
 printf(" deficit shape not (three length-1 BW): %lld ; relay shape not (two len-1 + long BW): %lld ; relay L not +2 along walk: %lld ; walk ends at deficit: %lld ; bad %lld\n",defshape_bad,relshape_bad,relmono_bad,walkend_def,bad);
 for(int M=0;M<6;M++)for(int Q=0;Q<6;Q++)if(endhist[M][Q])printf(" walk end M=%d Q=%d: %lld\n",M,Q,endhist[M][Q]);
 printf(" walk lengths:");for(int i=0;i<64;i++)if(walklen[i])printf(" %d:%lld",i,walklen[i]);printf("\n");
}
