// Exhaustive search by flat size for terms reaching the start time. Costs: var 12, lam/app/error 4, builtin 7+4*forces(+4 tag)=11/15/19,
// case 5+n, constr 13+n, bool 11, unit 10, int 18. Leaves out delay/force (nothing in scope is delayed) and other constants.
#include <vector>
#include <deque>
#include <string>
#include <map>
#include <tuple>
#include <algorithm>
#include <functional>
#include <fstream>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
struct Dt; typedef const Dt* DP; struct Dt{int k; long t; vector<DP> f;};           // 0 constr 1 list 2 int 3 bytes
static bool eq(DP a,DP b){if(a==b)return 1;if(a->k!=b->k||a->t!=b->t||a->f.size()!=b->f.size())return 0;for(size_t i=0;i<a->f.size();i++)if(!eq(a->f[i],b->f[i]))return 0;return 1;}
static DP mk(int k,long t,vector<DP> f={}){return new Dt{k,t,f};}
enum K{VAR,LAM,APP,CASE,BI,ERR,CON,CONSTR};
enum B{HEAD,TAIL,DROP,CONS,UNC,CD,UNL,UNM,UNI,EQD,FST,SND,NULLL,LTE,LISTD,IDATA,NB};
static const char*BN[]={"headList","tailList","dropList","mkCons","unConstrData","constrData","unListData","unMapData","unIData","equalsData","fstPair","sndPair","nullList","lessThanEqualsInteger","listData","iData"};
static int BC[]={15,15,15,15,11,11,11,11,11,11,19,19,15,11,11,11}, AR[]={1,1,2,2,1,2,1,1,1,2,1,1,1,2,1,1};
struct T{uint8_t k; uint8_t n; short i; const T*a[4];};
struct Env; struct V; typedef const V* VP; typedef const Env* EP;
struct Env{VP v; EP n;};
struct V{int k; long i; DP d; vector<DP> l; const T*t; EP e; vector<VP> as;}; // 0 data 1 int 2 list 3 pair(i,l) 4 bool 5 unit 6 closure 7 builtin 8 constr
static deque<V> hv; static deque<Env> he; static int fuel;
static VP nv(V v){hv.push_back(v);return &hv.back();}
static VP ap(VP f,VP x); static VP ev(const T*t,EP e);
static VP vd(DP d){return nv({0,0,d});} static VP vi(int k,long i){return nv({k,i});} static VP vl(vector<DP> l){return nv({2,0,0,l});}
static VP bi(int b,const vector<VP>&a){
#define N(j,K0) if(a[j]->k!=K0) return 0
 switch(b){
 case HEAD: N(0,2); return a[0]->l.empty()?0:vd(a[0]->l[0]);
 case TAIL: N(0,2); if(a[0]->l.empty())return 0; return vl(vector<DP>(a[0]->l.begin()+1,a[0]->l.end()));
 case DROP: {N(0,1);N(1,2); long n=max(0L,a[0]->i); if(n>=(long)a[1]->l.size())return vl({}); return vl(vector<DP>(a[1]->l.begin()+n,a[1]->l.end()));}
 case CONS: {N(0,0);N(1,2); vector<DP> l=a[1]->l; l.insert(l.begin(),a[0]->d); return vl(l);}
 case UNC: N(0,0); if(a[0]->d->k)return 0; return nv({3,a[0]->d->t,0,a[0]->d->f});
 case CD: N(0,1);N(1,2); if(a[0]->i<0)return 0; return vd(mk(0,a[0]->i,a[1]->l));
 case UNL: N(0,0); if(a[0]->d->k!=1)return 0; return vl(a[0]->d->f);
 case UNM: return 0;
 case UNI: N(0,0); if(a[0]->d->k!=2)return 0; return vi(1,a[0]->d->t);
 case EQD: N(0,0);N(1,0); return vi(4,eq(a[0]->d,a[1]->d));
 case FST: N(0,3); return vi(1,a[0]->i); case SND: N(0,3); return vl(a[0]->l);
 case NULLL: N(0,2); return vi(4,a[0]->l.empty());
 case LTE: N(0,1);N(1,1); return vi(4,a[0]->i<=a[1]->i);
 case LISTD: N(0,2); return vd(mk(1,0,a[0]->l)); case IDATA: N(0,1); return vd(mk(2,a[0]->i));} return 0;}
static int depth_=0;
static VP ap(VP f,VP x){ if(!f||!x||--fuel<0)return 0;
 if(f->k==6){he.push_back({x,f->e});return ev(f->t,&he.back());}
 if(f->k==7){vector<VP> a=f->as;a.push_back(x);if((int)a.size()==AR[f->i])return bi(f->i,a);V v{7,f->i};v.as=a;return nv(v);} return 0;}
