"""patch.py: makes pj2.cpp from e-joins/pj.cpp. Only ACT's cases are searched on; a hit is then run on the rest (ev), so 'nothing on fewer cases' still means nothing on all."""
s=open("pj.cpp").read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("map<VI,int> tabid;","unordered_multimap<u64,int> tabid;")
r("int newtab(const VI&x){auto it=tabid.find(x);if(it!=tabid.end())return it->second;int i=tabs.size();tabs.push_back(x);tabid[x]=i;return i;}",
  "int newtab(const VI&x){u64 h=1469598103934665603ull;for(int y:x){h=(h^(unsigned)y)*1099511628211ull;h^=h>>29;}auto q=tabid.equal_range(h);for(auto it=q.first;it!=q.second;++it)if(tabs[it->second]==x)return it->second;int i=tabs.size();tabs.push_back(x);tabid.emplace(h,i);return i;}")
r("vector<T> P; vector<string> nm;","vector<T> P; vector<string> nm; vector<function<int(int)>> lf; function<int(int,int,int,int,int)> KF; int nA; VI orig; map<string,long> spur; long nself=0,nsp=0,MAXSP=1; bool spst=false; char*arp=0;size_t arl=0; int*arena(size_t n){n=(n+7)&~7ull;if(n>arl){arl=1<<22;arp=(char*)malloc(arl);}int*p=(int*)arp;arp+=n;arl-=n;return p;}")
# full evaluation of a term on any case
r("void accept(int id){const T&t=P[id];if(t.mask&WX)return;","""int ev(int i,int s,int u){const T t=P[i];auto e=[&](int j){return ev(j,s,u);};const Sc&x=S[s];int b[2]={0,0};auto cr=[&](){return x.cred;};
 auto pk=[&](int k){int f=e(t.a);if(!x.fk||!f)return 0;int z=app(f,x.cred,s);if(z)z=app(z,val[val[x.w].b].b,s);return z?KF(s,k==2?x.tag:-1,k==1?x.tag:-1,x.ex,z):0;};
 switch(t.op){case 0:{const string&n=nm[t.a];if(n=="x")return x.u[u];if(n=="a")return x.e[u].first;if(n=="b")return x.e[u].second;return lf[t.a](s);}
 case 1:{int f=e(t.a);return f?app(f,e(t.b),s):0;}case 2:b[0]=e(t.b);{int f=e(t.a);return f?kase(f,1,b,s):0;}case 3:b[0]=e(t.b);b[1]=e(t.c);{int f=e(t.a);return f?kase(f,2,b,s):0;}
 case 4:{VI q(2*nU,0);for(int k=0;k<nU;k++)if(x.u[k])q[k]=ev(t.a,s,k);return mk(TAB,newtab(q));}case 5:return mk(KON,e(t.a),0,0);case 6:return x.fk?e(t.a):e(t.b);case 7:return x.fk?e(t.a):0;
 case 8:b[0]=e(t.b);{int f=e(t.a);return f?kase(f,2,b,s):0;}case 9:b[1]=e(t.b);{int f=e(t.a);return f?kase(f,2,b,s):0;}case 10:case 11:{int f=e(t.a);return f?mk(SUM,t.op-10,f):0;}
 case 12:{int z=e(t.a);return z&&x.fk&&val[z].k==INT?KF(s,max(val[z].a,0)+(val[z].a<0?9:0),-1,x.ex,x.cred):0;}case 13:{int z=e(t.a);return z&&x.fk&&val[z].k==INT?KF(s,-1,max(val[z].a,0)+(val[z].a<0?9:0),x.ex,x.cred):0;}
 case 14:{int z=e(t.a);return z&&x.fk&&lst(val[z].k)?KF(s,-1,-1,z,x.cred):0;}case 15:{int z=e(t.a);return z&&x.fk&&val[z].k==DC?KF(s,-1,val[z].a,val[z].b,x.cred):0;}
 case 16:return pk(0);case 17:return pk(1);case 18:return pk(2);
 case 19:{VI q(2*nE,0);for(int k=0;k<nE;k++)if(x.e[k].first)q[k]=ev(t.a,s,k);return mk(TP,newtab(q),-1);}
 case 20:{if(!x.fk)return e(t.b);int f=e(t.a);return f?app(f,x.ex,s):0;}case 21:{if(!x.fk)return 0;int f=e(t.a);return f?app(f,x.ex,s):0;}
 case 22:{int f=e(t.a),g=e(t.b);return f&&g?mk(SUM,0,mk(CONS,f,mk(CONS,g,-1)),1):0;}}return 0;}
bool good(int c,int v){V p=val[v];if(c==0)return (p.k==BOOL||p.k==INT||p.k==UNIT)&&p.a==0;if(c==1)return ((p.k==BOOL||p.k==INT)&&p.a==1)||p.k==NIL;if(c==2||c==4)return v!=0;return p.k==UNIT;}
void accept(int id){const T&t=P[id];if(t.mask&WX)return;""")
r("[&](int s){return mk(PB,b,-1);}","[&,b](int s){return mk(PB,b,-1);}")
r("  fprintf(fo,\"%.2f %d %.1f %d{%s} %s %s\\n\"","""  {for(int s=0;s<nS;s++){int v=ev(id,s,0);if(er[v]!=er[t.v[s]]){if(nself++<5)fprintf(stderr,"SELF-CHECK FAILS case %d: %s\\n",orig[s],txt(id).c_str());break;}}bool bad=false;string w;for(int s=nS;s<nA;s++){int v=ev(id,s,0);if(c==4&&v)v=app(v,NILv,s);if(good(c,v)!=(S[s].A||S[s].R)){bad=true;string q=to_string(orig[s]);spur[q]++;w+=(w.empty()?"":",")+q;}}
   if(bad){if(++nsp<=3)fprintf(stderr,"SPURIOUS %s | %.2f %d %s %s\\n",w.c_str(),p,bits,CN[c],txt(id).c_str());if(nsp>=MAXSP){stop=spst=true;}continue;}}
  fprintf(fo,\"%.2f %d %.1f %d{%s} %s %s\\n\"""")
