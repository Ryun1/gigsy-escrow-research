// joins.cpp: every last expression of the escrow up to a given number of join bits, bottom up, equal tables merged.
// usage: joins JMAX MODE(0 map used once, 1 map named) SECONDS [split: own=winner's address chosen inside the payment]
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
using namespace std; typedef vector<int> VI; typedef unsigned long long u64;
enum{ERR,INT,BOOL,UNIT,CONS,NIL,PAIR,DC,DM,DI,DB,SUM,PB,TAB,KON};
struct V{int k,a,b; bool operator==(const V&o)const{return k==o.k&&a==o.a&&b==o.b;}};
struct H{size_t operator()(const V&v)const{return (v.k*1000003ull)^(v.a*0x9E3779B97F4A7C15ull)^(v.b*0xC2B2AE3D27D4EB4Full);}};
vector<V> val; unordered_map<V,int,H> ids; vector<VI> tabs; map<VI,int> tabid;
int mk(int k,int a=0,int b=0){V v{k,a,b};auto it=ids.find(v);if(it!=ids.end())return it->second;int i=val.size();val.push_back(v);ids[v]=i;return i;}
int cons(int h,int t){return mk(CONS,h,t);} int NILv; int pr(int a,int b){return mk(PAIR,a,b);} int I(int n){return mk(INT,n);}
int dc(int t,int fs){return mk(DC,t,fs);}
struct Sc{int tag,fk,wk,paid,nm,st,dl,sig; bool A,R; VI u; int fs,ex,w,cred,hash,cre,dlL,M,Ml,bnd,stD,closed,KK,KT,TK;};
vector<Sc> S; int nS,nU=0;
const char*bn[]={"#equalsData","#lessThanEqualsInteger","#lessThanInteger","#unIData","#unMapData","#headList","#tailList","#chooseList","#ifThenElse","#nullList","#dropList","#unConstrData","#sndPair","#fstPair","O","#constrData","#mkCons","#equalsInteger","#subtractInteger","#addInteger","KEYOF","OW","OB"};
int ar[]={2,2,2,1,1,1,1,3,3,1,2,1,1,1,2,2,2,2,2,2,1,1,1};
int app(int f,int a,int s);
bool isD(int k){return k>=DC&&k<=DB;} bool isF(int v){int k=val[v].k;return k==PB||k==TAB||k==KON;}
int run(int b,int*x,int s){V p=val[x[0]],q=ar[b]>1?val[x[1]]:V{0,0,0};
 switch(b){
 case 0:return isD(p.k)&&isD(q.k)?mk(BOOL,x[0]==x[1]):0;
 case 1:return p.k==INT&&q.k==INT?mk(BOOL,p.a<=q.a):0; case 2:return p.k==INT&&q.k==INT?mk(BOOL,p.a<q.a):0;
 case 3:return p.k==DI?I(p.a):0; case 4:return p.k==DM?p.a:0;
 case 5:return p.k==CONS?p.a:0; case 6:return p.k==CONS?p.b:0;
 case 7:return p.k==NIL?x[1]:p.k==CONS?x[2]:0; case 8:return p.k==BOOL?(p.a?x[1]:x[2]):0;
 case 9:return p.k==NIL?mk(BOOL,1):p.k==CONS?mk(BOOL,0):0;
 case 10:{if(p.k!=INT||(q.k!=CONS&&q.k!=NIL))return 0;int l=x[1];for(int i=0;i<p.a&&val[l].k==CONS;i++)l=val[l].b;return l;}
 case 11:return p.k==DC?pr(I(p.a),p.b):0; case 12:return p.k==PAIR?p.b:0; case 13:return p.k==PAIR?p.a:0;
 case 14:{if(q.k!=DC||val[q.b].k!=CONS)return 0;int h=val[q.b].a,t=val[q.b].b;int f=app(x[0],h,s);return f?app(f,t,s):0;}
 case 15:return p.k==INT&&p.a>=0&&(q.k==NIL||(q.k==CONS&&isD(val[q.a].k)))?dc(p.a,x[1]):0;
 case 16:return isD(p.k)&&(q.k==NIL||(q.k==CONS&&isD(val[q.a].k)))?cons(x[0],x[1]):0;
 case 17:return p.k==INT&&q.k==INT?mk(BOOL,p.a==q.a):0; case 18:return p.k==INT&&q.k==INT?I(p.a-q.a):0; case 19:return p.k==INT&&q.k==INT?I(p.a+q.a):0;
 case 20:return S[s].fk&&x[0]==S[s].cred?S[s].KK:0;
 case 21:{if(!S[s].fk)return 0;int f=app(x[0],S[s].cred,s);return f?app(f,val[val[S[s].w].b].b,s):0;}
 case 22:{int l=val[S[s].bnd].b;if(val[l].k!=CONS)return 0;int f=app(x[0],val[l].a,s);return f?app(f,val[l].b,s):0;}
 }return 0;}
