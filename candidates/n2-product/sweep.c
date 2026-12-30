// reads: nd, sizes; terms; bad pairs. DFS over the whole cross product with additive costs.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MD 40
typedef struct{int n,d[5],v[5];double b,r;}T;
int nd,sz[MD],a[MD];T *t[MD][8];int nt[MD][8];T *bad[MD][8];int nb[MD][8];
double cnt=0;double mr[4096];int ma[4096][MD];
#define TOP 4000
typedef struct{double p;int b;double r;int a[MD];}R;R *top;int ntop=0;double worst=1e18;
static int cmp(const void*x,const void*y){double d=((R*)x)->p-((R*)y)->p;return d<0?-1:d>0;}
static void leaf(double b,double r){cnt++;int B=(int)(b+.5);if(r<mr[B]-1e-9){mr[B]=r;memcpy(ma[B],a,sizeof a);}
 double p=44.0*(B/8+3)+r;if(p<worst){R*q=&top[ntop++];q->p=p;q->b=B;q->r=r;memcpy(q->a,a,sizeof a);if(ntop==2*TOP){qsort(top,ntop,sizeof(R),cmp);ntop=TOP;worst=top[TOP-1].p;}}}
static void go(int i,double b,double r){if(i==nd){leaf(b,r);return;}
 for(int v=0;v<sz[i];v++){int k,j;for(k=0;k<nb[i][v];k++){T*x=&bad[i][v][k];for(j=0;j<x->n&&a[x->d[j]]==x->v[j];j++);if(j==x->n)break;}if(k<nb[i][v])continue;
  double B=b,Q=r;for(k=0;k<nt[i][v];k++){T*x=&t[i][v][k];for(j=0;j<x->n&&a[x->d[j]]==x->v[j];j++);if(j==x->n){B+=x->b;Q+=x->r;}}
  a[i]=v;go(i+1,B,Q);}}
static void rd(T*(*dst)[8],int(*n)[8],int m,int cost){for(int i=0;i<m;i++){int k;scanf("%d",&k);T x;x.n=k-1;int D,V;for(int j=0;j<k-1;j++)scanf("%d %d",&x.d[j],&x.v[j]);scanf("%d %d",&D,&V);x.b=x.r=0;if(cost)scanf("%lf %lf",&x.b,&x.r);
 dst[D][V]=realloc(dst[D][V],sizeof(T)*(n[D][V]+1));dst[D][V][n[D][V]++]=x;}}
int main(){double b,r;int m;scanf("%d",&nd);for(int i=0;i<nd;i++)scanf("%d",&sz[i]);scanf("%lf %lf",&b,&r);scanf("%d",&m);rd(t,nt,m,1);scanf("%d",&m);rd(bad,nb,m,0);
 for(int i=0;i<4096;i++)mr[i]=1e18;top=malloc(sizeof(R)*TOP*2);go(0,b,r);qsort(top,ntop,sizeof(R),cmp);if(ntop>TOP)ntop=TOP;
 printf("N %.0f\n",cnt);for(int i=0;i<4096;i++)if(mr[i]<1e17){printf("B %d %.4f",i,mr[i]);for(int j=0;j<nd;j++)printf(" %d",ma[i][j]);puts("");}
 for(int i=0;i<ntop;i++){printf("T %d %.4f",top[i].b,top[i].r);for(int j=0;j<nd;j++)printf(" %d",top[i].a[j]);puts("");}}
