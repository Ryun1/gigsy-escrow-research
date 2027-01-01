// pj.cpp: every last expression of the escrow, by size, cut by PRICE (bytes and run of both scored transactions). From e-one/joins.cpp, written anew.
// usage: pj OUTFILE SECONDS   options from the environment, see main(). Lines out: price bits run wrong-cases class text
#include <vector>
#include <string>
#include <map>
#include <set>
#include <unordered_map>
#include <functional>
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <sstream>
#include <sys/resource.h>
using namespace std; typedef vector<int> VI; typedef unsigned long long u64;
enum{ERR,INT,BOOL,UNIT,CONS,NIL,PAIR,SUM,BYT,DC,DM,DI,DB,PB,TAB,KON,TP};
struct V{int k,a,b,c; bool operator==(const V&o)const{return k==o.k&&a==o.a&&b==o.b&&c==o.c;}};
struct H{size_t operator()(const V&v)const{u64 h=v.k*1000003ull;h=(h^(unsigned)v.a)*0x9E3779B97F4A7C15ull;h^=h>>31;h=(h^(unsigned)v.b)*0xC2B2AE3D27D4EB4Full;h^=h>>29;h=(h^(unsigned)v.c)*0x9E3779B97F4A7C15ull;return h^(h>>32);}};
vector<V> val; VI er; unordered_map<V,int,H> ids; vector<VI> tabs; unordered_multimap<u64,int> tabid; // a table holds n values and then n costs; er = the same value without costs
const int STEP=69236; int NILv;
int newtab(const VI&x){u64 h=1469598103934665603ull;for(int y:x){h=(h^(unsigned)y)*1099511628211ull;h^=h>>29;}auto q=tabid.equal_range(h);for(auto it=q.first;it!=q.second;++it)if(tabs[it->second]==x)return it->second;int i=tabs.size();tabs.push_back(x);tabid.emplace(h,i);return i;}
int mk(int k,int a=0,int b=0,int c=0){V v{k,a,b,c};auto it=ids.find(v);if(it!=ids.end())return it->second;int i=val.size();val.push_back(v);er.push_back(i);ids[v]=i;int e=i;
 if(k==KON){if(c||er[a]!=a)e=mk(KON,er[a],0,0);}
 else if(k==TAB||k==TP){VI t=tabs[a];int n=t.size()/2;bool ch=false;for(int j=0;j<n;j++){if(er[t[j]]!=t[j]){t[j]=er[t[j]];ch=true;}if(t[n+j]){t[n+j]=0;ch=true;}}int eb=b>0?er[b]:b;if(ch||eb!=b)e=mk(k,ch?newtab(t):a,eb,0);}
 else if(k==PB||k==CONS){int ea=k==PB?a:er[a],eb=b>0?er[b]:b;if(ea!=a||eb!=b)e=mk(k,ea,eb,0);}
 else if(k==SUM||k==PAIR){int ea=k==PAIR?er[a]:a,eb=b>0?er[b]:b;if(eb!=b||ea!=a)e=mk(k,ea,eb,0);}
 er[i]=e;return i;}
int cons(int h,int t){return mk(CONS,h,t);} int pr(int a,int b){return mk(PAIR,a,b);} int I(int n){return mk(INT,n);} int dc(int t,int fs){return mk(DC,t,fs);}
int szD(int v){V p=val[v];if(p.k==DB)return 8;if(p.k==DI)return 5;if(p.k==DC){int z=4;for(int l=p.b;val[l].k==CONS;l=val[l].b)z+=szD(val[l].a);return z;}if(p.k==DM)return 40;return 4;}
bool leq(int a,int b){if(a==b)return true;if(er[a]!=er[b])return false;V p=val[a],q=val[b];if(p.k!=q.k)return false;if(p.k==KON)return p.c<=q.c&&leq(p.a,q.a);
 if(p.k==TAB||p.k==TP){auto&x=tabs[p.a];auto&y=tabs[q.a];int n=x.size()/2;for(int i=0;i<n;i++)if(x[n+i]>y[n+i]||!leq(x[i],y[i]))return false;return p.b<=0||leq(p.b,q.b);}
 if(p.k==PB){if(p.b<0)return true;return leq(p.b,q.b);}if(p.k==CONS||p.k==PAIR)return leq(p.a,q.a)&&(p.b<0||leq(p.b,q.b));if(p.k==SUM)return leq(p.b,q.b);return false;}
bool sub(int a,int b){ // a does the same as b, or fails where b doesn't (costs not looked at)
 if(a==b||!a)return true;V p=val[a],q=val[b];if(p.k!=q.k)return false;if(p.k==KON)return sub(p.a,q.a);
 if(p.k==TAB||p.k==TP){if(p.b!=q.b)return false;auto&x=tabs[p.a];auto&y=tabs[q.a];int n=x.size()/2;for(int i=0;i<n;i++)if(!sub(x[i],y[i]))return false;return true;}
 if(p.k==PB){if(p.a!=q.a)return false;int l=p.b,m=q.b;for(;l>=0&&m>=0;l=val[l].b,m=val[m].b)if(!sub(val[l].a,val[m].a))return false;return l<0&&m<0;}
 if(p.k==SUM)return p.a==q.a&&sub(p.b,q.b);return false;}
struct Sc{int tag,fk,wk,paid,nm,st,dl,sig; bool A,R; VI u; vector<pair<int,int>> e; int fs,ex,w,cred,hash,cre,dlL,M,Ml,bnd,stD,closed;};
vector<Sc> S; int nS,nU=0,nE=0,nP=0; long CST=0;
const char*bn[]={"#equalsData","#lessThanEqualsInteger","#lessThanInteger","#unIData","#unMapData","#headList","#tailList","#chooseList","#ifThenElse","#nullList","#dropList","#unConstrData","#sndPair","#fstPair","O","#constrData","#mkCons","#equalsInteger","#subtractInteger","#addInteger","#unBData","#equalsByteString","#unListData","#listData","#iData"};
int ar[]={2,2,2,1,1,1,1,3,3,1,2,1,1,1,2,2,2,2,2,2,1,2,1,1,1}; const int NB=25;
int lc[]={0,32183,33231,33420,36217,78415,77343,114353,55408,72130,0,36192,120840,120770,0,34435,70637,38309,0,0,32986,21526,37162,42871,29495};
int stp[]={1,1,1,1,1,2,2,3,2,2,2,1,3,3,1,1,2,1,1,1,1,1,1,1,1}, bco[]={15,15,15,15,15,19,19,23,19,19,19,15,23,23,16,15,19,15,15,15,15,15,15,15,15};
int app(int f,int a,int s);
bool isD(int k){return k>=DC&&k<=DB;} bool isF(int v){int k=val[v].k;return k==PB||k==TAB||k==KON||k==TP;} bool lst(int k){return k==CONS||k==NIL;}
int run(int b,int*x,int s){V p=val[x[0]],q=ar[b]>1?val[x[1]]:V{0,0,0,0}; if(s<2)CST+=lc[b];
 switch(b){
 case 0:if(!isD(p.k)||!isD(q.k))return 0;if(s<2)CST+=648142+19668*min(szD(x[0]),szD(x[1]));return mk(BOOL,x[0]==x[1]);
 case 1:return p.k==INT&&q.k==INT?mk(BOOL,p.a<=q.a):0; case 2:return p.k==INT&&q.k==INT?mk(BOOL,p.a<q.a):0;
 case 3:return p.k==DI?I(p.a):0; case 4:return p.k==DM?p.a:0; case 5:return p.k==CONS?p.a:0; case 6:return p.k==CONS?p.b:0;
 case 7:return p.k==NIL?x[1]:p.k==CONS?x[2]:0; case 8:return p.k==BOOL?(p.a?x[1]:x[2]):0; case 9:return p.k==NIL?mk(BOOL,1):p.k==CONS?mk(BOOL,0):0;
 case 10:{if(p.k!=INT||!lst(q.k))return 0;if(s<2)CST+=86457+1411*abs(p.a);int l=x[1];for(int i=0;i<p.a&&val[l].k==CONS;i++)l=val[l].b;return l;}
 case 11:return p.k==DC?pr(I(p.a),p.b):0; case 12:return p.k==PAIR?p.b:0; case 13:return p.k==PAIR?p.a:0;
 case 14:{if(q.k!=DC||val[q.b].k!=CONS)return 0;if(s<2)CST+=9*STEP+36192;int h=val[q.b].a,t=val[q.b].b;int f=app(x[0],h,s);return f?app(f,t,s):0;}
 case 15:return p.k==INT&&p.a>=0&&(q.k==NIL||(q.k==CONS&&isD(val[q.a].k)))?dc(p.a,x[1]):0;
 case 16:return isD(p.k)&&(q.k==NIL||(q.k==CONS&&isD(val[q.a].k)))?cons(x[0],x[1]):0;
 case 17:return p.k==INT&&q.k==INT?mk(BOOL,p.a==q.a):0; case 18:if(s<2)CST+=70000;return p.k==INT&&q.k==INT?I(p.a-q.a):0; case 19:if(s<2)CST+=70000;return p.k==INT&&q.k==INT?I(p.a+q.a):0;
 case 20:return p.k==DB?mk(BYT,p.a):0; case 21:return p.k==BYT&&q.k==BYT?mk(BOOL,p.a==q.a):0;
 case 22:return 0; case 23:return p.k==NIL||(p.k==CONS&&isD(val[p.a].k))?mk(DB,100000+x[0]):0; case 24:return p.k==INT?mk(DI,p.a):0;
 }return 0;}
