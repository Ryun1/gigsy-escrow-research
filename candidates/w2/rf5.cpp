// rf CASES PROGRAM.tok list                      every subterm: number, bits, text
// rf CASES PROGRAM.tok REGION:EXTRA[:KEEP..] ..      all ways to fill REGION with at most (its own bits - kept bits + EXTRA) new bits; each KEEP subterm is free once.
// The machine stops at a hole and resumes there for each filling. Own work, shares no code with x8's refill. EXTRA >= 0 must find the original: its own control.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>
#include <set>
#include <map>
#include <ctime>
using namespace std; typedef uint64_t H; typedef int64_t L; typedef string S;
static char*AR,*AP,*AE; template<class T> T*al(size_t n=1){ AP=(char*)(((uintptr_t)AP+7)&~7ull); T*p=(T*)AP; AP+=sizeof(T)*n; if(AP>AE){fprintf(stderr,"arena full\n");exit(9);} return p; }
static H mix(H a,H b){ a^=b+0x9e3779b97f4a7c15ull+(a<<12)+(a>>4); a*=0xff51afd7ed558ccdull; a^=a>>33; a*=0xc4ceb9fe1a85ec53ull; a^=a>>29; return a; }
struct D; struct Cell{D*h;Cell*t;H x;}; struct PC{D*a,*b;PC*t;H x;};
struct D{char k;L i;Cell*l;PC*m;H x;}; // k: C I B L M
static H lh(Cell*c){return c?c->x:77;}
Cell*cons(D*h,Cell*t){Cell*c=al<Cell>();c->h=h;c->t=t;c->x=mix(h->x,lh(t));return c;}
D*mkd(char k,L i,Cell*l,PC*m,H extra){D*d=al<D>();d->k=k;d->i=i;d->l=l;d->m=m;d->x=mix(mix(k,k=='C'||k=='I'?(H)i:extra),k=='M'?(m?m->x:78):lh(l));return d;}
enum VK:uint8_t{INT,BYT,BOO,UNI,DAT,LD,LP,PIL,PDD,CLO,BIN,CON,THK};
struct V{VK k;int a;union{L i;void*p;};};
struct N;struct Env{int id;V v;Env*n;}; struct Clo{N*b;Env*e;int id;}; struct Args{V v;Args*n;}; struct Pil{L t;Cell*l;}; struct Pdd{D*a,*b;};
enum NK:uint8_t{VAR,LAM,APP,CAS,BI,KC,ERR,CTR,Q,KEEP};
struct N{NK k;int a;int n;N**c;V v;int lb;int idx;}; // a: var id, lam id, builtin, constr tag, keep number; KEEP alias in v.p
enum B{headList,tailList,dropList,mkCons,nullList,ifThenElse,chooseList,unConstrData,unListData,unMapData,unIData,unBData,constrData,listData,iData,equalsData,equalsInteger,lessThanInteger,lessThanEqualsInteger,equalsByteString,addInteger,subtractInteger,NB};
const char*BN[]={"headList","tailList","dropList","mkCons","nullList","ifThenElse","chooseList","unConstrData","unListData","unMapData","unIData","unBData","constrData","listData","iData","equalsData","equalsInteger","lessThanInteger","lessThanEqualsInteger","equalsByteString","addInteger","subtractInteger"};
int BA[]={1,1,2,2,1,3,3,1,1,1,1,1,2,1,1,2,2,2,2,2,2,2}, BC[]={15,15,15,15,15,15,19,11,11,11,11,11,11,11,11,11,11,11,11,11,11,11};
static V mk(VK k,L i=0,int a=0){V v;v.k=k;v.a=a;v.i=i;return v;} static V mp(VK k,void*p,int a=0){V v;v.k=k;v.a=a;v.p=p;return v;}
enum FK:uint8_t{ARG,FUN,AV,CS,CA};
struct F{FK k;N*n;Env*e;V v;F*x;int i;Args*as;};
static F*push(FK k,F*x){F*f=al<F>();f->k=k;f->x=x;return f;}
// ---- builtin application; returns false on failure
static bool prim(int b,V*a,V&r){ auto I=[&](int j){return a[j].k==INT;}; auto DD=[&](int j){return a[j].k==DAT;}; auto LL=[&](int j){return a[j].k==LD;};
 switch(b){
 case headList: if(LL(0)&&a[0].p){r=mp(DAT,((Cell*)a[0].p)->h);return 1;} if(a[0].k==LP&&a[0].p){PC*c=(PC*)a[0].p;Pdd*q=al<Pdd>();q->a=c->a;q->b=c->b;r=mp(PDD,q);return 1;} return 0;
 case tailList: if(LL(0)&&a[0].p){r=mp(LD,((Cell*)a[0].p)->t);return 1;} if(a[0].k==LP&&a[0].p){r=mp(LP,((PC*)a[0].p)->t);return 1;} return 0;
 case dropList: if(!I(0)||a[0].i>4000000)return 0; if(LL(1)){Cell*c=(Cell*)a[1].p;for(L n=a[0].i;n>0&&c;n--)c=c->t;r=mp(LD,c);return 1;} if(a[1].k==LP){PC*c=(PC*)a[1].p;for(L n=a[0].i;n>0&&c;n--)c=c->t;r=mp(LP,c);return 1;} return 0;
 case mkCons: if(DD(0)&&LL(1)){r=mp(LD,cons((D*)a[0].p,(Cell*)a[1].p));return 1;} return 0;
 case nullList: if(LL(0)||a[0].k==LP){r=mk(BOO,a[0].p==0);return 1;} return 0;
 case ifThenElse: if(a[0].k!=BOO)return 0; r=a[0].i?a[1]:a[2];return 1;
 case chooseList: if(!LL(0)&&a[0].k!=LP)return 0; r=a[0].p?a[2]:a[1];return 1;
 case unConstrData: {if(!DD(0))return 0;D*d=(D*)a[0].p;if(d->k!='C')return 0;Pil*q=al<Pil>();q->t=d->i;q->l=d->l;r=mp(PIL,q);return 1;}
 case unListData: {if(!DD(0))return 0;D*d=(D*)a[0].p;if(d->k!='L')return 0;r=mp(LD,d->l);return 1;}
 case unMapData: {if(!DD(0))return 0;D*d=(D*)a[0].p;if(d->k!='M')return 0;r=mp(LP,d->m);return 1;}
 case unIData: {if(!DD(0))return 0;D*d=(D*)a[0].p;if(d->k!='I')return 0;r=mk(INT,d->i);return 1;}
 case unBData: {if(!DD(0))return 0;D*d=(D*)a[0].p;if(d->k!='B')return 0;r=mp(BYT,d);return 1;}
 case constrData: if(I(0)&&LL(1)&&a[0].i>=0){r=mp(DAT,mkd('C',a[0].i,(Cell*)a[1].p,0,0));return 1;} return 0;
 case listData: if(LL(0)){r=mp(DAT,mkd('L',0,(Cell*)a[0].p,0,0));return 1;} return 0;
 case iData: if(I(0)){r=mp(DAT,mkd('I',a[0].i,0,0,0));return 1;} return 0;
 case equalsData: if(DD(0)&&DD(1)){r=mk(BOO,((D*)a[0].p)->x==((D*)a[1].p)->x);return 1;} return 0;
 case equalsByteString: if(a[0].k==BYT&&a[1].k==BYT){r=mk(BOO,((D*)a[0].p)->x==((D*)a[1].p)->x);return 1;} return 0;
 case equalsInteger: if(I(0)&&I(1)){r=mk(BOO,a[0].i==a[1].i);return 1;} return 0;
 case lessThanInteger: if(I(0)&&I(1)){r=mk(BOO,a[0].i<a[1].i);return 1;} return 0;
 case lessThanEqualsInteger: if(I(0)&&I(1)){r=mk(BOO,a[0].i<=a[1].i);return 1;} return 0;
 case addInteger: if(I(0)&&I(1)&&!__builtin_add_overflow(a[0].i,a[1].i,&r.i)){r.k=INT;return 1;} return 0;
 case subtractInteger: if(I(0)&&I(1)&&!__builtin_sub_overflow(a[0].i,a[1].i,&r.i)){r.k=INT;return 1;} return 0;
 } return 0; }