int HOLES=0,TIES=1;bool MOREB=false,PICK=false;
bool fits(int b,int n,int a){V p=val[a];switch(b){case 0:return isD(p.k)&&p.k!=DM;case 1:case 2:return p.k==INT;case 17:case 18:case 19:return p.k==INT;case 7:return n||p.k==CONS||p.k==NIL;case 8:return n||p.k==BOOL;
 case 10:return n?p.k==CONS||p.k==NIL:p.k==INT;case 14:return n?p.k==DC:isF(a);case 21:case 22:return isF(a);case 15:return n?p.k==CONS||p.k==NIL:p.k==INT;case 16:return n?p.k==CONS||p.k==NIL:isD(p.k);}return true;}
int app(int f,int a,int s){if(!f||!a)return 0;V v=val[f];if(v.k==KON)return v.a;
 if(v.k==TAB){auto&u=S[s].u;for(int i=0;i<(int)u.size();i++)if(u[i]==a)return tabs[v.a][i];return 0;}
 if(v.k!=PB)return 0;int x[3],n=0;for(int l=v.b;l>=0;l=val[l].b)x[n++]=val[l].a;if(!fits(v.a,n,a))return 0;reverse(x,x+n);x[n++]=a;
 if(n==ar[v.a])return run(v.a,x,s);return mk(PB,v.a,mk(CONS,a,v.b));}
int kase(int v,int n,const int*b,int s){V p=val[v];int i=-1;int x[2],m=0;
 switch(p.k){case INT:i=p.a;break;case BOOL:i=p.a;if(n>2)return 0;break;case UNIT:i=0;if(n>1)return 0;break;
 case CONS:i=0;x[m++]=p.a;x[m++]=p.b;break;case NIL:i=1;break;case PAIR:if(n>1)return 0;i=0;x[m++]=p.a;x[m++]=p.b;break;
 case SUM:i=p.a;x[m++]=p.b;break;default:return 0;}
 if(i<0||i>=n)return 0;int r=b[i];for(int j=0;j<m&&r;j++)r=app(r,x[j],s);return r;}
enum{SIG=1,ST=2,US=4,UD=8,UM=16,CMP=32,EQ=64,CRE=128,DL=256,TAG=512,FS=1024,WXL=2048,KEY=4096,WX=8192,CR=16384};
int bs[]={65,56,15,15,15,15,15,16,16,16,16,8,14,0,56}; int base(int m){int r=0;for(int i=0;i<15;i++)if(m>>i&1)r+=bs[i];return r;}
int BASE[1<<15];
struct T{int cost,mask,op,a,b,c;bool open;int*v;unsigned fl;bool sp;int kd;};
long cut[12],ndead=0; // fl: 1 fn on award,2 fn on refund,4 ok on award,8 ok on refund
vector<T> P; vector<string> nm; vector<vector<int>> by[2]; unordered_map<u64,vector<int>> seen; int JM,LIM=6; VI ga,gr; double T0,TL; int fam=0,SL=2,JO=17,CO=120; bool std_=false; long tried=0;
double now(){return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();}
string txt(int i,int d=0){T&t=P[i];auto x=[&](int j){return txt(j);};switch(t.op){case 0:return nm[t.a];case 1:return "["+x(t.a)+" "+x(t.b)+"]";case 2:return "(case "+x(t.a)+" "+x(t.b)+")";
 case 3:return "(case "+x(t.a)+" "+x(t.b)+" "+x(t.c)+")";case 4:return "(\\ x "+x(t.a)+")";case 5:return "(\\ _ "+x(t.a)+")";case 6:return "(case fs (\\ w ex "+x(t.a)+") "+x(t.b)+")";case 7:return "(case fs (\\ w ex "+x(t.a)+"))";
 case 8:return "(case "+x(t.a)+" "+x(t.b)+" error)";case 9:return "(case "+x(t.a)+" error "+x(t.b)+")";case 10:return "(constr 0 "+x(t.a)+")";case 11:return "(constr 1 "+x(t.a)+")";}return "?";}