bool fits(int b,int n,int a){V p=val[a];switch(b){case 0:return isD(p.k)&&p.k!=DM;case 1:case 2:case 17:case 18:case 19:return p.k==INT;case 21:return p.k==BYT;case 7:return n||lst(p.k);case 8:return n||p.k==BOOL;
 case 10:return n?lst(p.k):p.k==INT;case 14:return n?p.k==DC:isF(a);case 15:return n?lst(p.k):p.k==INT;case 16:return n?lst(p.k):isD(p.k);}return true;}
int app(int f,int a,int s){if(!f||!a)return 0;V v=val[f];if(v.k==KON){CST+=v.c;return v.a;}
 if(v.k==TAB){auto&u=S[s].u;auto&t=tabs[v.a];int n=t.size()/2;for(int i=0;i<nU;i++)if(u[i]==a){CST+=t[n+i];return t[i];}return 0;}
 if(v.k==TP){if(v.b<0){if(s<2)CST+=STEP;return mk(TP,v.a,a);}auto&u=S[s].e;auto&t=tabs[v.a];int n=t.size()/2;for(int i=0;i<nE;i++)if(u[i].first==v.b&&u[i].second==a){CST+=t[n+i];return t[i];}return 0;}
 if(v.k!=PB)return 0;int x[3],n=0;for(int l=v.b;l>=0;l=val[l].b)x[n++]=val[l].a;if(!fits(v.a,n,a))return 0;reverse(x,x+n);x[n++]=a;
 if(n==ar[v.a])return run(v.a,x,s);if(v.a==14&&s<2)CST+=STEP;return mk(PB,v.a,mk(CONS,a,v.b));}
int kase(int v,int n,const int*b,int s){V p=val[v];int i=-1;int x[2],m=0;
 switch(p.k){case INT:i=p.a;break;case BOOL:i=p.a;if(n>2)return 0;break;case UNIT:i=0;if(n>1)return 0;break;
 case CONS:i=0;x[m++]=p.a;x[m++]=p.b;break;case NIL:i=1;break;case PAIR:if(n>1)return 0;i=0;x[m++]=p.a;x[m++]=p.b;break;
 case SUM:i=p.a;x[m++]=p.b;break;default:return 0;}
 if(i<0||i>=n)return 0;int r=b[i];for(int j=0;j<m&&r;j++)r=app(r,x[j],s);return r;}
int idx(int v){V p=val[v];switch(p.k){case INT:case BOOL:case SUM:return p.a;case UNIT:case CONS:case PAIR:return 0;case NIL:return 1;}return -1;}
bool pushes(int v){int k=val[v].k;return k==CONS||k==PAIR||k==SUM;}
bool live(int v){while(v&&val[v].k==KON)v=val[v].a;if(!v)return false;if(val[v].k==TAB||(val[v].k==TP)){auto&t=tabs[val[v].a];int n=t.size()/2;for(int i=0;i<n;i++)if(t[i]&&live(t[i]))return true;return false;}return true;}
enum{SIG=1,ST=2,US=4,UD=8,UM=16,CMP=32,EQ=64,CRE=128,DL=256,TAG=512,FS=1024,WXL=2048,KEY=4096,CR=8192,MV=16384,UN=32768,ENDF=65536,HAS=131072,WX=262144}; const int NM=18,ALL=(1<<18)-1;
int bs[NM]={65,56,15,15,15,15,15,16,16,16,16,7,72,0,0,0,0,0}; int BASE[1<<NM],MA[1<<NM],MR[1<<NM]; inline int B0(int m){return BASE[m&ALL];}
struct T{int a,b,c,*v; int mask; short cost; unsigned char op,o,fl,sp,kd,dead;}; // o: 0 closed, 1 in \ x, 2 in \ a b; v: values, then costs of the two scored cases
struct Ent{u64 dead;int id;short cost;unsigned char sp,wx;}; unordered_map<u64,int> BK; vector<vector<Ent>> BV;
vector<T> P; vector<string> nm; vector<function<int(int)>> lf; function<int(int,int,int,int,int)> KF; int nA; VI orig; map<string,long> spur; long nsp=0,MAXSP=1; bool spst=false; char*arp=0;size_t arl=0; int*arena(size_t n){n=(n+7)&~7ull;if(n>arl){arl=1<<22;arp=(char*)malloc(arl);}int*p=(int*)arp;arp+=n;arl-=n;return p;} vector<VI> by[3]; VI Hh; vector<u64> hs; double T0,TL; int UU[3]={1,0,0};
int BMAX=1463,ST1=0,SL=1,JM,JO=24,CO=112,HOLES=0,TIES=1,KD=2; double LIM=10260,LIMW=10130; int CB=1060; long CR_=9235202,DA=0,DR=0; int emin=0,ermin=0; // fixed bits, fixed run (each path)
unsigned CLS=1; int FULL=-1;long nlast=0,nkill=0,tried=0,ndead=0,cutp=0,cut[10]; FILE*fo; bool stop=false,bigmem=false; size_t MAXP=3000000;
double now(){return clock()/(double)CLOCKS_PER_SEC;} // processor time: the Mac sleeps in between
string txt(int i){T&t=P[i];auto x=[&](int j){return txt(j);};switch(t.op){case 0:return nm[t.a];case 1:return "["+x(t.a)+" "+x(t.b)+"]";case 2:return "(case "+x(t.a)+" "+x(t.b)+")";
 case 3:return "(case "+x(t.a)+" "+x(t.b)+" "+x(t.c)+")";case 4:return "(\\ x "+x(t.a)+")";case 5:return "(\\ _ "+x(t.a)+")";case 6:return "(case fs (\\ w ex "+x(t.a)+") "+x(t.b)+")";case 7:return "(case fs (\\ w ex "+x(t.a)+"))";
 case 8:return "(case "+x(t.a)+" "+x(t.b)+" error)";case 9:return "(case "+x(t.a)+" error "+x(t.b)+")";case 10:return "(constr 0 "+x(t.a)+")";case 11:return "(constr 1 "+x(t.a)+")";
 case 12:return "[KEYo "+x(t.a)+"]";case 13:return "[KEYd "+x(t.a)+"]";case 14:return "[KEYl "+x(t.a)+"]";case 15:return "[KEYw "+x(t.a)+"]";case 16:return "[KEYc [O "+x(t.a)+" w]]";case 17:return "[KEYcd [O "+x(t.a)+" w]]";case 18:return "[KEYco [O "+x(t.a)+" w]]";
 case 19:return "(\\ a b "+x(t.a)+")";case 20:return "(case fs (\\ w "+x(t.a)+") "+x(t.b)+")";case 21:return "(case fs (\\ w "+x(t.a)+"))";case 22:return "(constr 0 "+x(t.a)+" "+x(t.b)+")";}return "?";}
int buf[8192],*rb; // values, then costs from rb on
int EB[]={16,21,18,0,-4},ES[]={2,2,3,0,-1}; const char*CN[]={"0","1","L","U","E"};
double price(int bits,long ra,long rr){return 44.0*(bits/8+3)+(ra+rr)/20000.0;}
int ev(int i,int s,int u){const T t=P[i];auto e=[&](int j){return ev(j,s,u);};const Sc&x=S[s];int b[2]={0,0};auto cr=[&](){return x.cred;};
 auto pk=[&](int k){int f=e(t.a);if(!x.fk||!f)return 0;int z=app(f,x.cred,9);if(z)z=app(z,val[val[x.w].b].b,9);return z?KF(s,k==2?x.tag:-1,k==1?x.tag:-1,x.ex,z):0;};
 switch(t.op){case 0:{const string&n=nm[t.a];if(n=="x")return x.u[u];if(n=="a")return x.e[u].first;if(n=="b")return x.e[u].second;return lf[t.a](s);}
 case 1:{int f=e(t.a);return f?app(f,e(t.b),9):0;}case 2:b[0]=e(t.b);{int f=e(t.a);return f?kase(f,1,b,9):0;}case 3:b[0]=e(t.b);b[1]=e(t.c);{int f=e(t.a);return f?kase(f,2,b,9):0;}
 case 4:{VI q(2*nU,0);for(int k=0;k<nU;k++)if(x.u[k])q[k]=ev(t.a,s,k);return mk(TAB,newtab(q));}case 5:return mk(KON,e(t.a),0,0);case 6:return x.fk?e(t.a):e(t.b);case 7:return x.fk?e(t.a):0;
 case 8:b[0]=e(t.b);{int f=e(t.a);return f?kase(f,2,b,9):0;}case 9:b[1]=e(t.b);{int f=e(t.a);return f?kase(f,2,b,9):0;}case 10:case 11:{int f=e(t.a);return f?mk(SUM,t.op-10,f):0;}
 case 12:{int z=e(t.a);return z&&x.fk&&val[z].k==INT?KF(s,max(val[z].a,0)+(val[z].a<0?9:0),-1,x.ex,x.cred):0;}case 13:{int z=e(t.a);return z&&x.fk&&val[z].k==INT?KF(s,-1,max(val[z].a,0)+(val[z].a<0?9:0),x.ex,x.cred):0;}
 case 14:{int z=e(t.a);return z&&x.fk&&lst(val[z].k)?KF(s,-1,-1,z,x.cred):0;}case 15:{int z=e(t.a);return z&&x.fk&&val[z].k==DC?KF(s,-1,val[z].a,val[z].b,x.cred):0;}
 case 16:return pk(0);case 17:return pk(1);case 18:return pk(2);
 case 19:{VI q(2*nE,0);for(int k=0;k<nE;k++)if(x.e[k].first)q[k]=ev(t.a,s,k);return mk(TP,newtab(q),-1);}
 case 20:{if(!x.fk)return e(t.b);int f=e(t.a);return f?app(f,x.ex,9):0;}case 21:{if(!x.fk)return 0;int f=e(t.a);return f?app(f,x.ex,9):0;}
 case 22:{int f=e(t.a),g=e(t.b);return f&&g?mk(SUM,0,mk(CONS,f,mk(CONS,g,-1)),1):0;}}return 0;}