static VP ev(const T*t,EP e){ if(--fuel<0||depth_>400)return 0; struct G{G(){depth_++;}~G(){depth_--;}}g;
 switch(t->k){
 case VAR:{EP p=e;for(int i=t->i;i--;)p=p->n;return p->v;}
 case LAM:{V v{6};v.t=t->a[0];v.e=e;return nv(v);}
 case APP:{VP f=ev(t->a[0],e);if(!f)return 0;VP x=ev(t->a[1],e);return ap(f,x);}
 case BI:return nv({7,t->i}); case ERR:return 0; case CON:return vi(t->n,t->i);
 case CONSTR:{V v{8,t->i};for(int j=0;j<t->n;j++){VP x=ev(t->a[j],e);if(!x)return 0;v.as.push_back(x);}return nv(v);}
 case CASE:{VP s=ev(t->a[0],e);if(!s)return 0;long b;vector<VP> as;int nb=t->n;
  if(s->k==1)b=s->i;else if(s->k==4)b=s->i;else if(s->k==5)b=0;
  else if(s->k==2){if(s->l.empty())b=1;else{b=0;as={vd(s->l[0]),vl(vector<DP>(s->l.begin()+1,s->l.end()))};}}
  else if(s->k==3){b=0;as={vi(1,s->i),vl(s->l)};if(nb>1)return 0;} else if(s->k==8){b=s->i;as=s->as;} else return 0;
  if(b<0||b>=nb)return 0;VP f=ev(t->a[1+b],e);for(VP x:as){f=ap(f,x);if(!f)return 0;}return f;}} return 0;}
static string show(const T*t,int d,const vector<string>&nm){ string s; switch(t->k){
 case VAR:return t->i<d?"v"+to_string(d-1-t->i):nm[t->i-d]; case LAM:return "(\\ v"+to_string(d)+" "+show(t->a[0],d+1,nm)+")";
 case APP:return "["+show(t->a[0],d,nm)+" "+show(t->a[1],d,nm)+"]"; case BI:return string("#")+BN[t->i]; case ERR:return "error"; case CON:return t->n==4?(t->i?"true":"false"):t->n==5?"unit":to_string(t->i);
 case CONSTR:s="(constr "+to_string(t->i);for(int j=0;j<t->n;j++)s+=" "+show(t->a[j],d,nm);return s+")";
 case CASE:s="(case";for(int j=0;j<=t->n;j++)s+=" "+show(t->a[j],d,nm);return s+")";}return s;}
static deque<T> pool; static const T* nt(T t){pool.push_back(t);return &pool.back();}
static int nsc; static int must; static int NOB=0; typedef vector<const T*> L; static map<tuple<int,int,int>,L> memo;
// terms of exact size s under d binders; r=1: mentions scope variable `must`; r=0: doesn't
static const L& gen(int s,int d,int r){ auto key=make_tuple(s,d,r);auto it=memo.find(key);if(it!=memo.end())return it->second; L o;
 if(s==12){ if(r){if(must>=0)o.push_back(nt({VAR,0,(short)(d+must)}));} else for(int i=0;i<d+nsc;i++)if(i-d!=must)o.push_back(nt({VAR,0,(short)i})); }
 if(!r){ for(int b=0;b<NB;b++)if(BC[b]==s)o.push_back(nt({BI,0,(short)b})); if(s==4)o.push_back(nt({ERR}));
  if(s==11){o.push_back(nt({CON,4,0}));o.push_back(nt({CON,4,1}));} if(s==10)o.push_back(nt({CON,5,0})); if(s==18)for(int i=0;i<8;i++)o.push_back(nt({CON,1,(short)i})); }
 if(s>4&&d<5)for(auto b:gen(s-4,d+1,r))o.push_back(nt({LAM,1,0,{b}}));
 auto prod=[&](int k,int idx,int parts,int rest,int nbr){ // all splits of `rest` into `parts` terms
  function<void(int,int,int,T)> go=[&](int j,int left,int seen,T cur){
   if(j==parts){ if(!left&&seen==r)o.push_back(nt(cur)); return; }
   for(int q=4;q<=left-4*(parts-1-j);q++){ if(j==parts-1&&q!=left)continue; for(int z=0;z<=r;z++)for(auto x:gen(q,d,z)){
     if(k==APP&&j==0&&(x->k==ERR||x->k==CON||x->k==CONSTR))continue; if(j==0&&k==CASE&&(x->k==LAM||x->k==BI||x->k==ERR))continue; if(k==APP&&j==1&&x->k==ERR)continue;
     T c=cur;c.a[j]=x;go(j+1,left-q,seen|z,c);} } };
  T c{(uint8_t)k,(uint8_t)nbr,(short)idx};go(0,rest,0,c);};
 if(s>=12)prod(APP,0,2,s-4,0);
 for(int n=1;n<=2;n++)if(s>=5+n+8)prod(CASE,0,1+n,s-5-n,n);
 for(int n=1;n<=2;n++)if(s>=13+n+4*n)for(int i=0;i<2;i++)prod(CONSTR,i,n,s-13-n,n);
 return memo[key]=move(o);}