// ---- search state
static N*ROOT; static vector<N*> keeps; static vector<vector<int>> kfv; static vector<char> kused; static int used,budget,lbs,openq,freshid,firstfresh; static bool qerr=false; static unsigned long long fills=0,done_=0; static double tlimit; static clock_t t0;
struct St{Env*e;F*k;bool want;int ctx;}; static vector<St> snaps; static vector<int> prim_; static map<S,int> sols; static bool timeout_=false; static map<int,S> names;
static int run(N*n,Env*e,F*k,int ti); // returns outcome only when qerr/standalone: 1 unit, 0 failure; in search mode explores and returns -1
static void fill(N*n,Env*e,F*k,int ti); static void finish(bool ok,int ti); static bool eager=false,capture; static Env*capE; static F*capK; static bool captured;
static S show(N*n){ auto nm=[&](int id){auto i=names.find(id);return i==names.end()?"f"+to_string(id-firstfresh):i->second;}; switch(n->k){ case VAR:return nm(n->a); case LAM:return "(\\ "+nm(n->a)+" "+show(n->c[0])+")"; case APP:return "["+show(n->c[0])+" "+show(n->c[1])+"]"; case CAS:{S r="(case";for(int i=0;i<n->n;i++)r+=" "+show(n->c[i]);return r+")";} case BI:return S("#")+BN[n->a]; case ERR:return "error"; case Q:return n->lb==10?"unit":"error"; case CTR:{S r="(constr "+to_string(n->a);for(int i=0;i<n->n;i++)r+=" "+show(n->c[i]);return r+")";}
 case KC: return n->v.k==INT?to_string(n->v.i):n->v.k==UNI?"unit":n->v.k==BOO?(n->v.i?"true":"false"):"(data 82d87980d87a80)"; case KEEP:{S r="{"+show(keeps[n->a]);int*al=(int*)n->v.p;auto&fv=kfv[n->a];for(size_t i=0;i<fv.size();i++)r+=" "+nm(fv[i])+":="+nm(al[i]);return r+"}";} } return "?"; }