bool good(int c,int v){V p=val[v];if(c==0)return (p.k==BOOL||p.k==INT||p.k==UNIT)&&p.a==0;if(c==1)return ((p.k==BOOL||p.k==INT)&&p.a==1)||p.k==NIL;if(c==2||c==4)return v!=0;return p.k==UNIT;}
void accept(int id){const T&t=P[id];if(t.mask&WX)return;
 for(int c=0;c<5;c++){if(!(CLS>>c&1))continue;int nh=0;string hl;bool ok=true;long r[2]={t.v[nS],t.v[nS+1]};for(int s=0;s<nS&&ok;s++){int v=t.v[s];CST=0;if(c==4)v=app(v,NILv,s);if(s<2)r[s]+=CST;V p=val[v];bool g=S[s].A||S[s].R,y;
   if(c==0)y=(p.k==BOOL||p.k==INT||p.k==UNIT)&&p.a==0;else if(c==1)y=((p.k==BOOL||p.k==INT)&&p.a==1)||p.k==NIL;else if(c==2)y=v!=0;else y=p.k==UNIT;
   if(y!=g){if(g||++nh>HOLES)ok=false;else hl+=(nh>1?",":"")+to_string(s);}}
  if(!ok)continue;int bits=CB+t.cost+EB[c];double p=price(bits,CR_+DA+r[0]+ES[c]*STEP,CR_+DR+r[1]+ES[c]*STEP);if(p>(nh?LIMW:LIM)||bits>BMAX)continue;
  {bool bad=false;string w;if(getenv("DBG")){fprintf(stderr,"nS %d nA %d S %zu nsp %ld max %ld: ",nS,nA,S.size(),nsp,MAXSP);for(int s=0;s<nA;s++){int v=ev(id,s,0);fprintf(stderr,"%d:%d/%d%s ",orig[s],val[v].k,val[v].a,S[s].A||S[s].R?"+":"");}fprintf(stderr,"\n");}for(int s=nS;s<nA;s++){int v=ev(id,s,0);if(c==4&&v)v=app(v,NILv,9);if(good(c,v)!=(S[s].A||S[s].R)){bad=true;string q=to_string(orig[s]);spur[q]++;w+=(w.empty()?"":",")+q;}}
   if(bad){if(++nsp<=3)fprintf(stderr,"SPURIOUS %s | %.2f %d %s %s\n",w.c_str(),p,bits,CN[c],txt(id).c_str());if(nsp>=MAXSP){stop=spst=true;}continue;}}
  fprintf(fo,"%.2f %d %.1f %d{%s} %s %s\n",p,bits,p-44*(bits/8+3),nh,hl.c_str(),CN[c],txt(id).c_str());fflush(fo);}}
bool cheap(int cost,int mask,long ra,long rr){int m=mask&ALL,b=CB+cost+BASE[ALL]-BASE[m]+emin-SL;if(b>BMAX)return false;return price(b,CR_+DA+ra+MA[m]+ermin*STEP,CR_+DR+rr+MR[m]+ermin*STEP)<=LIM;}
// J = bits over the required parts already used
inline int JJ(int i){return P[i].cost-B0(P[i].mask);}
bool okJ(int cost,int mask,int o){int j=cost-B0(mask);return j<=JM&&(!o||(j<=JO&&cost<=CO));}
bool TAGCMP=false,NOINFO=false;int DROP=-9,CHL=-9,ITE=-9,NUL=-9;bool EQCONST=true,WRAP=false;
// what a value becomes after one more argument: 0 unknown, -1 no function, else a value (a function seen from outside)
int peel(int v){V p=val[v];if(p.k==KON)return isF(p.a)?p.a:-1;if(p.k==PB){int n=0;for(int l=p.b;l>=0;l=val[l].b)n++;int left=ar[p.a]-n;if(left>=2)return 0;if(p.a==5||p.a==7||p.a==8||p.a==14)return 0;return -1;}return 0;}
bool clash(int x,int y){for(int k=0;k<4&&x&&y;k++){if(!isF(x)||!isF(y))return isF(x)!=isF(y);int px=peel(x),py=peel(y);if(px==-1&&py==-1)return false;
  if(px==-1||py==-1){int o=px==-1?py:px,ov=px==-1?y:x;if(o>0)return true;if(val[ov].k==PB){int n=0;for(int l=val[ov].b;l>=0;l=val[l].b)n++;return ar[val[ov].a]-n>=2;}if(val[ov].k==TAB){auto&t=tabs[val[ov].a];bool f=false,g=false;for(int i=0;i<nU;i++)if(t[i])(isF(t[i])?f:g)=true;return f&&!g;}return false;}
  x=px;y=py;}return false;}