// tiny reader for helpers, prefix form: V i | L b | A f x | C n s b.. | B name | E | K kind val | X tag n ..
static const T* rd(istream&f){string w;f>>w;T t{};auto c=[&](int j){t.a[j]=rd(f);};
 if(w=="V"){int i;f>>i;t.k=VAR;t.i=i;}else if(w=="L"){t.k=LAM;c(0);}else if(w=="A"){t.k=APP;c(0);c(1);}
 else if(w=="C"){int n;f>>n;t.k=CASE;t.n=n;for(int j=0;j<=n;j++)c(j);}else if(w=="E")t.k=ERR;
 else if(w=="B"){string b;f>>b;t.k=BI;for(int i=0;i<NB;i++)if(b==BN[i])t.i=i;} return nt(t);}
int main(int c,char**v){ string mode=v[1];int maxs=atoi(v[2]); ifstream f("helpers.txt"); 
 const T*to=rd(f),*tf=rd(f),*ts=rd(f);
 deque<Env> keep; EP envs[2]; DP goalS[2],goalD[2],goalBT[2],goalC[2]; vector<string> nm; VP rangeV[2],wV[2];
 for(int q=0;q<2;q++){ long st=1000+q*77,dl=500-q*901; DP key=mk(3,71+q),wk=mk(3,90+q),TT=mk(0,1),FF=mk(0,0);
  DP bt=mk(0,1,{mk(2,st)}),range=mk(0,0,{mk(0,0,{bt,TT}),mk(0,0,{mk(0,2),TT})}); DP dat=mk(0,0,{key,mk(2,dl)}),opt=mk(0,0,{dat}),own=mk(0,0,{mk(3,5),mk(2,3+q)}),red=mk(0,1);
  DP money=mk(1,9),out=mk(0,0,{mk(0,0,{mk(0,1,{mk(3,6)}),FF}),money,mk(0,2,{dat}),TT}),ins=mk(1,0,{mk(0,0,{own,out})}),info=mk(0,1,{own,opt});
  vector<DP> txf={ins,mk(1,0),mk(1,0),mk(2,200),mk(1,0),mk(1,0),mk(1,0),range,mk(1,0,{key}),mk(1,0,{info,red})}; DP tx=mk(0,0,txf);
  auto tail=[](vector<DP> l,int n){return vector<DP>(l.begin()+n,l.end());}; DP cred=mk(0,q,{wk}),w=mk(0,0,{cred,TT});
  EP e=0; vector<pair<string,VP>> sc; auto push=[&](string n,VP x){keep.push_back({x,e});e=&keep.back();nm.insert(nm.begin(),n);}; if(q)nm.clear();
  fuel=1000; push("open",ev(to,e)); VP fst=ev(tf,e),sr=0; if(mode!="H")push("first",fst); push("search",ev(ts,e));
  if(mode!="H"){ push("ins",vd(ins));push("txr",vl(tail(txf,1)));push("cr",vl({red,info}));push("red",vd(red));push("more",vl({info}));push("own",vd(own));push("opt",vl({opt}));
   push("poster",vd(key));push("dl",vl({mk(2,dl)}));push("nil",vl({}));push("g",vl(tail(txf,8)));push("tag",vi(1,1));push("range",vd(range)); }
  envs[q]=e;goalS[q]=mk(2,st);goalD[q]=mk(2,dl);goalBT[q]=bt;goalC[q]=cred;rangeV[q]=vd(range);wV[q]=vd(w); }
 nsc=nm.size(); auto idx=[&](string s){return int(find(nm.begin(),nm.end(),s)-nm.begin());};
 size_t h0=hv.size(),e0=he.size(); auto reset=[&]{hv.resize(h0);he.resize(e0);fuel=400;};
 if(mode!="H"){ // S: anything that is, or holds in one step, the start; D: the deadline as an integer
  must=idx(mode=="S"?"range":v[3]); long tot=0; map<string,int> seen;
  for(int s=12;s<=maxs;s++){ auto&l=gen(s,0,1); tot+=l.size(); map<string,vector<const T*>> hit;
   for(auto t:l){ string r[2]; for(int q=0;q<2;q++){reset();VP x=ev(t,envs[q]);if(!x)break; DP g=mode=="S"?goalS[q]:goalD[q];
      if(x->k==0&&eq(x->d,g))r[q]="data"; else if(x->k==1&&x->i==g->t)r[q]="int"; else if((x->k==2||x->k==3)&&x->l.size()&&eq(x->l[0],g))r[q]=x->k==2?"list":"pair"; else if(x->k==0&&eq(x->d,goalBT[q]))r[q]="boundtype"; else break;}
     if(r[0]!=""&&r[0]==r[1])hit[r[0]].push_back(t);}
   printf("size %d: %zu terms",s,l.size()); for(auto&h:hit){printf("  %s x%zu",h.first.c_str(),h.second.size());if(seen[h.first]++<2)for(size_t i=0;i<min<size_t>(3,h.second.size());i++)printf("\n     %s: %s",h.first.c_str(),show(h.second[i],0,nm).c_str());} puts(""); fflush(stdout);}
  printf("total %ld\n",tot);
 } else { // H: every helper body up to maxs; cheapest chain range->start and w->credential using it, against first
  must=-100; long tot=0; int best=1e9; struct St{VP x[2];int c;string p;};
  for(int s=4;s<=maxs;s++){ auto&l=gen(s,0,0); tot+=l.size(); for(auto t:l){ if(t->k==CON||t->k==ERR)continue; hv.resize(h0);he.resize(e0);fuel=400;VP H0=ev(t,envs[0]),H1=ev(t,envs[1]);if(!H0||!H1||(H0->k!=6&&H0->k!=7))continue; VP H[2]={H0,H1};
     VP op[2],fr[2]; for(int q=0;q<2;q++){EP e=envs[q];op[q]=e->n->v;}
     size_t h1=hv.size(),e1=he.size();
     auto chain=[&](VP*from,int goal,int lim){ // Dijkstra-ish breadth by cost over unary uses
       vector<St> fr{{{from[0],from[1]},12,"x"}}; int bst=1e9; string bp; for(size_t i=0;i<fr.size()&&i<400;i++){ St a=fr[i]; bool ok=1;
          for(int q=0;q<2;q++){VP x=a.x[q]; if(goal==0)ok&=x->k==0&&eq(x->d,goalS[q]); else ok&=x->k==3&&eq(mk(0,x->i,x->l),goalC[q]);}
          if(ok&&a.c<bst){bst=a.c;bp=a.p;} if(a.c>=lim)continue;
          for(int o=0;o<8;o++){ static int oc[]={16,15,25,19,32,32,18,48}; static const char*on[]={"H","unConstrData","case(\\_ headList)","headList","[open H]","[H H]","case H","[open [open H]]"}; if(a.c+oc[o]>lim)continue; St b;b.c=a.c+oc[o];bool g=1;
            for(int q=0;q<2&&g;q++){VP x=a.x[q],y=0;fuel=300; if(o==0)y=ap(H[q],x);else if(o==1)y=bi(UNC,{x});else if(o==2)y=x->k==3?bi(HEAD,{vl(x->l)}):0;else if(o==3)y=bi(HEAD,{x});
              else if(o==4)y=ap(ap(op[q],H[q]),x);else if(o==5)y=ap(ap(H[q],H[q]),x);else if(o==6)y=x->k==3?ap(ap(H[q],vi(1,x->i)),vl(x->l)):x->k==2&&x->l.size()?ap(ap(H[q],vd(x->l[0])),vl(vector<DP>(x->l.begin()+1,x->l.end()))):0; else y=ap(ap(op[q],ap(op[q],H[q])),x);
              if(!y)g=0;b.x[q]=y;} if(!g)continue; b.p=string(on[o])+" "+a.p; fr.push_back(b);} } return make_pair(bst,bp);};
     int lim=best<1e9?best-s-8-28:120; if(lim<28)continue; auto R=chain(rangeV,0,min(lim,110)); if(R.first>=1000){hv.resize(h1);continue;}
     auto A=chain(wV,1,83); int a=min(A.first,83); int total=s+8+R.first+a; // 83 = without the helper: [unConstrData [open (\c _ c) w]]
     if(total<=best){best=total;printf("total %d = body %d + 8 + start %d + credential %d: H=%s | %s | %s\n",total,s,R.first,a,show(t,0,nm).c_str(),R.second.c_str(),A.first<1000?A.second.c_str():"inline");fflush(stdout);}
   } printf("size %d done, %zu bodies\n",s,l.size());fflush(stdout);} printf("total %ld\n",tot);} }