s=s.replace("(int*)malloc((n+2)*4)","arena((n+2)*4)",1) if False else s
r("T t{a,b,c,(int*)malloc((n+2*U)*4),","T t{a,b,c,arena((n+2*U)*4),")
# leaves keep their function; spaces for the rest
r("nm.push_back(n);rb=buf+nS;for(int s=0;s<nS;s++)buf[s]=f(s);","nm.push_back(n);lf.resize(nm.size());lf.back()=f;rb=buf+nS;for(int s=0;s<nS;s++)buf[s]=f(s);")
r(' leaf("KEYkk",',' KF=K;leaf("KEYkk",')
r(" nS=S.size();for(auto&s:S)",""" nA=S.size();MAXSP=env("MAXSP",1);for(int i=0;i<nA;i++)orig.push_back(i);
 if(getenv("ACT")){vector<bool> on(nA,false);for(int i=0;i<nP;i++)on[i]=true;stringstream q(getenv("ACT"));int y;while(q>>y)if(y<nA)on[y]=true;VI o;for(int k=1;k>=0;k--)for(int i=0;i<nA;i++)if(on[i]==(k==1))o.push_back(i);vector<Sc> S2;for(int i:o)S2.push_back(S[i]);S=S2;orig=o;nS=0;for(bool b:on)nS+=b;}else nS=nA;
 if(getenv("LEAVE")){stringstream q(getenv("LEAVE"));int y;set<int> L;while(q>>y)L.insert(y);vector<Sc> S2;VI o;int k=0;for(int i=0;i<nA;i++)if(!L.count(orig[i])){S2.push_back(S[i]);o.push_back(orig[i]);if(i<nS)k++;}S=S2;orig=o;nS=k;nA=S.size();} // controls with a wrong program: leaves the cases out on which it's wrong
 for(auto&s:S)""")
r("#include <cmath>","#include <cmath>\n#include <sstream>")
r("if(s==7&&nP==8)continue;","if(s==7&&nP==8)continue;")
r('stop?(bigmem?','stop?(spst?"STOPPED on a hit that is wrong elsewhere":bigmem?')
open("pj2.cpp","w").write(s)