set<string> out; int extra=0; FILE*fo;
void accept(const T&t,int id){ if(t.mask&WX)return;
 for(int cls=0;cls<3;cls++){if((cls==1)!=(fam==1))continue;bool ok=true;string hl;int nh=0;for(int s=0;s<nS&&ok;s++){V p=val[t.v[s]];bool g=S[s].A||S[s].R,y=false;
   if(cls==0)y=(p.k==BOOL||p.k==INT||p.k==UNIT)&&p.a==0;else if(cls==1)y=((p.k==BOOL||p.k==INT)&&p.a==1)||p.k==NIL;else y=p.k!=ERR;
   if(y!=g){if(g||++nh>HOLES)ok=false;else hl+=(hl.empty()?"":",")+to_string(s);}}
  if(ok){int e=cls==0?16:cls==1?21:18;int tot=t.cost+e+extra;fprintf(fo,"%d %s%s\n",1118+tot,HOLES?("{"+hl+"} ").c_str():"",(cls==0?"(case "+txt(id)+" unit)":cls==1?"(case "+txt(id)+" error unit)":"[(\\ _ unit) "+txt(id)+"]").c_str());fflush(fo);}}}
bool mode0ok=true;int buf[4096];int KD=1;
bool live(int v){while(v&&val[v].k==KON)v=val[v].a;if(!v)return false;if(val[v].k==TAB){for(int x:tabs[val[v].a])if(live(x))return true;return false;}return true;}
set<string> BAN={"KEYOF","OW","OB","#equalsData","#lessThanEqualsInteger","#lessThanInteger","#unIData","#nullList","#unConstrData","#sndPair","#fstPair","#constrData","#mkCons","#equalsInteger","#subtractInteger","#addInteger"};
int add(int cost,int mask,int op,int a,int b,int c,bool open){ // vector in buf
 if(open&&(cost-BASE[mask]>JO||cost>CO))return -1; tried++; int n=open?nS*nU:nS; unsigned fl=0; auto chk=[&](VI&g,int okb,int fnb){if(!open){bool ok=true,fn=true;for(int s:g){if(!live(buf[s]))ok=false;else if(!isF(buf[s]))fn=false;}if(ok){fl|=okb;if(fn)fl|=fnb;}}
   else{for(int u=0;u<nU;u++){}bool ok=true,fn=true;for(int s:g){bool any=false,af=false;for(int u=0;u<nU;u++)if(int v=buf[s*nU+u];live(v)){any=true;if(isF(v))af=true;}ok&=any;fn&=af;}if(ok){fl|=okb;if(fn)fl|=fnb;}}};
 chk(ga,4,1);chk(gr,8,2); auto bare=[&](int i){T&t=P[i];return t.op==0&&BAN.count(nm[t.a]);};
 if(op>=2&&op!=4){if((op!=8&&op!=9&&op!=2&&op!=3&&bare(a))||((op==2||op==3||op==6||op==8||op==9)&&bare(b))||(op==3&&bare(c)))return -1;}
 if(op==1&&bare(b))return -1; if(op==2&&P[a].op>=10)return -1;
 if(op==1&&!MOREB&&P[b].op==0&&nm[P[b].a]=="tag"&&((P[a].op==0&&nm[P[a].a].substr(0,5)=="#less")||(P[a].op==1&&P[P[a].a].op==0&&nm[P[P[a].a].a].substr(0,5)=="#less")))return -1;
 if(open&&op){bool dep=false;for(int s=0;s<nS&&!dep;s++)for(int u=1;u<nU;u++)if(S[s].u[u]&&buf[s*nU+u]!=buf[s*nU]){dep=true;break;}if(!dep)return -1;}
 bool sp=op==3||op==6;if(op&&op!=3&&op!=6){sp|=P[a].sp;if(op==1||op==2||op==8||op==9)sp|=P[b].sp;}if(op==3)sp|=P[a].sp;if(!(fl&12)||(sp&&(fl&12)!=12))return -1;if(op==1&&P[a].op==5)return -1; if((mask&WX)&&!(fl&4))return -1;
 // (g) a function on one path only; (d) three idle lambdas; (a) a comparison that never varies; (c) in rule above
 if(sp&&((fl&3)==1||(fl&3)==2)){cut[0]++;return -1;}
 if(op==3||op==6){int U=open?nU:1;int x=0,y=0;for(int u=0;u<U&&!x;u++)x=buf[ga[0]*U+u];for(int u=0;u<U&&!y;u++)y=buf[gr[0]*U+u];while(x&&y&&val[x].k==KON&&val[y].k==KON){x=val[x].a;y=val[y].a;}
  if(x&&y&&isF(x)!=isF(y)){cut[3]++;return -1;} if(x&&x==y&&op==3&&!open){} }
 if(op==1&&!open)for(int g=0;g<2;g++){int r=buf[(g?gr:ga)[0]];if(!r||val[r].k!=BOOL)continue;bool t=false,f=false;for(int s=0;s<nS;s++)if((S[s].fk==0)==(g==1)&&buf[s]&&val[buf[s]].k==BOOL)(val[buf[s]].a?t:f)=true;if(!(t&&f)){cut[4]++;return -1;}}
 int kd=0;if(op==5){kd=P[a].kd+1;if(kd>KD||P[a].op==10||P[a].op==11){cut[1]++;return -1;}}
 if((op==10||op==11)&&((fl&3)||P[a].sp||P[a].op>=10)){cut[1]++;return -1;}
 if(op==1){bool t=false,f=false,o=false;for(int i=0;i<n&&!o;i++)if(buf[i]){V p=val[buf[i]];if(p.k==BOOL)(p.a?t:f)=true;else o=true;}if(!o&&!(t&&f)){cut[2]++;return -1;}}
 u64 h=1469598103934665603ull+open;for(int i=0;i<n;i++)h=(h^buf[i])*1099511628211ull^(h>>29);
 auto&l=seen[h];int J=cost-BASE[mask];int same=0;for(int i:l){T&t=P[i];if(t.open==open&&t.sp<=sp&&!((t.mask&WX)&&!(mask&WX))&&(t.cost<cost||(t.cost==cost&&t.cost-BASE[t.mask]<=J))&&!memcmp(t.v,buf,n*4)){if(t.cost<cost||++same>=TIES)return -1;}}
 T t{cost,mask,op,a,b,c,open,(int*)malloc(n*4),fl,sp,kd};memcpy(t.v,buf,n*4);int id=P.size();P.push_back(t);l.push_back(id);
 if((int)by[open].size()<=cost)by[open].resize(cost+1);by[open][cost].push_back(id); if(!open)accept(P[id],id); return id;}