static int bitsof(N*n){ switch(n->k){case VAR:return 12;case LAM:return 4+bitsof(n->c[0]);case APP:return 4+bitsof(n->c[0])+bitsof(n->c[1]);case CAS:{int s=4+n->n;for(int i=0;i<n->n;i++)s+=bitsof(n->c[i]);return s;}case BI:return BC[n->a];case ERR:return 4;case Q:return 4;case CTR:{int s=13+n->n;for(int i=0;i<n->n;i++)s+=bitsof(n->c[i]);return s;}case KC:return n->v.k==INT?18:n->v.k==UNI?10:n->v.k==BOO?11:89;case KEEP:return 0;} return 0; }
static long LIM=6000;
#define DIE { if(standalone) return 0; finish(false,ti); return -1; }
static int run(N*n,Env*e,F*k,int ti){ bool standalone=qerr||capture; long steps=0; V v;
 ev: if(++steps>LIM) DIE
 if(capture&&n==ROOT){captured=true;capE=e;capK=k;return 2;}
 switch(n->k){
  case VAR:{Env*x=e;while(x&&x->id!=n->a)x=x->n;if(!x)DIE v=x->v;goto rt;}
  case LAM:{Clo*c=al<Clo>();c->b=n->c[0];c->e=e;c->id=n->a;v=mp(CLO,c);goto rt;}
  case APP:{F*f=push(ARG,k);f->n=n->c[1];f->e=e;k=f;n=n->c[0];goto ev;}
  case CAS:{F*f=push(CS,k);f->n=n;f->e=e;k=f;n=n->c[0];goto ev;}
  case BI:v=mp(BIN,0,n->a);goto rt; case KC:v=n->v;goto rt; case ERR:DIE
  case CTR:{if(!n->n){v=mp(CON,0,n->a);goto rt;}F*f=push(CA,k);f->n=n;f->e=e;f->i=0;f->as=0;k=f;n=n->c[0];goto ev;}
  case KEEP:{int*al_=(int*)n->v.p;auto&fv=kfv[n->a];Env*o=e;for(size_t i=0;i<fv.size();i++){Env*x=o;while(x&&x->id!=al_[i])x=x->n;if(!x)DIE Env*y=al<Env>();y->id=fv[i];y->v=x->v;y->n=e;e=y;}n=keeps[n->a];goto ev;}
  case Q: if(standalone){ if(n->lb==10){v=mk(UNI);goto rt;} return 0;} if(!eager&&k&&(k->k==CA||(k->k==FUN&&k->v.k==CLO))){Clo*t=al<Clo>();t->b=n;t->e=e;v=mp(THK,t);goto rt;} fill(n,e,k,ti); return -1; }
 frc: {Clo*t=(Clo*)v.p;n=t->b;e=t->e;goto ev;}
 rt: if(v.k==THK&&(!k||k->k==ARG||k->k==AV||k->k==CS||(k->k==FUN&&k->v.k==BIN))) goto frc;
 if(!k){ bool ok=v.k==UNI; if(standalone) return ok; finish(ok,ti); return -1; }
 switch(k->k){
  case ARG:{ if(v.k!=CLO&&v.k!=BIN) DIE F*f=push(FUN,k->x);f->v=v;n=k->n;e=k->e;k=f;goto ev;}
  case FUN:{V f=k->v;k=k->x; ap: if(f.k==CLO){Clo*c=(Clo*)f.p;Env*x=al<Env>();x->id=c->id;x->v=v;x->n=c->e;e=x;n=c->b;goto ev;}
    if(f.k!=BIN) DIE int have=0;for(Args*q=(Args*)f.p;q;q=q->n)have++; if(have+1<BA[f.a]){Args*q=al<Args>();q->v=v;q->n=(Args*)f.p;v=mp(BIN,q,f.a);goto rt;}
    V a[3];a[have]=v;Args*q=(Args*)f.p;for(int i=have-1;i>=0;i--){a[i]=q->v;q=q->n;} V r=mk(UNI);if(!prim(f.a,a,r))DIE v=r;goto rt;}
  case AV:{V x=k->v;V f=v;k=k->x;v=x;F*g=push(FUN,k);g->v=f;k=g; if(f.k!=CLO&&f.k!=BIN)DIE goto rt;}
  case CS:{N*c=k->n;Env*ce=k->e;F*x=k->x;int nb=c->n-1,b;V as[2];int na=0;
    if(v.k==BOO){if(nb>2)DIE b=v.i;}else if(v.k==UNI){if(nb!=1)DIE b=0;}else if(v.k==INT){if(v.i<0||v.i>=nb)DIE b=v.i;}
    else if(v.k==LD){if(nb>2)DIE Cell*l=(Cell*)v.p;if(l){b=0;as[0]=mp(DAT,l->h);as[1]=mp(LD,l->t);na=2;}else b=1;}
    else if(v.k==LP){if(nb>2)DIE PC*l=(PC*)v.p;if(l){b=0;Pdd*q=al<Pdd>();q->a=l->a;q->b=l->b;as[0]=mp(PDD,q);as[1]=mp(LP,l->t);na=2;}else b=1;}
    else if(v.k==PIL){if(nb!=1)DIE Pil*q=(Pil*)v.p;b=0;as[0]=mk(INT,q->t);as[1]=mp(LD,q->l);na=2;}
    else if(v.k==PDD){if(nb!=1)DIE Pdd*q=(Pdd*)v.p;b=0;as[0]=mp(DAT,q->a);as[1]=mp(DAT,q->b);na=2;}
    else if(v.k==CON){b=v.a;for(Args*q=(Args*)v.p;q;q=q->n){F*f=push(AV,x);f->v=q->v;x=f;}} else DIE
    if(b>=nb)DIE for(int i=na-1;i>=0;i--){F*f=push(AV,x);f->v=as[i];x=f;} k=x;e=ce;n=c->c[1+b];goto ev;}
  case CA:{N*c=k->n;Args*q=al<Args>();q->v=v;q->n=k->as;if(k->i+1<c->n){F*f=push(CA,k->x);f->n=c;f->e=k->e;f->i=k->i+1;f->as=q;e=k->e;n=c->c[f->i];k=f;goto ev;} v=mp(CON,q,c->a);k=k->x;goto rt;}
 } DIE }