int add(int cost,int mask,int op,int a,int b,int c,int o){ tried++; if(!(tried&4095)){if(now()-T0>TL)stop=true;struct rusage ru;getrusage(RUSAGE_SELF,&ru);if(ru.ru_maxrss>1300l*1048576){stop=true;bigmem=true;}} int U=UU[o],n=nS*U; unsigned fl=0;
 if(mask&WX)for(int s=0;s<nS;s++)if(!S[s].fk)for(int u=0;u<U;u++)buf[s*U+u]=0;
 for(int s=0;s<2;s++)for(int u=0;u<U;u++)if(!buf[s*U+u])rb[s*U+u]=0;
 if(op==1){const T&F=P[a],&A=P[b];if(A.op==0&&A.mask==TAG&&!TAGCMP&&(F.op==0?F.mask==CMP:F.op==1&&P[F.a].op==0&&P[F.a].mask==CMP)){cut[7]++;return -1;} // the tag in a comparison
  if(F.op==0&&F.a==DROP&&A.mask&ST){cut[7]++;return -1;} // the start as a count
  if(A.fl&3){bool th=true;int Uf=UU[F.o];for(int s=0;s<nP&&th;s++){bool lv=false,k=true;for(int u=0;u<U;u++)if(buf[s*U+u]){lv=true;int z=F.v[F.o?s*Uf+u:s];if(val[z].k!=KON)k=false;}if(lv&&!k)th=false;}if(th){cut[6]++;return -1;}}} // a function that's thrown away: a plain value there fails in the same places and is no longer
 if(op==1&&!o&&P[a].op==0&&(P[a].a==CHL||P[a].a==ITE||P[a].a==NUL)){const T&A=P[b];int k=-1;bool same=true;for(int s=0;s<nS&&same;s++){if(s==7&&nP==8)continue;int z=A.v[s];if(!z)same=false;else{int q=val[z].k==BOOL?val[z].a:val[z].k;if(k<0)k=q;else if(k!=q)same=false;}}if(same){cut[8]++;return -1;}} // a choice that's always the same
 // fl: 1 function on awards, 2 on refunds, 4 alive on every good award, 8 on every good refund
 for(int g=0;g<2;g++){bool ok=true,fn=true;for(int s=0;s<nP&&ok;s++)if(g?S[s].R:S[s].A){bool any=false,af=false;for(int u=0;u<U;u++){int v=buf[s*U+u];if(v&&live(v)){any=true;af|=isF(v);}}ok&=any;fn&=af;}if(ok){fl|=g?8:4;if(fn)fl|=g?2:1;}}
 if(!(fl&12)){ndead++;return -1;}
 int sp=op==3||op==6||op==20;if(op==1||op==2||op==8||op==9||op==22)sp|=P[a].sp|P[b].sp;else if(op==3)sp=1;else if(op&&op!=6&&op!=20)sp|=P[a].sp;
 if(sp&&(fl&12)!=12){cut[0]++;return -1;} if((mask&WX)&&!(fl&4))return -1;
 if(o&&op){bool dep=false;for(int s=0;s<nS&&!dep;s++)for(int u=1;u<U;u++)if(buf[s*U+u]!=buf[s*U]&&(o==2?S[s].e[u].first:S[s].u[u])){dep=true;break;}if(!dep)return -1;}
 if(sp&&((fl&3)==1||(fl&3)==2)){cut[1]++;return -1;}
 if(EQCONST&&op==1&&!o)for(int g=0;g<2;g++){int r=buf[g];if(!r||val[r].k!=BOOL)continue;bool t=false,f=false;for(int s=0;s<nS;s++)if((S[s].fk==0)==(g==1)&&buf[s]&&val[buf[s]].k==BOOL)(val[buf[s]].a?t:f)=true;if(!(t&&f)){cut[2]++;return -1;}}
 if(!o&&(op==3||op==6||op==20)&&clash(buf[0],buf[1])){cut[4]++;return -1;}
 if((op==10||op==11||op==22)&&!WRAP&&((P[a].fl&3)||(op==22&&P[b].fl&3)||sp||(P[a].op>=10&&P[a].op<=11))){cut[5]++;return -1;}
 int kd=0;if(op==5){kd=P[a].kd+1;if(kd>KD){cut[3]++;return -1;}}
 {long ra=1L<<40,rr=1L<<40;for(int u=0;u<U;u++){if(!o||buf[u])ra=min(ra,(long)rb[u]);if(!o||buf[U+u])rr=min(rr,(long)rb[U+u]);}if(ra>>40)ra=0;if(rr>>40)rr=0;if(!cheap(cost,mask,ra,rr)){cutp++;return -1;}}
 static int eb[8192];for(int i=0;i<2*U;i++)eb[i]=er[buf[i]];
 if(!o&&(mask&FULL)==FULL&&cost-B0(mask)+3>JM){T t{a,b,c,(int*)malloc((n+2)*4),mask,(short)cost,(unsigned char)op,0,(unsigned char)fl,(unsigned char)sp,(unsigned char)kd,0};memcpy(t.v,buf,n*4);memcpy(t.v+n,rb,8);P.push_back(t);accept(P.size()-1);free(t.v);P.pop_back();nlast++;return -1;} // nothing can be added to it: looked at, not kept
 // a term gives way to one that's no longer and no dearer, does the same on every case that must pass (where this one lives), and the same or an error on the others
 int kd3=(fl&12)==12?0:fl&4?1:2;u64 hh[3];for(int k=0;k<3;k++){u64 h=1469598103934665603ull+o+16*k+64*sp*0;for(int s=0;s<nP;s++)if(k==0||S[s].A==(k==1))for(int u=0;u<U;u++){int w=buf[s*U+u];h=(h^(unsigned)(s<2?eb[s*U+u]:w))*1099511628211ull;h^=h>>29;}hh[k]=h;}
 int same=0;u64 dm=0;if(!o)for(int s=nP;s<nS;s++)if(!buf[s])dm|=1ull<<s;
 auto bucket=[&](int k,bool make)->vector<Ent>*{auto it=BK.find(hh[k]);if(it!=BK.end())return &BV[it->second];if(!make)return 0;BK[hh[k]]=BV.size();BV.emplace_back();return &BV.back();};
 auto dom=[&](int*w,int*wr,int*x,int*xr,int kk){for(int s=0;s<2;s++){if(kk&&(kk==1)!=(s==0))continue;for(int u=0;u<U;u++){int j=s*U+u;if(!x[j])continue;if(wr[j]>xr[j]||!leq(w[j],x[j]))return false;}}
   for(int s=nP;s<nS;s++)for(int u=0;u<U;u++)if(!sub(w[s*U+u],x[s*U+u]))return false;return true;};
 if(auto*bk=bucket(kd3,false))for(const Ent&e:*bk){if(e.sp>sp||(e.wx&&!(mask&WX))||(dm&~e.dead)||e.cost>cost)continue;T&t=P[e.id];
   if(dom(t.v,t.v+n,buf,rb,kd3)&&(TIES==1||t.cost<cost||++same>=TIES))return -1;}
 if(TIES==1&&cost<(int)by[o].size())for(int k=0;k<3;k++)if((fl&12)==12||k==(fl&4?1:2))if(auto*bk=bucket(k,false))for(int z=bk->size()-1;z>=0;z--){const Ent&e=(*bk)[z];if(e.cost<cost)break;if(sp>e.sp||((mask&WX)&&!e.wx)||(e.dead&~dm))continue;T&t=P[e.id];if(t.dead)continue;int tk=(t.fl&12)==12?0:t.fl&4?1:2;if(tk!=k)continue;if(dom(buf,rb,t.v,t.v+n,k)){t.dead=1;nkill++;}}
 T t{a,b,c,arena((n+2*U)*4),mask,(short)cost,(unsigned char)op,(unsigned char)o,(unsigned char)fl,(unsigned char)sp,(unsigned char)kd,0};memcpy(t.v,buf,n*4);memcpy(t.v+n,rb,2*U*4);int id=P.size();
 for(int k=0;k<3;k++)if((fl&12)==12||k==(fl&4?1:2))bucket(k,true)->push_back({dm,id,(short)cost,(unsigned char)sp,(unsigned char)((mask&WX)?1:0)});P.push_back(t);
 if((int)by[o].size()<=cost)by[o].resize(cost+1);by[o][cost].push_back(id);if(!o)accept(id);if(P.size()>MAXP)stop=true;return id;}
inline int vat(const T&t,int s,int u){return t.o?t.v[s*UU[t.o]+u]:t.v[s];}
inline int rat(const T&t,int s,int u){return t.o?t.v[nS*UU[t.o]+s*UU[t.o]+u]:t.v[nS+s];}
struct E{int J,mask,id;unsigned char fl,sp;}; struct G{int e0,e1,mj,lo,hi;unsigned char fl;}; struct KG{int k0,k1,mj;vector<G> g;}; struct L{vector<E> v;vector<G> g;vector<KG> k;}; vector<L> lv[3]; vector<vector<E>> side_[2];
bool inU(int v,int s){if(!v)return false;for(int u:S[s].u)if(u==v)return true;return false;}
void close_level(int q){for(int o=0;o<3;o++){L&l=lv[o][q];if((int)by[o].size()<=q)continue;vector<array<int,2>> k;auto&bb=by[o][q];bb.erase(remove_if(bb.begin(),bb.end(),[](int i){return P[i].dead;}),bb.end());for(int i:bb){T&t=P[i];l.v.push_back({JJ(i),t.mask,i,t.fl,t.sp});}
  auto key=[&](const E&e){T&t=P[e.id];return o?make_pair(0,0):make_pair(er[t.v[0]],er[t.v[1]]);};
  sort(l.v.begin(),l.v.end(),[&](const E&a,const E&b){auto x=key(a),y=key(b);return x!=y?x<y:a.J<b.J;});
  for(size_t i=0;i<l.v.size();){auto x=key(l.v[i]);size_t j=i;unsigned char f=0;while(j<l.v.size()&&key(l.v[j])==x)f|=l.v[j++].fl;l.g.push_back({x.first,x.second,l.v[i].J,(int)i,(int)j,f});i=j;}
  sort(l.g.begin(),l.g.end(),[](const G&a,const G&b){return a.mj<b.mj;});
  {map<pair<int,int>,int> at;for(G&g:l.g){auto x=o?make_pair(-1,-1):make_pair(val[g.e0].k+(inU(g.e0,0)?64:0),val[g.e1].k+(inU(g.e1,1)?64:0));auto it=at.find(x);if(it==at.end()){it=at.emplace(x,l.k.size()).first;l.k.push_back({x.first,x.second,g.mj,{}});}l.k[it->second].g.push_back(g);}}
  if(!o)for(int p=0;p<2;p++){auto&c=side_[p][q];for(E&e:l.v)if((e.fl&(p?8:4))&&!e.sp&&!(e.mask&SIG))c.push_back(e);stable_sort(c.begin(),c.end(),[](const E&a,const E&b){return a.J<b.J;});}}}
inline bool fnk(int k){k&=63;return k==PB||k==TAB||k==KON||k==TP;}
// can the function f take an argument of kind k at all; a thrown-away function or constr counts as no
bool takes(int f,int k){V p=val[f];if(p.k==TAB&&k<64)return false;k&=63;if(!f||!k)return false;if(p.k==KON)return !fnk(k)&&k!=SUM;if(p.k!=PB)return true;int n=0;for(int l=p.b;l>=0;l=val[l].b)n++;static int rep[20]={0};if(!rep[k])rep[k]=mk(fnk(k)?(int)PB:k,0,-1);return fits(p.a,n,rep[k]);}
inline bool both(int m1,int m2){return m1&m2&KEY;}
// fills buf from F and A with a function of one case; false as soon as neither path can live
template<class Fn> bool fill(const T&F,const T&A,int o,int add0,Fn fn){int U=UU[o];rb=buf+nS*U;bool al=true,rl=true;for(int s=0;s<nS;s++){for(int u=0;u<U;u++){CST=0;int r=fn(vat(F,s,u),vat(A,s,u),s);buf[s*U+u]=r;if(s<2)rb[s*U+u]=rat(F,s,u)+rat(A,s,u)+add0+CST;}
   if(!o&&s<nP){if(!buf[s])(S[s].A?al:rl)=false;if((!al&&!rl)||((F.sp||A.sp)&&(!al||!rl))){ndead++;return false;}}}return true;}
