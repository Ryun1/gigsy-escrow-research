// pred MAXSIZE JOINSUM : every term (grammar below) deciding "start > deadline", by size, merged when equal on all tests.
// A value must exist on every test that has to pass; it may fail on tests that must be refused.
#include <gmpxx.h>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <memory>
#include <numeric>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std; typedef mpz_class Z; typedef string S;
struct D; typedef shared_ptr<const D> P;
struct D{int k; Z i; S b; vector<P> l; S c;}; // k 0 constr(i=tag) 1 list 2 int 3 bytes 4 map(opaque, ready cbor)
S be(const Z&z){ if(z==0) return S(); size_t n; S r((mpz_sizeinbase(z.get_mpz_t(),2)+7)/8,0); mpz_export(&r[0],&n,1,1,1,0,z.get_mpz_t()); return r;}
S head(int m,const Z&n){ S r; if(n<24){r+=char(m<<5|n.get_ui());return r;} S b=be(n); int w=b.size()<=1?1:b.size()<=2?2:b.size()<=4?4:8; r+=char(m<<5|(w==1?24:w==2?25:w==4?26:27)); r+=S(w-b.size(),0)+b; return r;}
S cb(const S&b){ if(b.size()<=64) return head(2,b.size())+b; S r="\x5f"; for(size_t i=0;i<b.size();i+=64){S c=b.substr(i,64); r+=head(2,c.size())+c;} return r+"\xff";}
S cl(const vector<P>&l){ if(l.empty()) return "\x80"; S r="\x9f"; for(auto&x:l) r+=x->c; return r+"\xff";}
P mk(D d){ auto&c=d.c;
 if(d.k==2){ Z two64=Z(1)<<64; if(d.i>=0) c=d.i<two64?head(0,d.i):"\xc2"+cb(be(d.i)); else {Z m=-1-d.i; c=m<two64?head(1,m):"\xc3"+cb(be(m));}}
 else if(d.k==3) c=cb(d.b); else if(d.k==1) c=cl(d.l);
 else if(d.k==0){ if(d.i<7) c=head(6,121+d.i)+cl(d.l); else if(d.i<128) c=head(6,1280+d.i-7)+cl(d.l); else c=S("\xd8\x66\x82")+(d.i<(Z(1)<<64)?head(0,d.i):"\xc2"+cb(be(d.i)))+cl(d.l);}
 return make_shared<const D>(move(d)); }
P I(Z z){D d;d.k=2;d.i=z;return mk(d);} P C(Z t,vector<P> l={}){D d;d.k=0;d.i=t;d.l=l;return mk(d);} P B(S b){D d;d.k=3;d.b=b;return mk(d);} P Lst(vector<P> l){D d;d.k=1;d.l=l;return mk(d);}
enum Ty{TD,TL,TI,TB,TO,TU};
struct V{bool ok=false; P d; vector<P> l; Z i; S b;}; // bool in i
typedef vector<V> Vec;
struct E{Ty t; int sz; S src; Vec v;};
int T, NP; // tests 0..NP-1 must pass
vector<vector<int>> byT[6]; vector<E> all; unordered_set<S> seen; int MAXS; map<S,int> found;
S key(Ty t,const Vec&v){ S r(1,char(t)); for(auto&x:v){ if(!x.ok){r+='!';continue;} S e; if(t==TD)e=x.d->c; else if(t==TL)e=cl(x.l); else if(t==TI||t==TO)e=x.i.get_str(36); else e=x.b; r+=to_string(e.size())+":"+e;} 
 unsigned __int128 h=((unsigned __int128)0x6c62272e07bb0142ULL<<64)|0x62b821756295c58dULL; for(unsigned char c:r){h^=c; h*=((unsigned __int128)1<<88)|0x13b;} return S((char*)&h,16)+S(1,char(t)); }
void decider(Ty t,int sz,const S&src,const Vec&v){ // constant on pass tests, never that on refuse tests
 auto s=[&](const V&x)->S{ if(t==TD)return x.d->c; if(t==TL)return cl(x.l); if(t==TI||t==TO)return x.i.get_str(); return x.b;};
 S a=s(v[0]); for(int k=1;k<NP;k++) if(s(v[k])!=a) return; for(int k=NP;k<T;k++) if(v[k].ok&&s(v[k])==a) return;
 printf("DECIDER %d %s\n",sz,src.c_str()); fflush(stdout); }