static void next(int ti,bool eg=false);
static int full(){ // every reaching context, open holes as error; returns index of first wrong or -1
 qerr=true; int bad=-1; for(size_t i=0;i<snaps.size();i++){char*m=AP;int r=run(ROOT,snaps[i].e,snaps[i].k,-1);AP=m;if((r==1)!=snaps[i].want){bad=i;break;}} qerr=false; return bad; }
static void next(int ti,bool eg){ if(ti<(int)prim_.size()){char*m=AP;St s=snaps[prim_[ti]];bool o=eager;eager=eg;run(ROOT,s.e,s.k,ti);eager=o;AP=m;return;}
 done_++; int b=full(); if(b<0){ S t=show(ROOT); int c=used+lbs; if(!sols.count(t)){sols[t]=c;if(c<budget||getenv("TIES"))printf("  FOUND %+d: %s\n",c-budget,t.c_str());fflush(stdout);} return; }
 if(prim_.size()<600&&(prim_.empty()||prim_.back()!=b)){prim_.push_back(b);next(ti);} }
static void finish(bool ok,int ti){ St&s=snaps[prim_[ti]]; if(ok==s.want){bool o=eager;next(ti+1);eager=o;} else if(ok&&!eager&&openq) next(ti,true); }
static N*newq(int lb){N*q=al<N>();q->k=Q;q->lb=lb;q->n=0;q->c=0;return q;}
static void tryit(N*n,Env*e,F*k,int ti,int cost,int kids,const int*lb){ // node already set
 int l0=lbs,o0=openq; used+=cost; for(int i=0;i<kids;i++){lbs+=lb[i];openq++;} int kr=0,fv=0;for(size_t j=0;j<kused.size();j++)if(!kused[j]){kr++;fv=max(fv,(int)kfv[j].size());} int lo=max(0,lbs-11*kr); if(kr>openq)lo=max(lo,(7*(kr-openq)+1)/2); if(fv>1&&fv>freshid-firstfresh)lo+=4*(fv-(freshid-firstfresh)); if(used+lo<=budget){fills++;if(!(fills&4095)&&double(clock()-t0)/CLOCKS_PER_SEC>tlimit)timeout_=true; if(!timeout_)run(n,e,k,ti);} used-=cost;lbs=l0;openq=o0; }