bool pre(const T&F,const T&A,int cost,int m,int o,int st){if(o)return true;long ra=F.v[nS]+A.v[nS]+st,rr=F.v[nS+1]+A.v[nS+1]+st;bool aw=(F.fl&A.fl&4),rf=(F.fl&A.fl&8);if(!aw)ra=0;if(!rf)rr=0;if(!cheap(cost,m,ra,rr)){cutp++;return false;}return true;}
int main(int c,char**v){TL=atof(v[2]);fo=fopen(v[1],"w");
 auto env=[&](const char*n,int d){const char*x=getenv(n);return x?atoi(x):d;};auto envs=[&](const char*n){const char*x=getenv(n);return " "+string(x?x:"")+" ";};
 // NAMED=1 map named; PICK=1 address opened inside the payment; CLASS=bits of 0 false good,1 true good,2 only alive,3 unit,4 unit from the leftover []; HL=1 #headList named; TEST=1 [#equalsData cre] named
 // ON="leaf names" adds, OFF="leaf names" removes; SLOTS="o d l w" free places in the payment; RAWST=1 start counted from the bound alone; TWO=1 lambdas with two names; ETA=1; BIG constr with two fields
 bool named=env("NAMED",0),pick=env("PICK",0),hl=env("HL",0),test=env("TEST",0),rawst=env("RAWST",0),two=env("TWO",0),eta=env("ETA",0),big=env("BIG",0);CLS=env("CLASS",1);JO=env("JO",24);CO=env("CO",112);HOLES=env("HOLES",0);TIES=env("TIES",1);KD=env("KD",1);WRAP=env("WRAP",0);TAGCMP=env("TAGCMP",0);
 if(getenv("LIM"))LIM=atof(getenv("LIM"));if(getenv("LIMW"))LIMW=atof(getenv("LIMW"));if(HOLES&&LIMW>LIM)LIM=LIMW;EQCONST=env("EQC",0);if(getenv("MAXP"))MAXP=atof(getenv("MAXP"));
 string on=envs("ON"),off=envs("OFF"),slots=envs("SLOTS");auto has=[&](const string&s,const char*x){return s.find(" "+string(x)+" ")!=string::npos;};
 BMAX=env("BMAX",1463);P.reserve(MAXP+10);BK.reserve(2000000);
 val.push_back({ERR,0,0,0});er.push_back(0);NILv=mk(NIL);
 auto sc=[&](int tag,int fk,int wk,int paid,int nmap,int st,int dl,int sig,int dx=0){if(named&&!sig)return;Sc x;x.tag=tag;x.fk=fk;x.wk=wk;x.paid=paid;x.nm=nmap;x.st=st;x.dl=dl;x.sig=sig;
  x.A=sig&&tag==0&&fk==1&&wk==0&&paid&&nmap==1;x.R=sig&&tag==1&&fk==0&&st>-1000&&st>dl;
  x.cre=mk(DB,1);x.hash=mk(DB,wk==2?1:2);x.cred=dc(wk==1,cons(x.hash,NILv));x.w=dc(0,cons(x.cred,cons(dc(1,NILv),NILv)));int extraD=mk(DB,9);
  x.ex=fk==2?cons(extraD,NILv):NILv;x.fs=fk?cons(x.w,x.ex):NILv;x.dlL=cons(mk(DI,dl),dx?cons(extraD,NILv):NILv);
  int red=dc(tag,x.fs),own=dc(1,cons(mk(DB,7),NILv)),own2=dc(1,cons(mk(DB,8),NILv));int e0=pr(own,red);int t=nmap==2?cons(pr(own2,red),NILv):NILv;x.Ml=cons(e0,t);x.M=mk(DM,x.Ml);
  x.stD=st>-1000?mk(DI,st):0;x.bnd=st>-1000?dc(1,cons(x.stD,NILv)):dc(0,NILv);x.closed=cons(dc(1,NILv),NILv);int rp=pr(I(st>-1000),val[x.bnd].b);
  VI u={x.M,x.Ml,t,x.dlL,val[x.dlL].a,I(dl),NILv,x.cre,mk(BOOL,0),mk(BOOL,1),mk(UNIT),I(tag),rp};if(dx)u.push_back(val[x.dlL].b);
  if(st>-1000)for(int i:{x.stD,I(st),val[x.bnd].b})u.push_back(i);if(fk){u.push_back(x.hash);u.push_back(x.fs);if(fk==2)u.push_back(x.ex);if(pick||has(on,"w")){u.push_back(x.cred);u.push_back(x.w);u.push_back(val[val[x.w].b].b);}}
  VI q;for(int i:u)if(find(q.begin(),q.end(),i)==q.end())q.push_back(i);x.u=q;nU=max(nU,(int)q.size());
  x.e={{e0,t},{val[x.dlL].a,val[x.dlL].b},{val[rp].a,val[rp].b}};if(st>-1000)x.e.push_back({x.stD,NILv});if(fk)x.e.push_back({x.w,x.ex});nE=max(nE,(int)x.e.size());
  if(getenv("CASES"))fprintf(stderr,"case %zu: tag %d, %d fields, winner %s%s, %d redeemers, start %d, deadline %d%s\n",S.size(),tag,fk,wk==0?"key":wk==1?"script":"poster",paid?"":" unpaid",nmap,st,dl,sig?"":", unsigned");S.push_back(x);};
 const int NO=-5000;
 sc(0,1,0,1,1,NO,100,1);sc(1,0,0,1,1,200,100,1); // the two scored ones
 sc(0,1,0,1,1,200,100,1);sc(1,0,0,1,2,0,-5,1);sc(0,1,0,1,1,100,100,1);sc(1,0,0,1,2,200,100,1);sc(0,1,0,1,1,1,0,1);if(!env("NODX",0))sc(1,0,0,1,1,200,100,1,1);nP=S.size();ST1=I(S[1].st); // the others that must pass, last a datum with a third field
 sc(1,0,0,1,1,NO,100,1);sc(1,0,0,1,2,50,100,1);sc(1,0,0,1,1,100,100,1);sc(1,0,0,1,1,0,1,1);
 for(int st:{NO,200}){sc(0,0,0,1,1,st,100,1);sc(2,0,0,1,1,st,100,1);sc(0,0,0,1,2,st,100,1);}sc(0,0,0,1,1,1,0,1);sc(0,0,0,1,1,50,100,1);
 for(int st:{NO,200,50})sc(1,1,0,1,1,st,100,1);sc(2,1,0,1,1,NO,100,1);sc(2,1,0,1,1,200,100,1);sc(1,1,0,1,2,200,100,1);sc(1,1,0,1,1,1,0,1);
 for(int st:{NO,200,50})sc(0,1,0,1,2,st,100,1);sc(0,1,0,1,2,0,1,1);sc(0,1,0,1,2,1,0,1);
 sc(0,1,2,1,1,NO,100,1);sc(0,1,2,1,1,200,100,1);sc(0,1,0,0,1,NO,100,1);sc(0,1,1,1,1,200,100,1);
 for(int t:{0,1,2})for(int wk:{0,1})sc(t,2,wk,1,1,wk?200:NO,100,1);sc(1,2,0,1,1,200,100,1);
 sc(0,1,0,1,1,200,100,0);sc(1,0,0,1,1,200,100,0);
 nA=S.size();MAXSP=env("MAXSP",1);for(int i=0;i<nA;i++)orig.push_back(i);
 if(getenv("ACT")){vector<bool> on(nA,false);for(int i=0;i<nP;i++)on[i]=true;stringstream q(getenv("ACT"));int y;while(q>>y)if(y<nA)on[y]=true;VI o;for(int k=1;k>=0;k--)for(int i=0;i<nA;i++)if(on[i]==(k==1))o.push_back(i);vector<Sc> S2;for(int i:o)S2.push_back(S[i]);S=S2;orig=o;nS=0;for(bool b:on)nS+=b;}else nS=nA;
 if(getenv("LEAVE")){stringstream q(getenv("LEAVE"));int y;set<int> L;while(q>>y)L.insert(y);vector<Sc> S2;VI o;int k=0;for(int i=0;i<nA;i++)if(!L.count(orig[i])){S2.push_back(S[i]);o.push_back(orig[i]);if(i<nS)k++;}S=S2;orig=o;nS=k;nA=S.size();} // controls with a wrong program: leaves the cases out on which it's wrong
 for(auto&s:S){s.u.resize(nU,0);s.e.resize(nE,{0,0});}UU[1]=nU;UU[2]=nE;
 // required parts: bits and least run on each path
 long ra[NM]={0},rr[NM]={0};const long KR=12504290-(hl?5*STEP:0),SGR=2721200-(hl?STEP:0),STr=771150;
 bs[13]=0;if(eta)bs[11]=3;bs[14]=0;if(pick)bs[12]=62;for(char ch:string("odl"))if(has(slots,string(1,ch).c_str()))bs[12]=pick?62:70;if(has(slots,"w"))bs[12]=min(bs[12],41);if(rawst)bs[1]=31;
 ra[0]=rr[0]=SGR+STEP;rr[1]=(rawst?STEP*3:599260)+STEP;rr[3]=33420+2*STEP;ra[4]=36217+2*STEP;rr[5]=32183+2*STEP;ra[6]=800000+2*STEP;ra[7]=2*STEP;rr[8]=2*STEP;ra[9]=rr[9]=2*STEP;ra[10]=2*STEP;ra[12]=KR-(pick?599260:STEP)+STEP;
 if(hl){CB+=11;CR_+=4*STEP;bs[1]=rawst?31:53;}
 if(test){CB+=35;bs[0]=50;bs[6]=8;bs[7]=8;ra[7]=0;ra[6]=800000+2*STEP;}
 if(named){CB+=69;CR_+=SGR+2*STEP-(test?2*STEP:0);bs[0]=0;ra[0]=rr[0]=0;bs[14]=16;if(test)CB-=15;}
 if(test)CR_+=5*STEP; // app, \ t, app, #equalsData (cre: the evaluation is counted with it)
 DA=env("DA",0);DR=env("DR",0);
 bool oE=CLS==16;if(CLS==8)bs[15]=14;if(oE){bs[15]=14;bs[16]=has(off,"#chooseList")?19:has(off,"#ifThenElse")?23:19;}
 emin=99;ermin=9;for(int k=0;k<5;k++)if(CLS>>k&1){emin=min(emin,EB[k]);ermin=min(ermin,ES[k]);}
 for(int m=0;m<(1<<NM);m++){int b=0;long x=0,y=0;for(int i=0;i<NM;i++)if(m>>i&1)b+=bs[i];else{x+=ra[i];y+=rr[i];}BASE[m]=b;MA[m]=x-(x?STEP:0);MR[m]=y-(y?STEP:0);}
 FULL=0;for(int i=0;i<NM;i++)if(bs[i])FULL|=1<<i;JM=env("JM",BMAX-CB-emin-BASE[ALL]);JM=min(JM,BMAX-CB-emin-BASE[ALL]);SL=env("SL",1);JM+=SL;fprintf(stderr,"%d cases (%d good), %d values, %d pairs, joins up to %d, base %d, fixed %d, least run %.1f %.1f\n",nS,nP,nU,nE,JM-SL,BASE[ALL],CB,(CR_+DA+MA[0]+ermin*STEP)/1e4,(CR_+DR+MR[0]+ermin*STEP)/1e4);T0=now();
 for(int o=0;o<3;o++){by[o].resize(700);lv[o].resize(700);}side_[0].resize(700);side_[1].resize(700);
 auto leaf=[&](const char*n,int cost,int mask,long run,function<int(int)> f){if(has(off,n))return;{string N=n;if(N=="#dropList")DROP=nm.size();if(N=="#chooseList")CHL=nm.size();if(N=="#ifThenElse")ITE=nm.size();if(N=="#nullList")NUL=nm.size();}nm.push_back(n);lf.resize(nm.size());lf.back()=f;rb=buf+nS;for(int s=0;s<nS;s++)buf[s]=f(s);rb[0]=rb[1]=run;add(cost,mask,0,nm.size()-1,0,0,0);};
 auto var=[&](const char*n,int mask,function<int(int)> f){leaf(n,16,mask,STEP,f);};
 int hc=hl?3:0,hr=hl?STEP:0;
 if(named)var("m",MV,[&](int s){return S[s].M;});else leaf("SIG",test?50:65,SIG,SGR-(test?2*STEP:0),[&](int s){return S[s].sig?S[s].M:0;});
 var("tag",TAG,[&](int s){return I(S[s].tag);});var("fs",FS,[&](int s){return S[s].fs;});var("cre",CRE,[&](int s){return S[s].cre;});var("dl",DL,[&](int s){return S[s].dlL;});
 leaf("START",71-hc,ST|US,STr-hr,[&](int s){return S[s].stD?I(val[S[s].stD].a):0;});if(has(on,"STARTDATA")||rawst)leaf("STARTDATA",56-hc,ST,599260-hr,[&](int s){return S[s].stD;});
 if(rawst||has(on,"bnd"))var("bnd",0,[&](int s){return S[s].bnd;});if(rawst)leaf("RAW",31,ST,2*STEP+36192+STEP-STEP+STEP,[&](int s){return pr(I(S[s].stD!=0),val[S[s].bnd].b);});
 if(test)leaf("t",16,EQ|CRE,STEP,[&](int s){return mk(PB,0,cons(S[s].cre,-1));});
 for(auto&x:vector<pair<const char*,function<int(int)>>>{{"nil",[&](int s){return NILv;}},{"closed",[&](int s){return S[s].closed;}},{"red",[&](int s){return dc(S[s].tag,S[s].fs);}}})if(has(on,x.first))var(x.first,x.first[0]=='r'?TAG:0,x.second);
 if(!has(off,"ex"))leaf("ex",16,WX,STEP,[&](int s){return S[s].fk?S[s].ex:0;});if(has(on,"w"))leaf("w",16,WX,STEP,[&](int s){return S[s].fk?S[s].w:0;});if(has(on,"CRED"))leaf("CRED",56-hc,WX,599260-hr,[&](int s){return S[s].fk?S[s].cred:0;});
 if(has(on,"unit")||bs[15])leaf("unit",14,bs[15]?UN:0,STEP,[&](int s){return mk(UNIT);});leaf("false",15,0,STEP,[&](int s){return mk(BOOL,0);});leaf("true",15,0,STEP,[&](int s){return mk(BOOL,1);});if(has(on,"0"))leaf("0",22,0,STEP,[&](int s){return I(0);});if(has(on,"1"))leaf("1",22,0,STEP,[&](int s){return I(1);});
 {set<int> def={0,1,2,3,4,5,6,7,8,9,10};int ms[NB]={EQ,CMP,CMP,UD,UM};if(rawst)def.insert(11);ms[21]=EQ;if(oE)ms[7]=ms[8]=ENDF;
  for(int b=0;b<NB;b++)if(def.count(b)||has(on,bn[b]))leaf(bn[b],b==5&&hl?16:bco[b],ms[b],(b==5&&hl?1:stp[b])*STEP,[&](int s){return mk(PB,b,-1);});leaf("#unIData",15,US,STEP,[&](int s){return mk(PB,3,-1);});}
 // the payment: p its own tag, q its datum's tag, l the datum's fields, z the winner's credential; gives the winner's key
 auto pay=[&](int s,int p,int q,int l,int z){Sc&x=S[s];if(!x.fk||!x.paid||p!=0||q<0)return 0;V Z=val[z];if(Z.k!=DC||val[Z.b].k!=CONS)return 0;int h=val[Z.b].a;V Lk=val[l];bool ok=q==0&&Lk.k==NIL;if((q==1||q==2)&&Lk.k==CONS&&val[Lk.b].k==NIL)ok=q==2||val[Lk.a].k==DB;return ok?h:0;};
 auto K=[&](int s,int p,int q,int l,int z){V Z=val[z];if(Z.k!=DC)return 0;return pay(s,p<0?Z.a:p,q<0?Z.a:q,l,z);};
 KF=K;leaf("KEYkk",72,KEY|WX,KR,[&](int s){return K(s,-1,-1,S[s].ex,S[s].cred);});leaf("KEYtk",72,KEY|WX,KR,[&](int s){return K(s,S[s].tag,-1,S[s].ex,S[s].cred);});leaf("KEYkt",72,KEY|WX,KR,[&](int s){return K(s,-1,S[s].tag,S[s].ex,S[s].cred);});
 {nm.push_back("x");rb=buf+nS*nU;for(int s=0;s<nS;s++)for(int u=0;u<nU;u++)buf[s*nU+u]=S[s].u[u];for(int i=0;i<2*nU;i++)rb[i]=STEP;add(16,0,0,nm.size()-1,0,0,1);}
 if(two)for(int k=0;k<2;k++){nm.push_back(k?"b":"a");rb=buf+nS*nE;for(int s=0;s<nS;s++)for(int u=0;u<nE;u++)buf[s*nE+u]=k?S[s].e[u].second:S[s].e[u].first;for(int i=0;i<2*nE;i++)rb[i]=STEP;add(16,0,0,nm.size()-1,0,0,2);}
 int TOT=BMAX-CB-emin; unordered_map<u64,vector<vector<E>>> pc[2];
 for(int cost=14;cost<=TOT&&!stop;cost++){ close_level(cost-1);
  auto un=[&](int w,function<void(int)> f){int a=cost-w;if(a>=14)for(int o=0;o<3;o++)for(size_t k=0;k<by[o][a].size();k++)f(by[o][a][k]);};
  un(4,[&](int i){T t=P[i];int U=UU[t.o];if(okJ(cost,t.mask,t.o)){rb=buf+nS*U;for(int s=0;s<nS;s++)for(int u=0;u<U;u++){int w=t.v[s*U+u];buf[s*U+u]=mk(KON,w,0,w&&s<2?rat(t,s,u):0);}for(int j=0;j<2*U;j++)rb[j]=STEP;add(cost,t.mask,5,i,0,0,t.o);}
    if(t.o==1&&okJ(cost,t.mask,0)){rb=buf+nS;for(int s=0;s<nS;s++){VI x(2*nU,0);for(int u=0;u<nU;u++){x[u]=t.v[s*nU+u];if(s<2)x[nU+u]=rat(t,s,u);}buf[s]=mk(TAB,newtab(x));}rb[0]=rb[1]=STEP;add(cost,t.mask,4,i,0,0,0);}});
  if(two)for(size_t k=0;cost>=22&&k<by[2][cost-8].size();k++){int i=by[2][cost-8][k];T t=P[i];if(!okJ(cost,t.mask,0))continue;rb=buf+nS;for(int s=0;s<nS;s++){VI x(2*nE,0);for(int u=0;u<nE;u++){x[u]=t.v[s*nE+u];if(s<2)x[nE+u]=rat(t,s,u);}buf[s]=mk(TP,newtab(x),-1);}rb[0]=rb[1]=STEP;add(cost,t.mask,19,i,0,0,0);}
  un(14,[&](int i){T t=P[i];if(!okJ(cost,t.mask,t.o)||t.op==10||t.op==11)return;int U=UU[t.o];for(int n=0;n<2;n++){rb=buf+nS*U;for(int j=0;j<nS*U;j++)buf[j]=t.v[j]?mk(SUM,n,t.v[j]):0;for(int j=0;j<2*U;j++)rb[j]=t.v[nS*U+j]+STEP;add(cost,t.mask,10+n,i,0,0,t.o);}});
  auto slot=[&](int w,int op,long base,function<int(int,int)> f){un(w,[&,op,base](int i){T t=P[i];int m=t.mask|KEY|WX;if((t.mask&KEY)||!okJ(cost,m,t.o)||!(t.fl&4)||t.sp)return;int U=UU[t.o];rb=buf+nS*U;for(int s=0;s<nS;s++)for(int u=0;u<U;u++){int z=t.v[s*U+u];buf[s*U+u]=z&&S[s].fk?f(s,z):0;}for(int j=0;j<2*U;j++)rb[j]=t.v[nS*U+j]+base;add(cost,m,op,i,0,0,t.o);});};
  if(has(slots,"o"))slot(56,12,KR-STEP,[&](int s,int z){return val[z].k==INT?K(s,max(val[z].a,0)+(val[z].a<0?9:0),-1,S[s].ex,S[s].cred):0;});
  if(has(slots,"d"))slot(56,13,KR-STEP,[&](int s,int z){return val[z].k==INT?K(s,-1,max(val[z].a,0)+(val[z].a<0?9:0),S[s].ex,S[s].cred):0;});
  if(has(slots,"l"))slot(56,14,KR-STEP,[&](int s,int z){return lst(val[z].k)?K(s,-1,-1,z,S[s].cred):0;});
  if(has(slots,"w"))slot(25,15,KR-5*STEP-34435,[&](int s,int z){return val[z].k==DC?K(s,-1,val[z].a,val[z].b,S[s].cred):0;});
  if(pick)un(48+hc,[&](int i){T t=P[i];int m=t.mask|KEY|WX;if((t.mask&KEY)||t.o||!okJ(cost,m,0)||!(t.fl&1)||t.sp)return;for(int k=0;k<3;k++){rb=buf+nS;long c0=0;for(int s=0;s<nS;s++){CST=0;int z=0;if(S[s].fk){z=app(t.v[s],S[s].cred,s);if(z)z=app(z,val[val[S[s].w].b].b,s);}
     buf[s]=z?K(s,k==2?S[s].tag:-1,k==1?S[s].tag:-1,S[s].ex,z):0;if(s==0)c0=CST;}rb[0]=t.v[nS]+KR-599260+hr+4*STEP+10*STEP+36192+c0;rb[1]=0;add(cost,m,16+k,i,0,0,0);}});
  // (case fs (\ w ex A)), with w only or both named
  un(26,[&](int i){T t=P[i];int m=(t.mask&~WX)|FS|WXL;if(!(t.mask&WX)||!okJ(cost,m,t.o))return;int U=UU[t.o];rb=buf+nS*U;for(int j=0;j<nS*U;j++)buf[j]=t.v[j];for(int j=0;j<2*U;j++)rb[j]=t.v[nS*U+j]+4*STEP;add(cost,m,7,i,0,0,t.o);});
  if(eta)un(22,[&](int i){T t=P[i];int m=(t.mask&~WX)|FS|WXL;if(!(t.fl&1)||t.o||!okJ(cost,m,t.o))return;rb=buf+nS;for(int s=0;s<nS;s++){CST=0;buf[s]=S[s].fk?app(t.v[s],S[s].ex,s):0;if(s<2)rb[s]=rat(t,s,0)+3*STEP+CST;}add(cost,m,21,i,0,0,0);});
  for(int ca=14;ca<=cost-14&&!stop;ca++){ if(now()-T0>TL){stop=true;break;}
   int cb=cost-ca;
   // application, and a constr with two fields
   for(int o1=0;o1<3;o1++)for(int o2=0;o2<3;o2++){if(o1+o2==3)continue;int o=max(o1,o2);if(o&&cost>CO)continue;L&X=lv[o1][ca],&Y=lv[o2][cb];int cap=o?JO:JM;
    for(G&g:X.g){if(!(g.fl&3))continue;for(KG&kg:Y.k){if(g.mj+kg.mj>cap)continue;if(!o&&!((g.fl&1&&takes(g.e0,kg.k0))||(g.fl&2&&takes(g.e1,kg.k1))))continue;for(G&h:kg.g){if(g.mj+h.mj>cap)break;bool f0=g.fl&1&&h.fl&4,f1=g.fl&2&&h.fl&8;if(!f0&&!f1)continue;if(!o){bool k0=val[g.e0].k==KON,k1=val[g.e1].k==KON;if((f0&&k0&&(h.e0==S[0].M||h.e0==S[0].Ml||(h.e0==S[0].hash&&!NOINFO)))||(f1&&k1&&(h.e1==ST1||h.e1==S[1].stD))){cut[6]++;continue;}if((!f0||(k0&&(h.fl&1||val[h.e0].k==SUM)))&&(!f1||(k1&&(h.fl&2||val[h.e1].k==SUM)))){cut[6]++;continue;}f0=f0&&app(g.e0,h.e0,0);f1=f1&&app(g.e1,h.e1,1);if(!f0&&!f1)continue;}
      for(int i=g.lo;i<g.hi;i++){E&e=X.v[i];if(e.J+h.mj>cap)break;if(!(e.fl&3))continue;for(int j=h.lo;j<h.hi;j++){E&d=Y.v[j];if(e.J+d.J>cap)break;int m=e.mask|d.mask;if(both(e.mask,d.mask)||!((e.fl&1&&d.fl&4)||(e.fl&2&&d.fl&8))||cost-B0(m)>cap)continue;
        T&F=P[e.id],&A=P[d.id];if(!pre(F,A,cost,m,o,STEP))continue;if(fill(F,A,o,STEP,[](int f,int a,int s){return app(f,a,s);}))add(cost,m,1,e.id,d.id,0,o);if(stop)break;}if(stop)break;}if(stop)break;}if(stop)break;}if(stop)break;}}
   // case with one good branch: (S B), (S B error), (S error B)
   for(int md=0;md<3;md++){int cb=cost-ca-(md==0?2:7);if(cb<14)continue;for(int o1=0;o1<3;o1++)for(int o2=0;o2<3;o2++){if(o1+o2==3)continue;int o=max(o1,o2);if(o&&cost>CO)continue;L&X=lv[o1][ca],&Y=lv[o2][cb];int cap=(o?JO:JM)-(md?7:2);
    for(G&g:X.g)for(int i=g.lo;i<g.hi;i++){E&e=X.v[i];if(e.J>cap)break;if(P[e.id].op>=10&&P[e.id].op<=11&&P[e.id].o==0&&md==0)continue;int U1=UU[o1];bool any=false;int e0=0,e1=0;for(int gg=0;gg<2;gg++){bool all=true;for(int s=0;s<nP&&all;s++)if(gg?S[s].R:S[s].A){bool y=false;for(int u=0;u<U1;u++)y|=P[e.id].v[s*U1+u]&&idx(P[e.id].v[s*U1+u])==(md==2);all&=y;}any|=all;(gg?e1:e0)=all;}if(!any)continue;
     if(md){bool w=false;for(int s=0;s<nS&&!w;s++)for(int u=0;u<U1;u++){int q=P[e.id].v[s*U1+u];if(q&&idx(q)!=(md==2)&&idx(q)>=0){w=true;break;}}if(!w)continue;}
     bool p0=!o&&e0&&pushes(P[e.id].v[0]),p1=!o&&e1&&pushes(P[e.id].v[1]);
     for(KG&kg:Y.k){if(e.J+kg.mj>cap)continue;if(!o&&!((e0&&(kg.k0&63)&&(!p0||fnk(kg.k0)))||(e1&&(kg.k1&63)&&(!p1||fnk(kg.k1)))))continue;for(G&h:kg.g){if(e.J+h.mj>cap)break;bool f0=e0&&h.fl&4,f1=e1&&h.fl&8;if(!f0&&!f1)continue;if(!o){int b[2];if(f0){b[0]=b[1]=h.e0;f0=kase(er[P[e.id].v[0]],2-(md==0),b,0);}if(f1){b[0]=b[1]=h.e1;f1=kase(er[P[e.id].v[1]],2-(md==0),b,1);}if(!f0&&!f1)continue;}
      for(int j=h.lo;j<h.hi;j++){E&d=Y.v[j];if(e.J+d.J>cap)break;int m=e.mask|d.mask;if(both(e.mask,d.mask)||cost-B0(m)>cap+(md?7:2))continue;T&F=P[e.id],&A=P[d.id];if(!pre(F,A,cost,m,o,STEP))continue;
       if(fill(F,A,o,STEP,[&](int f,int a,int s){if(!f)return 0;int b[2]={a,0};if(md==2)swap(b[0],b[1]);return kase(f,md?2:1,b,s);}))add(cost,m,md==0?2:md==1?8:9,e.id,d.id,0,o);if(stop)break;}if(stop)break;}if(stop)break;}if(stop)break;}}}
   if(big){int cb=cost-ca-11;if(cb>=14)for(E&e:lv[0][ca].v)for(E&d:lv[0][cb].v){if(e.J+d.J+11>JM)continue;int m=e.mask|d.mask;if(both(e.mask,d.mask)||cost-B0(m)>JM)continue;T&F=P[e.id],&A=P[d.id];if(!pre(F,A,cost,m,0,STEP))continue;if(fill(F,A,0,STEP,[&](int f,int a,int s){return f&&a?mk(SUM,0,mk(CONS,f,mk(CONS,a,-1)),1):0;}))add(cost,m,22,e.id,d.id,0,0);}}
   // both ways on the redeemer's fields
   for(int et=0;et<=(eta?1:0);et++){int cb=cost-ca-(et?19:23);if(cb<14)continue;for(E&e:side_[0][ca]){if(et&&!(e.fl&1))continue;if(e.J-1>JM)break;for(E&d:side_[1][cb]){if(e.J+d.J-1-(et?4:0)>JM)break;int m=((e.mask|d.mask)&~WX)|FS|WXL;if(d.mask&WX||both(e.mask,d.mask)||cost-B0(m)>JM)continue;T&F=P[e.id],&A=P[d.id];
      long ra=F.v[nS]+(et?3:4)*STEP,rr=A.v[nS+1]+2*STEP;if(!cheap(cost,m,ra,rr)){cutp++;continue;}rb=buf+nS;for(int s=0;s<nS;s++){CST=0;buf[s]=S[s].fk?(et?app(F.v[s],S[s].ex,s):F.v[s]):A.v[s];if(s==0)rb[0]=ra+CST;}rb[1]=rr;add(cost,m,et?20:6,e.id,d.id,0,0);if(stop)break;}if(stop)break;}}
   // both ways by a term that differs between the paths
   int cs=ca;if(cost-cs<27)continue;int rest=cost-cs+1;
   for(E&x:lv[0][cs].v){if(stop)break;T X=P[x.id];if((X.fl&12)!=12||X.mask&WX||(X.fl&3))continue;int ia=-2,ir=-2;for(int s=0;s<nP;s++){int&r=S[s].A?ia:ir;int y=idx(X.v[s]);if(r==-2)r=y;else if(r!=y)r=-1;}if(!((ia==0&&ir==1)||(ia==1&&ir==0)))continue;
     bool np=true;u64 key=77;for(int s=0;s<nS;s++){if(X.v[s]&&idx(X.v[s])<2&&pushes(X.v[s]))np=false;key=(key^(X.v[s]?idx(X.v[s])+2:1))*1099511628211ull;key^=key>>31;}
     int sb=ia==0?0:1,sC=1-sb;const vector<E>*LB,*LC;static vector<vector<int>> dummy;
     auto lists=[&](int side,int which,int q)->const vector<E>&{ // the terms of one size for one branch, equal ones on that branch's cases merged
      if(!np||cs>60)return side_[side][q];auto&c=pc[which][key];if(c.empty())c.resize(700);auto&l=c[q];if(!l.empty()||side_[side][q].empty())return l;
      unordered_map<u64,VI> sn;for(E&e:side_[side][q]){T&t=P[e.id];u64 h=5;for(int s=0;s<nS;s++){int y=X.v[s]?idx(X.v[s]):-1;if(y!=which)continue;h=(h^(unsigned)er[t.v[s]])*1099511628211ull;h^=h>>29;}bool d=false;int sc=side;for(int k:sn[h]){T&r=P[k];if(r.cost>t.cost||r.cost-B0(r.mask)>e.J||r.v[nS+sc]>t.v[nS+sc]||!leq(r.v[sc],t.v[sc]))continue;bool eq=true;for(int s=0;s<nS&&eq;s++)if(X.v[s]&&idx(X.v[s])==which&&er[r.v[s]]!=er[t.v[s]])eq=false;if(eq){d=true;break;}}if(!d){sn[h].push_back(e.id);l.push_back(e);}}return l;};
     for(int cb=14;cb<=rest-14&&!stop;cb++){int cc=rest-cb;if(side_[sb][cb].empty()||side_[sC][cc].empty())continue;if(x.J+side_[sb][cb][0].J+side_[sC][cc][0].J-1>JM)continue;const vector<E>&lb=lists(sb,0,cb);const vector<E>&lc=lists(sC,1,cc);if(lb.empty()||lc.empty())continue;
      for(const E&b:lb){if(x.J+b.J+lc[0].J-1>JM)break;if(both(x.mask,b.mask))continue;T&B=P[b.id];int pb[64];CST=0;long rB=0;bool ok=true;for(int s=0;s<nS;s++){int y=X.v[s]?idx(X.v[s]):-1;if(y!=0){pb[s]=0;continue;}if(np)pb[s]=B.v[s];else{CST=0;int q[2]={B.v[s],0};pb[s]=kase(X.v[s],2,q,s);if(s<2)rB=CST;}if(s<nP&&!pb[s]){ok=false;break;}}if(!ok)continue;rB+=B.v[nS+sb];
       for(const E&c:lc){if(x.J+b.J+c.J-1>JM)break;int m=x.mask|b.mask|c.mask;if(cost-B0(m)>JM||both(x.mask|b.mask,c.mask)||c.id==b.id)continue;T&C=P[c.id];long r[2];r[sb]=X.v[nS+sb]+rB+STEP;r[sC]=X.v[nS+sC]+C.v[nS+sC]+STEP;if(!cheap(cost,m,r[0],r[1])){cutp++;continue;}
        rb=buf+nS;ok=true;for(int s=0;s<nS;s++){int y=X.v[s]?idx(X.v[s]):-1;if(y==1){int q[2]={0,C.v[s]};CST=0;buf[s]=np||!pushes(X.v[s])?C.v[s]:kase(X.v[s],2,q,s);if(s<2)r[sC]+=CST;if(s<nP&&!buf[s]){ok=false;break;}}else buf[s]=pb[s];}if(!ok){ndead++;continue;}rb[0]=r[0];rb[1]=r[1];add(cost,m,3,x.id,b.id,c.id,0);if(stop)break;}if(stop)break;}}}
   // the same with a named value deciding
   for(int o=1;o<3;o++)if(cost<=CO)for(size_t k=0;k<by[o][cs].size()&&!stop;k++){int si=by[o][cs][k];T X=P[si];int U=UU[o];if((X.fl&12)!=12||X.mask&(WX|SIG)||JJ(si)>JO)continue;
     for(int cb=14;cb<=rest-14;cb++){int cc=rest-cb;for(int o1=0;o1<=o;o1+=o)for(E&b:lv[o1][cb].v){if(JJ(si)+b.J-1>JO||b.mask&SIG)continue;for(int o2=0;o2<=o;o2+=o)for(E&c:lv[o2][cc].v){if(JJ(si)+b.J+c.J-1>JO||c.mask&SIG||c.id==b.id)continue;int m=X.mask|b.mask|c.mask;if(cost-B0(m)>JO||both(b.mask,c.mask))continue;T&B=P[b.id],&C=P[c.id];
       rb=buf+nS*U;for(int s=0;s<nS;s++)for(int u=0;u<U;u++){int q[2]={vat(B,s,u),vat(C,s,u)},x=vat(X,s,u);CST=0;int r=x?kase(x,2,q,s):0;buf[s*U+u]=r;if(s<2){int y=x?idx(x):0;rb[s*U+u]=CST+STEP+rat(X,s,u)+(y==1?rat(C,s,u):rat(B,s,u));}}add(cost,m,3,si,b.id,c.id,o);if(stop)break;}}}}
  }
  if(cost%25==0)fprintf(stderr,"cost %d: %zu terms, %zu+%zu open, %ld tried, %zu values, %.0f s\n",cost,P.size(),count_if(P.begin(),P.end(),[](T&t){return t.o==1;}),count_if(P.begin(),P.end(),[](T&t){return t.o==2;}),tried,val.size(),now()-T0);
 }
 if(const char*g=getenv("GREP"))for(size_t i=0,k=0;i<P.size()&&k<25;i++){string x=txt(i);if(x.find(g)!=string::npos){k++;printf("%d J%d fl%d r %.1f %.1f %s\n",P[i].cost,JJ(i),P[i].fl,P[i].o?0:P[i].v[nS]/1e4,P[i].o?0:P[i].v[nS+1]/1e4,x.c_str());}}
 if(getenv("SHOW")){int h[24]={0};for(T&t:P)h[t.op]++;for(int i=0;i<23;i++)fprintf(stderr,"op%d:%d ",i,h[i]);fprintf(stderr,"\n");int sq=0;for(T&t:P)sq+=t.sp;fprintf(stderr,"split %d\n",sq);for(int i=0;i<atoi(getenv("SHOW"));i++){int j=(rand()*32768ll+rand())%P.size();if(P[j].cost<env("MINC",0)){i--;continue;}printf("%d J%d fl%d sp%d %s\n",P[j].cost,JJ(j),P[j].fl,P[j].sp,txt(j).c_str());}}
 fprintf(stderr,"looked at only %ld, replaced %ld, dead %ld, cut by price %ld, split on one path %ld, function on one path %ld, comparison that never varies %ld, idle %ld, branches of two kinds %ld, constr %ld, thrown away %ld, tag compared or start counted %ld, choice always the same %ld\n%s: %zu terms, %zu values, %ld tried, %.1f s\n",nlast,nkill,ndead,cutp,cut[0],cut[1],cut[2],cut[3],cut[4],cut[5],cut[6],cut[7],cut[8],stop?(spst?"STOPPED on a hit that is wrong elsewhere":bigmem?"STOPPED on memory":P.size()>MAXP?"STOPPED on terms":"STOPPED on time"):"complete",P.size(),val.size(),tried,now()-T0);
}