void add(Ty t,int sz,const S&src,Vec&&v){ for(int k=0;k<NP;k++) if(!v[k].ok) return; if(!seen.insert(key(t,v)).second) return; decider(t,sz,src,v); if((int)byT[t].size()<=sz) byT[t].resize(MAXS+1); byT[t][sz].push_back(all.size()); all.push_back({t,sz,src,move(v)}); }
template<class F> void un(int sz,int c,Ty a,Ty r,const char*n,F f){ int s=sz-c; if(s<12) return; for(size_t q=0;q<byT[a][s].size();q++){int e=byT[a][s][q]; Vec o(T); for(int k=0;k<T;k++) if(all[e].v[k].ok) f(all[e].v[k],o[k]); add(r,sz,S("(")+n+" "+all[e].src+")",move(o)); } }
template<class F> void bi(int sz,int c,Ty a,Ty b,Ty r,const char*n,F f){ for(int s=12;sz-c-s>=12;s++){ auto&X=byT[a][s]; auto&Y=byT[b][sz-c-s]; for(int e:X) for(int g:Y){ Vec o(T); bool bad=false; for(int k=0;k<T&&!bad;k++){ if(all[e].v[k].ok&&all[g].v[k].ok) f(all[e].v[k],all[g].v[k],o[k]); if(k<NP&&!o[k].ok) bad=true;} if(!bad) add(r,sz,S("(")+n+" "+all[e].src+" "+all[g].src+")",move(o)); } } }
template<class F> void tri(int sz,int c,Ty a,Ty b,Ty d,Ty r,const char*n,F f){ for(int s=11;s<=sz-c-22;s++) for(int u=11;sz-c-s-u>=11;u++){ auto&X=byT[a][s]; auto&Y=byT[b][u]; auto&W=byT[d][sz-c-s-u]; for(int e:X) for(int g:Y) for(int h:W){ Vec o(T); bool bad=false; for(int k=0;k<T&&!bad;k++){ if(all[e].v[k].ok&&all[g].v[k].ok&&all[h].v[k].ok) f(all[e].v[k],all[g].v[k],all[h].v[k],o[k]); if(k<NP&&!o[k].ok) bad=true;} if(!bad) add(r,sz,S("(")+n+" "+all[e].src+" "+all[g].src+" "+all[h].src+")",move(o)); } } }
Z b2i(bool big,const S&b){ S x=b; if(!big) reverse(x.begin(),x.end()); Z z; mpz_import(z.get_mpz_t(),x.size(),1,1,1,0,x.data()); return z; }
bool small(const Z&z,long m){ return z>=-m&&z<=m; }
const char*tn[]={"data","list","int","bytes","bool","unit"};
int main(int c,char**a){ MAXS=atoi(a[1]); int J=atoi(a[2]); S mode=c>3?a[3]:"bnd"; int proof=c>4?atoi(a[4]):0; /* 1: must also prove fields=[] ; 2: tag=1 */ for(auto&x:byT) x.resize(MAXS+1);
 Z s1("1767000000123"), s2("1799999999999"); struct Tst{P bnd; vector<P> dl; vector<P> f={}; int tag=1;}; vector<Tst> ps,rf; auto fin=[&](Z s){return C(1,{I(s)});}; P non=C(0); Z e64=Z(1)<<64;
 // faults to test, by letter: n negative deadlines, x extra datum fields, c no deadline (certificate runs), m no start; tags by proof=2
 S FT=getenv("FAULTS")?getenv("FAULTS"):"nxcm"; auto on=[&](char q){return FT.find(q)!=S::npos;};
 for(Z d:{Z(s1-1),Z(s1-256),Z(0),Z(300),Z(70000),Z((Z(1)<<32)+9)}) ps.push_back({fin(s1),{I(d)}}); ps.push_back({fin(s2),{I(s1)}});
 for(Z d:{s1,Z(s1+1),Z(s1+256),Z(e64+7),Z(e64*e64)}) rf.push_back({fin(s1),{I(d)}}); rf.push_back({fin(s2),{I(s2+1)}}); rf.push_back({fin(s1),{B("abc")}}); rf.push_back({fin(s1),{C(0)}}); rf.push_back({fin(s1),{Lst({I(1)})}});
 if(on('n')) for(Z d:{Z(-1),Z(-300),Z(-1-s1),Z(-s1*2),Z(-e64-7)}) ps.push_back({fin(s1),{I(d)}});
 if(on('x')){ ps.push_back({fin(s1),{I(s1-1),I(3)}}); ps.push_back({fin(s1),{I(5),B("z")}}); for(P x:{I(3),B("z"),C(0),C(9)}) rf.push_back({fin(s1),{I(s1),x}}); rf.push_back({fin(s1),{I(s1+1),I(3)}}); if(on('n')) ps.push_back({fin(s1),{I(-5),B("z")}}); }
 if(on('c')) rf.push_back({fin(s1),{}});
 if(on('m')){ rf.push_back({non,{I(5)}}); rf.push_back({non,{I(s1)}}); if(on('n')) rf.push_back({non,{I(-5)}}); if(on('c')) rf.push_back({non,{}}); if(on('x')) rf.push_back({non,{I(5),I(3)}}); }
 if(proof==1) for(Z d:{Z(s1-1),Z(300),Z(-5),Z(-e64-7)}) for(P x:{I(3),C(0),B("q"),I(-1)}) rf.push_back({fin(s1),{I(d)},{x}});
 if(proof==2) for(Z d:{Z(s1-1),Z(300)}) for(int t:{0,2,3,9,200}) rf.push_back({fin(s1),{I(d)},{},t});
 NP=ps.size(); ps.insert(ps.end(),rf.begin(),rf.end()); T=ps.size();
 auto leaf=[&](Ty t,int sz,S n,function<V(Tst&)> f){ Vec v; for(auto&x:ps){V y=f(x); y.ok=true; v.push_back(y);} add(t,sz,n,move(v)); };
 P none=C(1); S pk(28,'\x5a');
 leaf(TO,11,"false",[&](Tst&){V v;v.i=0;return v;}); leaf(TO,11,"true",[&](Tst&){V v;v.i=1;return v;});
 for(int sz=12;sz<=MAXS;sz++){
  if(sz==12){ auto opt=[&](Ty t,S n,function<V(Tst&)> f){ Vec v; for(auto&x:ps) v.push_back(f(x)); add(t,12,n,move(v)); };
   if(mode=="bnd") leaf(TD,12,"bnd",[&](Tst&t){V v;v.d=t.bnd;return v;});
   if(mode=="range"){ P inf=C(0,{C(2),none}); leaf(TD,12,"range",[&](Tst&t){V v;v.d=C(0,{C(0,{t.bnd,none}),inf});return v;}); }
   if(mode=="low") leaf(TD,12,"low",[&](Tst&t){V v;v.d=C(0,{t.bnd,none});return v;});
   if(mode=="s"||mode=="sd") opt(TD,"s",[&](Tst&t){V v;if(t.bnd->l.size()){v.ok=1;v.d=t.bnd->l[0];}return v;});
   if(mode=="sd") opt(TD,"d",[&](Tst&t){V v;if(t.dl.size()){v.ok=1;v.d=t.dl[0];}return v;}); leaf(TL,12,"dl",[&](Tst&t){V v;v.l=t.dl;return v;}); leaf(TL,12,"closed",[&](Tst&){V v;v.l={none};return v;}); leaf(TL,12,"nil",[&](Tst&){V v;return v;}); leaf(TI,12,"tag",[&](Tst&t){V v;v.i=t.tag;return v;}); if(proof==1) leaf(TL,12,"fields",[&](Tst&t){V v;v.l=t.f;return v;}); leaf(TD,12,"poster",[&](Tst&){V v;v.d=B(pk);return v;}); leaf(TD,12,"red",[&](Tst&){V v;v.d=none;return v;}); }
  if(sz==18) for(int n=0;n<=63;n++) leaf(TI,18,to_string(n),[&](Tst&){V v;v.i=n;return v;});
  if(sz==26) leaf(TB,26,"$",[&](Tst&){V v;return v;});
  un(sz,15,TD,TB,"ser",[](const V&x,V&o){o.ok=1;o.b=x.d->c;});
  un(sz,15,TD,TI,"unI",[](const V&x,V&o){if(x.d->k==2){o.ok=1;o.i=x.d->i;}});
  un(sz,15,TD,TB,"unB",[](const V&x,V&o){if(x.d->k==3){o.ok=1;o.b=x.d->b;}});
  un(sz,15,TD,TL,"unL",[](const V&x,V&o){if(x.d->k==1){o.ok=1;o.l=x.d->l;}});
  un(sz,15,TI,TD,"iData",[](const V&x,V&o){o.ok=1;o.d=I(x.i);});
  un(sz,15,TB,TD,"bData",[](const V&x,V&o){o.ok=1;o.d=B(x.b);});
  un(sz,15,TL,TD,"listData",[](const V&x,V&o){o.ok=1;o.d=Lst(x.l);});
  un(sz,15,TB,TB,"compl",[](const V&x,V&o){o.ok=1;o.b=x.b;for(auto&c:o.b)c=~c;});
  un(sz,15,TB,TI,"len",[](const V&x,V&o){o.ok=1;o.i=x.b.size();});
  un(sz,15,TB,TI,"popc",[](const V&x,V&o){o.ok=1;int n=0;for(unsigned char c:x.b)n+=__builtin_popcount(c);o.i=n;});
  un(sz,15,TB,TI,"ffs",[](const V&x,V&o){o.ok=1;o.i=-1;int n=x.b.size();for(int k=0;k<8*n;k++)if((unsigned char)x.b[n-1-k/8]>>(k%8)&1){o.i=k;break;}});
  un(sz,19,TL,TD,"head",[](const V&x,V&o){if(x.l.size()){o.ok=1;o.d=x.l[0];}});
  un(sz,19,TL,TL,"tail",[](const V&x,V&o){if(x.l.size()){o.ok=1;o.l=vector<P>(x.l.begin()+1,x.l.end());}});
  un(sz,19,TL,TO,"null",[](const V&x,V&o){o.ok=1;o.i=x.l.empty();});
  un(sz,40,TD,TD,"first",[](const V&x,V&o){if(x.d->k==0&&x.d->l.size()){o.ok=1;o.d=x.d->l[0];}});
  un(sz,40,TD,TL,"rest",[](const V&x,V&o){if(x.d->k==0&&x.d->l.size()){o.ok=1;o.l=vector<P>(x.d->l.begin()+1,x.d->l.end());}});
  un(sz,41,TD,TL,"fields",[](const V&x,V&o){if(x.d->k==0){o.ok=1;o.l=x.d->l;}});
  un(sz,41,TD,TI,"tagof",[](const V&x,V&o){if(x.d->k==0){o.ok=1;o.i=x.d->i;}});
  bi(sz,19,TI,TL,TD,"constr",[](const V&x,const V&y,V&o){if(x.i>=0){o.ok=1;o.d=C(x.i,y.l);}});
  bi(sz,23,TD,TL,TL,"cons",[](const V&x,const V&y,V&o){o.ok=1;o.l={x.d};o.l.insert(o.l.end(),y.l.begin(),y.l.end());});
  bi(sz,23,TI,TL,TL,"drop",[](const V&x,const V&y,V&o){if(x.i>5000000)return;o.ok=1;if(x.i<=0)o.l=y.l;else if(x.i<(long)y.l.size())o.l=vector<P>(y.l.begin()+x.i.get_si(),y.l.end());});
  bi(sz,19,TI,TI,TI,"add",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i+y.i;});
  bi(sz,19,TI,TI,TI,"sub",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i-y.i;});
  bi(sz,19,TI,TI,TI,"mul",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i*y.i;});
  bi(sz,19,TI,TI,TI,"div",[](const V&x,const V&y,V&o){if(y.i!=0){o.ok=1;mpz_fdiv_q(o.i.get_mpz_t(),x.i.get_mpz_t(),y.i.get_mpz_t());}});
  bi(sz,19,TI,TI,TI,"mod",[](const V&x,const V&y,V&o){if(y.i!=0){o.ok=1;mpz_fdiv_r(o.i.get_mpz_t(),x.i.get_mpz_t(),y.i.get_mpz_t());}});
  bi(sz,19,TI,TI,TI,"quot",[](const V&x,const V&y,V&o){if(y.i!=0){o.ok=1;o.i=x.i/y.i;}});
  bi(sz,19,TI,TI,TI,"rem",[](const V&x,const V&y,V&o){if(y.i!=0){o.ok=1;o.i=x.i%y.i;}});
  bi(sz,19,TI,TI,TO,"eqI",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i==y.i;});
  bi(sz,19,TI,TI,TO,"ltI",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i<y.i;});
  bi(sz,19,TI,TI,TO,"leI",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.i<=y.i;});
  bi(sz,19,TI,TI,TB,"repl",[](const V&x,const V&y,V&o){if(x.i>=0&&x.i<=8192&&y.i>=0&&y.i<256){o.ok=1;o.b=S(x.i.get_ui(),char(y.i.get_ui()));}});
  bi(sz,19,TB,TB,TB,"app",[](const V&x,const V&y,V&o){o.ok=1;o.b=x.b+y.b;});
  bi(sz,19,TB,TB,TO,"eqB",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.b==y.b;});
  bi(sz,19,TB,TB,TO,"ltB",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.b<y.b;});
  bi(sz,19,TB,TB,TO,"leB",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.b<=y.b;});
  bi(sz,19,TD,TD,TO,"eqD",[](const V&x,const V&y,V&o){o.ok=1;o.i=x.d->c==y.d->c;});
  bi(sz,19,TI,TB,TB,"consB",[](const V&x,const V&y,V&o){if(x.i>=0&&x.i<256){o.ok=1;o.b=S(1,char(x.i.get_ui()))+y.b;}});
  bi(sz,19,TB,TI,TI,"idx",[](const V&x,const V&y,V&o){if(y.i>=0&&y.i<(long)x.b.size()){o.ok=1;o.i=(unsigned char)x.b[y.i.get_ui()];}});
  bi(sz,19,TB,TI,TO,"bit",[](const V&x,const V&y,V&o){long n=x.b.size();if(y.i>=0&&y.i<8*n){long k=y.i.get_si();o.ok=1;o.i=(unsigned char)x.b[n-1-k/8]>>(k%8)&1;}});
  for(int rot=0;rot<2;rot++) bi(sz,19,TB,TI,TB,rot?"rot":"shift",[rot](const V&x,const V&y,V&o){long n=8*x.b.size(); o.ok=1;o.b=x.b; if(!n)return; Z z=b2i(true,x.b),m=Z(1)<<n; if(rot){Z k;mpz_fdiv_r_ui(k.get_mpz_t(),y.i.get_mpz_t(),n);long q=k.get_si();z=(z<<q)%m+(z>>(n-q));} else if(!small(y.i,n)) z=0; else {long q=y.i.get_si(); if(q>=0)z=(z<<q)%m; else z>>=-q;} S r=be(z);o.b=S(x.b.size()-r.size(),0)+r;});
  bi(sz,19,TO,TB,TI,"b2i",[](const V&x,const V&y,V&o){o.ok=1;o.i=b2i(x.i!=0,y.b);});
  tri(sz,23,TI,TI,TB,TB,"slice",[](const V&x,const V&y,const V&z,V&o){if(!small(x.i,1L<<62)||!small(y.i,1L<<62))return;o.ok=1;long s=max(0L,x.i.get_si()),n=max(0L,y.i.get_si());if(s<(long)z.b.size())o.b=z.b.substr(s,n);});
  tri(sz,23,TO,TI,TI,TB,"i2b",[](const V&x,const V&y,const V&z,V&o){if(z.i<0||y.i<0||y.i>8192)return;S r=be(z.i);if(r.size()>8192)return;if(y.i>0){long w=y.i.get_si();if((long)r.size()>w)return;r=S(w-r.size(),0)+r;}if(x.i==0)reverse(r.begin(),r.end());o.ok=1;o.b=r;});
  for(int m=0;m<3;m++) tri(sz,23,TO,TB,TB,TB,m==0?"and":m==1?"or":"xor",[m](const V&x,const V&y,const V&z,V&o){o.ok=1;const S&p=y.b,&q=z.b;const S&L=p.size()>q.size()?p:q;size_t n=min(p.size(),q.size());for(size_t k=0;k<n;k++)o.b+=char(m==0?p[k]&q[k]:m==1?p[k]|q[k]:p[k]^q[k]);if(x.i!=0)o.b+=L.substr(n);});
  tri(sz,23,TI,TI,TI,TI,"expmod",[](const V&x,const V&y,const V&z,V&o){if(z.i<=0||mpz_sizeinbase(x.i.get_mpz_t(),2)>4096||mpz_sizeinbase(y.i.get_mpz_t(),2)>4096||mpz_sizeinbase(z.i.get_mpz_t(),2)>4096)return;Z g=gcd(x.i,z.i);if(y.i<0&&g!=1&&z.i!=1)return;o.ok=1;if(z.i==1)o.i=0;else mpz_powm(o.i.get_mpz_t(),x.i.get_mpz_t(),y.i.get_mpz_t(),z.i.get_mpz_t());});
  for(Ty t:{TD,TL,TI,TB}) { tri(sz,27,TO,t,t,t,"ite",[](const V&x,const V&y,const V&z,V&o){o=x.i!=0?y:z;}); tri(sz,7,TO,t,t,t,"caseB",[](const V&x,const V&y,const V&z,V&o){o=x.i==0?y:z;}); tri(sz,7,TI,t,t,t,"caseI",[](const V&x,const V&y,const V&z,V&o){if(x.i==0)o=y;else if(x.i==1)o=z;}); tri(sz,31,TL,t,t,t,"chooseL",[](const V&x,const V&y,const V&z,V&o){o=x.l.empty()?y:z;}); }
  fprintf(stderr,"%d:",sz); for(int t=0;t<5;t++) fprintf(stderr," %s %zu",tn[t],byT[t][sz].size()); fprintf(stderr," all %zu\n",all.size());
 }
 // join: comparisons A<B and A<=B, size 19+A+B <= J
 for(Ty t:{TI,TB}){ vector<int> ix; for(int s=0;s<=MAXS;s++) for(int e:byT[t][s]) ix.push_back(e); size_t n=ix.size(); vector<vector<int>> R(T,vector<int>(n,-1));
  for(int k=0;k<T;k++){ vector<int> o; for(size_t q=0;q<n;q++) if(all[ix[q]].v[k].ok) o.push_back(q); auto lt=[&](int x,int y){auto&p=all[ix[x]].v[k];auto&r=all[ix[y]].v[k];return t==TI?p.i<r.i:p.b<r.b;}; sort(o.begin(),o.end(),lt); int r=0; for(size_t q=0;q<o.size();q++){ if(q&&lt(o[q-1],o[q])) r++; R[k][o[q]]=r; } }
  int hits=0; long pairs=0; int best=999; for(size_t x=0;x<n;x++) for(size_t y=0;y<n;y++){ int sz=19+all[ix[x]].sz+all[ix[y]].sz; if(sz>J) break; pairs++; for(int st=0;st<2;st++){ bool ok=true; for(int k=0;k<NP&&ok;k++) ok=st?R[k][x]<R[k][y]:R[k][x]<=R[k][y]; for(int k=NP;k<T&&ok;k++) if(R[k][x]>=0&&R[k][y]>=0) ok=!(st?R[k][x]<R[k][y]:R[k][x]<=R[k][y]); if(ok){ hits++; best=min(best,sz); if(hits<60) printf("JOIN %d %s %s %s %s\n",sz,tn[t],st?"<":"<=",all[ix[x]].src.c_str(),all[ix[y]].src.c_str()); } } }
  printf("%s: %zu values, %ld pairs, %d hits, best %d\n",tn[t],n,pairs,hits,best); fflush(stdout); }
}