static unsigned long long PF[40][8];static int PT;
static void fill(N*n,Env*e,F*k,int ti){ PF[min(ti,39)][k?k->k:7]++; PT=max(PT,ti); char*m=AP; N save=*n; lbs-=n->lb; openq--; bool want=snaps[prim_[ti]].want; bool fpos=k&&(k->k==ARG||k->k==AV), spos=k&&k->k==CS; int none[4]={0};
 auto go=[&](NK kd,int a,int cost,int kids,const int*lb,V v){ n->k=kd;n->a=a;n->v=v;n->n=kids;n->c=kids?al<N*>(kids):0;for(int i=0;i<kids;i++)n->c[i]=newq(lb[i]);tryit(n,e,k,ti,cost,kids,lb);*n=save;AP=m; }; V z=mk(UNI);
 for(size_t j=0;j<keeps.size()&&!timeout_;j++) if(!kused[j]){ auto&fv=kfv[j]; vector<int> cand; for(Env*x=e;x;x=x->n) if(fv.size()==1||x->id>=firstfresh) cand.push_back(x->id); size_t tot=1;for(size_t i=0;i<fv.size();i++)tot*=cand.size(); kused[j]=1; for(size_t t=0;t<tot;t++){int*a=al<int>(fv.size()+1);size_t q=t;for(size_t i=0;i<fv.size();i++){a[i]=cand[q%cand.size()];q/=cand.size();} V v=mp(UNI,a); go(KEEP,j,0,0,none,v);} kused[j]=0; }
 for(Env*x=e;x&&!timeout_;x=x->n) go(VAR,x->id,12,0,none,z);
 {int lb[]={4};int id=freshid++;go(LAM,id,4,1,lb,z);freshid--;}
 {int lb[]={11,10};go(APP,0,4,2,lb,z);}
 for(int b=0;b<NB&&!timeout_;b++) if(!spos) go(BI,b,BC[b],0,none,z);
 {int lb[]={11,4,4};go(CAS,0,6,2,lb,z);go(CAS,0,7,3,lb,z);}
 {int lb[]={10};go(CTR,0,13,0,none,z);go(CTR,1,13,0,none,z);go(CTR,0,14,1,lb,z);go(CTR,1,14,1,lb,z);}
 if(!fpos&&!(spos&&save.lb==11)){ go(KC,0,10,0,none,mk(UNI));go(KC,0,11,0,none,mk(BOO,0));go(KC,0,11,0,none,mk(BOO,1));for(int i=0;i<8;i++)go(KC,0,18,0,none,mk(INT,i)); }
 if(!want) go(ERR,0,4,0,none,z);
 *n=save;lbs+=n->lb;openq++;AP=m; }