struct E{int J,mask,id;unsigned fl;};vector<E> co[2][400],side_[2][400];
inline int JJ(int i){return P[i].cost-BASE[P[i].mask];}
inline int at(const T&t,int s,int u){return t.open?t.v[s*nU+u]:t.v[s];}
bool okJ(int cost,int mask){return cost-BASE[mask]<=JM+SL||(PICK&&cost<=76&&!(mask&~UM));}
int CAP;
void leaf(const char*n,int cost,int mask,function<int(int)> f){nm.push_back(n);for(int s=0;s<nS;s++)buf[s]=f(s);add(cost,mask,0,nm.size()-1,0,0,false);}
inline bool early(bool sp){ if(!mode0ok)return true;bool a=live(buf[0])&&live(buf[1])&&live(buf[2])&&live(buf[3]),r=live(buf[4])&&live(buf[5])&&live(buf[6]);return sp?a&&r:a||r;}
void tryapp(int f,int a){T&F=P[f],&A=P[a];if(!((F.fl&1&&A.fl&4)||(F.fl&2&&A.fl&8)))return;int c=F.cost+A.cost,m=F.mask|A.mask;if(!okJ(c,m))return;bool o=F.open||A.open;if(o&&(c-BASE[m]>JO||c>CO))return;
 int U=o?nU:1;for(int s=0;s<nS;s++){if(s==7&&!o&&!early(F.sp||A.sp)){ndead++;return;}for(int u=0;u<U;u++)buf[s*U+u]=app(at(F,s,u),at(A,s,u),s);}add(c,m,1,f,a,0,o);}
