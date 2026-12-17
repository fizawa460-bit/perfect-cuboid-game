#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 L;
int main(int c,char**v){int M=atoi(v[1]);
 for(long n=5;n<=M;n+=4){ L e1=0,e3=0; for(long d=1;d*d<=n;d++) if(n%d==0){long ds[2]={d,n/d};int k=(d*d==n)?1:2;for(int t=0;t<k;t++){long x=ds[t];int ch=(x%4==1)?1:(x%4==3?-1:0);e1+=ch;e3+=(L)ch*x*x;}}
  L re=0; long R=(long)sqrt((double)n)+1; // sum over x,y of Re (x+iy)^4 /4
  for(long x=-R;x<=R;x++){long y2=n-x*x; if(y2<0)continue; long y=(long)llround(sqrt((double)y2)); if(y*y!=y2)continue; L r=(L)x*x*x*x-6*(L)x*x*y*y+(L)y*y*y*y; re+= (y==0)?r:2*r;}
  L c5=re/4; L num=4*(L)(n-3)*e3-3*(L)n*(n-4)*e1-c5;
  if(num%96){printf("nonint %ld\n",n);continue;}
  L nv=num/96; if(nv%2) printf("odd %ld %lld\n",n,(long long)nv);
  if(n<=125&&0) printf("%ld %lld\n",n,(long long)nv);
 } return 0;}