// CAS cost: n counts scrutinee, bits 4+n = 5 + branches
static vector<N*> ALL; static vector<S> tk; static size_t tp;
static N*parse(vector<int> sc){ N*n=al<N>();n->idx=ALL.size();ALL.push_back(n);n->n=0;n->c=0;n->v=mk(UNI);S t=tk[tp++];
 auto ch=[&](int c){n->n=c;n->c=al<N*>(c);};
 if(t=="v"){n->k=VAR;n->a=sc[stoi(tk[tp++])];} else if(t=="l"){n->k=LAM;n->a=freshid++;ch(1);sc.push_back(n->a);n->c[0]=parse(sc);} else if(t=="a"){n->k=APP;ch(2);n->c[0]=parse(sc);n->c[1]=parse(sc);}
 else if(t=="b"){n->k=BI;S b=tk[tp++];n->a=-1;for(int i=0;i<NB;i++)if(b==BN[i])n->a=i;if(n->a<0){cerr<<"builtin "<<b<<endl;exit(3);}} else if(t=="e")n->k=ERR; else if(t=="c"){n->k=CAS;int c=stoi(tk[tp++]);ch(c+1);for(int i=0;i<=c;i++)n->c[i]=parse(sc);}
 else if(t=="s"){n->k=CTR;n->a=stoi(tk[tp++]);int c=stoi(tk[tp++]);ch(c);for(int i=0;i<c;i++)n->c[i]=parse(sc);} else {n->k=KC;if(t=="ki")n->v=mk(INT,stoll(tk[tp++]));else if(t=="ku");else if(t=="kt")n->v=mk(BOO,1);else if(t=="kf")n->v=mk(BOO,0);else if(t=="kd"){tp++;D*a=mkd('C',0,0,0,0),*b=mkd('C',1,0,0,0);n->v=mp(DAT,mkd('L',0,cons(a,cons(b,0)),0,0));}else{cerr<<"token "<<t<<endl;exit(3);}}
 return n; }