int idx(int v){V p=val[v];switch(p.k){case INT:return p.a;case BOOL:return p.a;case UNIT:return 0;case CONS:return 0;case NIL:return 1;case PAIR:return 0;case SUM:return p.a;}return -1;}
int main(int c,char**v){JM=atoi(v[1]);int mode=atoi(v[2]);TL=atof(v[3]);bool pick=c>4&&string(v[4])=="pick";PICK=pick;bool rawst=c>5&&string(v[5])=="bnd";fam=getenv("LT")?1:0;std_=getenv("STD");MOREB=getenv("MORE");if(getenv("TIES"))TIES=atoi(getenv("TIES"));if(getenv("HOLES"))HOLES=atoi(getenv("HOLES"));if(getenv("KD"))KD=atoi(getenv("KD"));if(getenv("SL"))SL=atoi(getenv("SL"));if(getenv("JO"))JO=atoi(getenv("JO"));if(getenv("CO"))CO=atoi(getenv("CO"));fo=fopen(v[c-1],"w");
 val.push_back({ERR,0,0});NILv=mk(NIL);
 string dr=getenv("DROP")?getenv("DROP"):"";auto has=[&](const char*x){return dr.find(x)!=string::npos;};
 auto sc=[&](int tag,int fk,int wk,int paid,int nmap,int st,int dl,int sig){if((has("single")&&nmap==2&&!(tag==1&&fk==0))||(has("poster")&&wk==2)||(has("tag")&&tag!=(fk?0:1)))return;Sc x{tag,fk,wk,paid,nmap,st,dl,sig};
  x.A=sig&&tag==0&&fk==1&&wk==0&&paid&&nmap==1;x.R=sig&&tag==1&&fk==0&&st>-1000&&st>dl;
  x.cre=mk(DB,1);x.hash=mk(DB,wk==2?1:2);x.cred=dc(wk==1,cons(x.hash,NILv));x.w=dc(0,cons(x.cred,cons(dc(1,NILv),NILv)));int extraD=mk(DB,9);
  x.ex=fk==2?cons(extraD,NILv):NILv;x.fs=fk?cons(x.w,x.ex):NILv;x.dlL=cons(mk(DI,dl),NILv);
  int red=dc(tag,x.fs),own=dc(1,cons(mk(DB,7),NILv)),own2=dc(1,cons(mk(DB,8),NILv));int t=nmap==2?cons(pr(own2,red),NILv):NILv;x.Ml=cons(pr(own,red),t);x.M=mk(DM,x.Ml);
  x.stD=st>-1000?mk(DI,st):0;x.bnd=st>-1000?dc(1,cons(x.stD,NILv)):dc(0,NILv);x.closed=cons(dc(1,NILv),NILv);
  auto pay=[&](int p,int q){return fk&&paid&&p==0&&((q==0&&fk==1)||((q==1||q==2)&&fk==2))?x.hash:0;};int kt=wk==1;x.KK=pay(kt,kt);x.TK=pay(tag,kt);x.KT=pay(kt,tag);
  VI u={x.M,x.Ml,t,x.dlL,val[x.dlL].a,I(dl),NILv,x.cre,mk(BOOL,0),mk(BOOL,1)};
  if(st>-1000)for(int i:{x.stD,I(st),val[x.bnd].b})u.push_back(i);u.push_back(pr(I(st>-1000),val[x.bnd].b));if(fk){u.push_back(x.hash);if(PICK){u.push_back(x.cred);u.push_back(val[val[x.w].b].b);}}
  if(getenv("CASES"))fprintf(stderr,"case %zu: tag %d, %d fields, winner %s%s, %d redeemers, start %d, deadline %d%s\n",S.size(),tag,fk,wk==0?"key":wk==1?"script":"poster",paid?"":" unpaid",nmap,st,dl,sig?"":", unsigned");
  VI q;for(int i:u)if(find(q.begin(),q.end(),i)==q.end())q.push_back(i);x.u=q;nU=max(nU,(int)q.size());S.push_back(x);};
 const int NO=-5000;
 for(int st:{NO,100,200})sc(0,1,0,1,1,st,100,1); sc(0,1,0,1,1,1,0,1); // awards that must pass
 sc(1,0,0,1,1,200,100,1);sc(1,0,0,1,2,200,100,1);sc(1,0,0,1,2,0,-5,1);  // refunds that must pass
 sc(1,0,0,1,1,NO,100,1);sc(1,0,0,1,2,50,100,1);sc(1,0,0,1,1,100,100,1);sc(1,0,0,1,1,0,1,1); // refund too early or without a start
 for(int st:{NO,200}){sc(0,0,0,1,1,st,100,1);sc(2,0,0,1,1,st,100,1);sc(0,0,0,1,2,st,100,1);}sc(0,0,0,1,1,1,0,1);sc(0,0,0,1,1,50,100,1); // no field, wrong tag
 for(int st:{NO,200,50})sc(1,1,0,1,1,st,100,1);sc(2,1,0,1,1,NO,100,1);sc(2,1,0,1,1,200,100,1);sc(1,1,0,1,2,200,100,1);sc(1,1,0,1,1,1,0,1); // one field, wrong tag
 for(int st:{NO,200,50})sc(0,1,0,1,2,st,100,1);sc(0,1,0,1,2,0,1,1);sc(0,1,0,1,2,1,0,1); // two redeemers
 sc(0,1,2,1,1,NO,100,1);sc(0,1,2,1,1,200,100,1);sc(0,1,0,0,1,NO,100,1);sc(0,1,1,1,1,200,100,1); // winner the poster, unpaid, a script
 for(int t:{0,1,2})for(int wk:{0,1})sc(t,2,wk,1,1,wk?200:NO,100,1);sc(1,2,0,1,1,200,100,1); // more fields
 if(!mode){sc(0,1,0,1,1,200,100,0);sc(1,0,0,1,1,200,100,0);}
 nS=S.size();for(auto&s:S)s.u.resize(nU,0);for(int s=0;s<nS;s++){if(S[s].A)ga.push_back(s);if(S[s].R)gr.push_back(s);}
 for(int m=0;m<(1<<15);m++)BASE[m]=base(m);T0=now();fprintf(stderr,"%d cases, %d values\n",nS,nU);if(nS*nU>4096)return 1;
 by[0].resize(400);by[1].resize(400);
 if(mode){extra=69;leaf("m",16,0,[&](int s){return S[s].M;});}else leaf("SIG",65,SIG,[&](int s){return S[s].sig?S[s].M:0;});
 leaf("tag",16,TAG,[&](int s){return I(S[s].tag);});leaf("fs",16,FS,[&](int s){return S[s].fs;});leaf("cre",16,CRE,[&](int s){return S[s].cre;});leaf("dl",16,DL,[&](int s){return S[s].dlL;});
 leaf("START",71,ST|US,[&](int s){return S[s].stD?I(val[S[s].stD].a):0;});if(std_||rawst)leaf("STARTDATA",56,ST,[&](int s){return S[s].stD;});
 if(rawst){leaf("OB",32,ST,[&](int s){return mk(PB,22,-1);});leaf("[#unConstrData bnd]",31,ST,[&](int s){return pr(I(S[s].stD!=0),val[S[s].bnd].b);});}if(getenv("LISTS"))leaf("nil",16,0,[&](int s){return NILv;});if(getenv("LISTS"))leaf("closed",16,0,[&](int s){return S[s].closed;});
 if(getenv("MORE"))leaf("unit",14,0,[&](int s){return mk(UNIT);});if(!fam||getenv("MORE"))leaf("false",15,0,[&](int s){return mk(BOOL,0);});if(fam||getenv("MORE"))leaf("true",15,0,[&](int s){return mk(BOOL,1);});if(getenv("MORE"))leaf("0",22,0,[&](int s){return I(0);});if(getenv("MORE"))leaf("1",22,0,[&](int s){return I(1);});
 if(!pick){leaf("KEYkk",14,KEY|WX,[&](int s){return S[s].KK;});leaf("KEYtk",14,KEY|WX,[&](int s){return S[s].TK;});leaf("KEYkt",14,KEY|WX,[&](int s){return S[s].KT;});}
 else{leaf("KEYOF",14,KEY|WX,[&](int s){return mk(PB,20,-1);});leaf("CRED",56,CR|WX,[&](int s){return S[s].fk?S[s].cred:0;});leaf("OW",32,CR|WX,[&](int s){return S[s].fk?mk(PB,21,-1):0;});}
 leaf("ex",16,WX,[&](int s){return S[s].fk?S[s].ex:0;});
 {int co[]={15,15,15,15,15,19,19,23,19,19,19,15,23,23,16,15,19,15,15,15},ms[]={EQ,CMP,CMP,UD,UM};for(int b=0;b<20;b++)if(b!=(fam?1:2)&&(getenv("MORE")||!(b==15||b>=17))&&!(b>=11&&b<=14)&&(getenv("LISTS")||b!=16))leaf(bn[b],co[b],b<5?ms[b]:0,[&](int s){return mk(PB,b,-1);});leaf("#unIData",15,US,[&](int s){return mk(PB,3,-1);});}
 {nm.push_back("x");for(int s=0;s<nS;s++)for(int u=0;u<nU;u++)buf[s*nU+u]=S[s].u[u];add(16,0,0,nm.size()-1,0,0,true);}
 int TOT=JM+298-16-(mode?69:0)+(pick?56:0);if(pick)extra-=56;
 bool stop=false;
 for(int cost=14;cost<=TOT&&!stop;cost++){CAP=PICK&&cost<=76?62:JM+SL;
  for(int q=(cost==14?0:cost-1);q<cost;q++){for(int o=0;o<2;o++){auto&c=co[o][q];c.clear();for(int i:by[o][q])c.push_back({JJ(i),P[i].mask,i,P[i].fl|(P[i].sp?16u:0u)});stable_sort(c.begin(),c.end(),[](const E&a,const E&b){return a.J<b.J;});}
   for(int p=0;p<2;p++){auto&c=side_[p][q];c.clear();for(int o=0;o<2;o++)for(E&e:co[o][q])if((e.fl&(p?8:4))&&!(e.fl&16)&&!(e.mask&SIG))c.push_back(e);stable_sort(c.begin(),c.end(),[](const E&a,const E&b){return a.J<b.J;});}}
  // unary: all with argument cost smaller
  auto un=[&](int w,function<void(int)> f){int a=cost-w;if(a>=14)for(int o=0;o<2;o++)for(size_t k=0;k<by[o][a].size();k++)f(by[o][a][k]);};
  un(4,[&](int i){T t=P[i];if(!okJ(cost,t.mask))return;int U=t.open?nU:1;for(int j=0;j<nS*U;j++)buf[j]=mk(KON,t.v[j]);add(cost,t.mask,5,i,0,0,t.open);
    if(t.open){int*tmp=t.v;VI r(nS);for(int s=0;s<nS;s++){VI x(tmp+s*nU,tmp+s*nU+nU);auto it=tabid.find(x);int id;if(it==tabid.end()){id=tabs.size();tabs.push_back(x);tabid[x]=id;}else id=it->second;r[s]=mk(TAB,id);}memcpy(buf,r.data(),nS*4);add(cost,t.mask,4,i,0,0,false);}});
  un(14,[&](int i){T t=P[i];if(!okJ(cost,t.mask))return;int U=t.open?nU:1;for(int n=0;n<(getenv("MORE")?2:1);n++){for(int j=0;j<nS*U;j++)buf[j]=t.v[j]?mk(SUM,n,t.v[j]):0;add(cost,t.mask,10+n,i,0,0,t.open);}});
  un(26,[&](int i){T t=P[i];int m=(t.mask&~WX)|FS|WXL;if(!(t.mask&WX)||!okJ(cost,m))return;int U=t.open?nU:1;for(int s=0;s<nS;s++)for(int u=0;u<U;u++)buf[s*U+u]=S[s].fk?t.v[s*U+u]:0;add(cost,m,7,i,0,0,t.open);});
  // application, case with one good branch, both-ways case on fs
  for(int ca=14;ca<=cost-14&&!stop;ca++)for(int o=0;o<2;o++)for(size_t k=0;k<by[o][ca].size();k++){int f=by[o][ca][k];if(now()-T0>TL){stop=true;break;}
   T F=P[f];int JF=F.cost-BASE[F.mask];
   if(F.fl&3){int cb=cost-ca;for(int q=0;q<2;q++)for(E&e:co[q][cb]){if(JF+e.J>CAP)break;if(!((F.fl&1&&e.fl&4)||(F.fl&2&&e.fl&8))||!okJ(cost,F.mask|e.mask))continue;tryapp(f,e.id);}}
   // F as scrutinee
   for(int md=0;md<3;md++){int cb=cost-ca-(md==0?2:7);if(cb<14)continue; // one branch; (S B error); (S error B)
    bool any=false;for(auto g:{&ga,&gr}){bool all=true;for(int s:*g){bool y=false;for(int u=0;u<(F.open?nU:1);u++)y|=idx(at(F,s,u))==(md==2);all&=y;}any|=all;}if(!any)continue;
    if(md==1&&false)continue;
    for(int q=0;q<2;q++)for(E&e:co[q][cb]){int bi=e.id;if(JF+e.J+(md?7:2)>CAP)break;if(!okJ(cost,F.mask|e.mask))continue;T&B=P[bi];int m=F.mask|B.mask;if(!okJ(cost,m))continue;bool op=F.open||B.open;if(op&&(cost-BASE[m]>JO||cost>CO))continue;int U=op?nU:1;
     bool dead=false;for(int s=0;s<nS&&!dead;s++){if(s==7&&!op&&!early(F.sp||B.sp)){dead=true;ndead++;break;}for(int u=0;u<U;u++){int b[2]={at(B,s,u),0};if(md==2)swap(b[0],b[1]);int S0=at(F,s,u);buf[s*U+u]=S0?kase(S0,md?2:1,b,s):0;}}if(dead)continue;
     if(md){bool w=false;for(int s=0;s<nS&&!w;s++)for(int u=0;u<U;u++){int S0=at(F,s,u);if(S0&&idx(S0)!=(md==2)){w=true;break;}}if(!w)break;}
     add(cost,m,md==0?2:md==1?8:9,f,bi,0,op);}}
   if((F.fl&4)){int cb=cost-ca-23;if(cb>=14&&!F.sp&&!(F.mask&SIG))for(E&e:side_[1][cb]){int bi=e.id;if(JF+e.J-1>JM+SL)break;if(cost-BASE[((F.mask|e.mask)&~WX)|FS|WXL]>JM+SL)continue;T&B=P[bi];if(B.mask&WX||!(B.fl&8)||F.sp||B.sp||(F.mask|B.mask)&SIG)continue;int m=((F.mask|B.mask)&~WX)|FS|WXL;if(!okJ(cost,m))continue;bool op=F.open||B.open;if(op&&(cost-BASE[m]>JO||cost>CO))continue;int U=op?nU:1;
     for(int s=0;s<nS;s++)for(int u=0;u<U;u++)buf[s*U+u]=S[s].fk?at(F,s,u):at(B,s,u);add(cost,m,6,f,bi,0,op);}}
  }
  // two good branches: scrutinee splits the paths
  for(int cs=16;cs<=cost-27&&!stop;cs++)for(int o=0;o<(cost<=CO?2:1);o++)for(size_t k=0;k<by[o][cs].size();k++){int si=by[o][cs][k];T X=P[si];if(now()-T0>TL){stop=true;break;}if((X.fl&12)!=12||X.mask&WX)continue;
   int U0=X.open?nU:1;auto side=[&](VI&g){int r=-2;for(int s:g){if(X.open){int e=-1;for(int u=0;u<U0;u++){int y=idx(at(X,s,u));if(y>=0&&e<0)e=y;}if(r==-2)r=e;else if(r!=e)r=-1;}else{int y=idx(X.v[s]);if(r==-2)r=y;else if(r!=y)r=-1;}}return r;};
   int ia=side(ga),ir=side(gr);bool sp=X.open?true:(ia==0&&ir==1)||(ia==1&&ir==0);if(!sp)continue;
   auto sideok=[&](int bi,bool aw){if(X.open||P[bi].open)return true;for(int s:aw?ga:gr){int b[2]={P[bi].v[s],P[bi].v[s]};if(!live(kase(X.v[s],2,b,s)))return false;}return true;};unordered_map<int,bool> okc;bool nopush=!X.open;if(!X.open)for(int s=0;s<7;s++){int k=val[X.v[s]].k;if(k==CONS||k==SUM||k==PAIR)nopush=false;}
   int rest=cost-cs+1;for(int cb=14;cb<=rest-14;cb++){int cc=rest-cb;int JX=JJ(si);auto go=[&](E&eb,int sb,int sc){int bi=eb.id;int J2=JX+eb.J-1;int m1=X.mask|eb.mask;
     for(E&ec:(X.open?co[sc]:side_[sc])[cc]){if(J2+ec.J>JM+SL)break;int m=m1|ec.mask;if(cost-BASE[m]>JM+SL||ec.id==bi)continue;int ci=ec.id;if(!nopush){auto it=okc.find(ci);if(it==okc.end())it=okc.emplace(ci,sideok(ci,ia!=0)).first;if(!it->second)continue;}T&C=P[ci],&B=P[bi];if(X.open&&(ec.mask&SIG))continue;bool op=X.open||B.open||C.open;if(op&&(cost-BASE[m]>JO||cost>CO))continue;int U=op?nU:1;
      for(int s=0;s<nS;s++)for(int u=0;u<U;u++){int b[2]={at(B,s,u),at(C,s,u)};int S0=at(X,s,u);buf[s*U+u]=S0?kase(S0,2,b,s):0;}
      add(cost,m,3,si,bi,ci,op);}};
    if(X.open){for(int p=0;p<2;p++)for(E&eb:co[p][cb]){if(JX+eb.J-3>JM+SL)break;if(!(eb.mask&SIG))for(int q=0;q<2;q++)go(eb,p,q);}}else for(E&eb:side_[ia==0?0:1][cb]){if(JX+eb.J-3>JM+SL)break;if(!nopush&&!sideok(eb.id,ia==0))continue;go(eb,0,ia==0?1:0);}}}
  if(P.size()>4500000)stop=true;
  if(cost%20==0)fprintf(stderr,"cost %d: %zu terms, %zu open, %ld tried, %.0f s\n",cost,P.size(),(size_t)count_if(P.begin(),P.end(),[](T&t){return t.open;}),tried,now()-T0);
 }
 if(const char*g=getenv("GREP"))for(size_t i=0,k=0;i<P.size()&&k<25;i++){string x=txt(i);if(x.find(g)!=string::npos){k++;printf("%d J%d %s\n",P[i].cost,P[i].cost-BASE[P[i].mask],x.c_str());}}
 if(getenv("SHOW"))for(int i=0;i<40;i++){int j=rand()%P.size();printf("%d J%d fl%u %s\n",P[j].cost,P[j].cost-BASE[P[j].mask],P[j].fl,txt(j).c_str());}
 fprintf(stderr,"dead %ld ",ndead);fprintf(stderr,"cuts %ld %ld %ld\n",cut[0],cut[1],cut[2]);fprintf(stderr,"%s: %zu terms, %ld tried, %.1f s\n",stop?"STOPPED on time":"complete",P.size(),tried,now()-T0);
}