static void fvs(N*n,set<int> bound,set<int>&out){ if(n->k==VAR&&!bound.count(n->a))out.insert(n->a); if(n->k==LAM)bound.insert(n->a); for(int i=0;i<n->n;i++)fvs(n->c[i],bound,out); }
static void lams(N*n,set<int>&o){if(n->k==LAM)o.insert(n->a);for(int i=0;i<n->n;i++)lams(n->c[i],o);}
int main(int c,char**a){ size_t sz=1536ull<<20;AR=AP=(char*)malloc(sz);AE=AR+sz;t0=clock();tlimit=getenv("LIMIT")?atof(getenv("LIMIT")):150;
 {ifstream f(a[2]);S w,line;getline(f,line);stringstream s(line);while(s>>w)tk.push_back(w);} N*prog=parse({}); if(getenv("NAMES")){ifstream f(getenv("NAMES"));S w;int i=0;while(f>>w)names[i++]=w;} for(int i=0;i<freshid;i++)if(!names.count(i))names[i]="v"+to_string(i); else if(names[i]=="_")names[i]="_"+to_string(i); firstfresh=freshid;
 if(S(a[3])=="list"){for(N*n:ALL)printf("%d %d %s\n",n->idx,bitsof(n),show(n).c_str());return 0;}
 ifstream f(a[1]);int nO,nG;f>>nO>>nG;S line;getline(f,line);vector<D*> O(nO);for(int i=0;i<nO;i++){getline(f,line);stringstream s(line);S k;s>>k;if(k=="B"){S h;s>>h;H x=1469598103934665603ull;for(char ch:h)x=mix(x,ch);O[i]=mkd('B',0,0,0,mix(x,h.size()));}else if(k=="I"){L v;s>>v;O[i]=mkd('I',v,0,0,0);}else{vector<L> q;L v;while(s>>v)q.push_back(v);if(k=="M"){PC*m=0;for(int j=(int)q.size()-2;j>=0;j-=2){PC*y=al<PC>();y->a=O[q[j]];y->b=O[q[j+1]];y->t=m;y->x=mix(mix(y->a->x,y->b->x),m?m->x:78);m=y;}O[i]=mkd('M',0,0,m,0);}else{Cell*l=0;for(int j=(int)q.size()-1;j>=(k=="C"?1:0);j--)l=cons(O[q[j]],l);O[i]=mkd(k[0],k=="C"?q[0]:0,l,0,0);}}}
 vector<pair<int,vector<int>>> G;for(int i=0;i<nG;i++){getline(f,line);stringstream s(line);int w,x;s>>w;vector<int> r;while(s>>x)r.push_back(x);G.push_back({w,r});}
size_t EV=getenv("EVERY")?atoi(getenv("EVERY")):5; vector<int> ctxs;{set<int> sn;size_t i=0;for(auto&g:G){i++;for(int x:g.second)if(sn.insert(x).second&&(i%EV==0||i>G.size()-3000))ctxs.push_back(x);}}
 {int wrong=0;size_t i=0;qerr=true;for(auto&g:G){if(i++%EV)continue;bool all=true;for(int x:g.second){char*m=AP;F*k=push(AV,0);k->v=mp(DAT,O[x]);all&=run(prog,0,k,-1)==1;AP=m;}wrong+=all!=(g.first==1);}qerr=false;printf("contexts %zu, base wrong in %d of %zu groups\n",ctxs.size(),wrong,G.size()/EV);fflush(stdout);if(wrong)return 1;}
 vector<S> jobs; if(S(a[3])=="-f"){ifstream jf(a[4]);S w;int i=0,part=atoi(a[5]),parts=atoi(a[6]);while(jf>>w)if(i++%parts==part)jobs.push_back(w);}else for(int j=3;j<c;j++)jobs.push_back(a[j]);
 double T0=getenv("TOTAL")?atof(getenv("TOTAL")):1e9;clock_t tt=clock(); char*MK=AP,*MR=AP;int last=-1; for(auto&jb:jobs){ if(double(clock()-tt)/CLOCKS_PER_SEC>T0){printf("NOT RUN %s\n",jb.c_str());continue;} stringstream js(jb); vector<int> jv; {S w;while(getline(js,w,':'))jv.push_back(stoi(w));}
 keeps.clear();kfv.clear();kused.clear();used=0;prim_.clear();sols.clear();timeout_=false;fills=done_=0;LIM=6000;freshid=firstfresh; int reg=jv[0];ROOT=ALL[reg];
 if(reg!=last){AP=MK;snaps.clear();for(int x:ctxs){char*m0=AP;F*k=push(AV,0);k->v=mp(DAT,O[x]);char*m=AP;qerr=true;int r=run(prog,0,k,-1);qerr=false;AP=m;capture=true;int q=run(prog,0,k,-1);capture=false;if(q==2)snaps.push_back({capE,capK,r==1,x});else AP=m0;}MR=AP;last=reg;} AP=MR;
 int own=bitsof(ROOT);set<int> rl;lams(ROOT,rl);for(size_t i=2;i<jv.size();i++){N*k=ALL[jv[i]];keeps.push_back(k);own-=bitsof(k);set<int> o,in;fvs(k,{},o);vector<int> fv;for(int x:o)if(rl.count(x))fv.push_back(x);kfv.push_back(fv);kused.push_back(0);} budget=own+jv[1];
 if(snaps.empty()){printf("JOB %s unreached\n",jb.c_str());continue;} vector<int> P,R;for(size_t i=0;i<snaps.size();i++)(snaps[i].want?P:R).push_back(i);for(int i=0;i<8&&!P.empty();i++)prim_.push_back(P[i*(P.size()-1)/7]);sort(prim_.begin(),prim_.end());prim_.erase(unique(prim_.begin(),prim_.end()),prim_.end());for(int i=0;i<4&&!R.empty();i++)prim_.push_back(R[i*(R.size()-1)/3]);
 S orig=show(ROOT);N*root=ROOT;N keep=*root;*root=*newq(4);root->idx=reg;lbs=4;openq=1;LIM=1500;t0=clock();next(0);*root=keep;
 int mn=999;for(auto&x:sols)mn=min(mn,x.second);if(getenv("PROF")){for(int i=0;i<=min(PT,39);i++){printf("  test %d:",i);for(int j=0;j<8;j++)printf(" %llu",PF[i][j]);printf("\n");}memset(PF,0,sizeof PF);}printf("JOB %s own %d best %d found %zu fills %llu %.1fs %s\n",jb.c_str(),own,mn,sols.size(),fills,double(clock()-t0)/CLOCKS_PER_SEC,timeout_?"TIMEOUT":mn>budget?"ORIGINAL NOT FOUND":"ok");fflush(stdout); } }
