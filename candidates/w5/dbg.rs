// Needed-narrowing synthesis of "find in list" helpers. A hole is filled only when evaluation reaches it.
// w5: + force, delay, unforced builtins, and divergence as a refusal.
// usage: fsyn PROTOCOL BUDGET SECONDS FLAGS PIECE PIECES   FLAGS: f force/delay, d divergence counts as failing, q y8's quick bound, - none. PROTOCOL may hold f = a force by the caller
// old usage: syn PROTOCOL BUDGET SECONDS   (bits exclude the hit result, printed RES)
use std::time::Instant;
#[derive(Clone,Copy,PartialEq,Debug)] enum K{Hole,Force,Delay,Rb(u8),Var(u8),Lam,App,Case,Bi(u8),Err,Res}
#[derive(Clone,Copy)] struct N{k:K,a:u32,b:u32,c:u32,par:u32,dep:u8,need:u8,uses:u8,letl:bool,leta:bool}
#[derive(Clone,Copy,PartialEq,Debug)] enum V{Del(u32,u32),Rb(u8),Clo(u32,u32),Bi(u8),Raw(u8),List(u8),Elem(u8),Bool(bool),Test,Eq1(u8),Key,Eq,Opq,HT,Test2,T2a(u8),Prj,Pe(u8)}
#[derive(Clone,Copy)] enum F{Fo,Arg(u32,u32),Fun(V),Ap(V),Cs(u32,u32)}
const BN:[&str;5]=["#unListData","#listData","#headList","#tailList","#equalsData"];
const BC:[i32;5]=[11,11,15,15,11];
const NONE:u32=u32::MAX;
struct S{n:Vec<N>,env:Vec<(V,u32)>,bits:i32,holes:i32,pend:i32,max:i32,ex:Vec<Vec<bool>>,hits:usize,nodes:u64,t0:Instant,lim:f64,
 args:Vec<u8>,sols:Vec<(i32,String)>,nb:usize,out:bool,best:i32,resused:bool,raw:bool,nb0:i32,eqx:i32,plets:i32,dup:i32,fd:bool,dv:bool,qk:bool,pc:u64,npc:u64,cut:i32,fills:u64,nf:i32,ns:i32,tg:Vec<String>,full:bool}
#[derive(Clone)] struct M{st:Vec<F>,ctl:C,steps:u32,seen:bool,called:bool,unl:bool}
#[derive(Clone,Copy)] enum C{Ev(u32,u32),Ret(V)}
enum R{Hole(u32,u32),Done,Fail,Need1(u32,u32)}
fn toks(s:&str)->Vec<String>{ let mut o=vec![]; let mut c=String::new(); for ch in s.chars(){ if "()[] ".contains(ch){ if !c.is_empty(){o.push(std::mem::take(&mut c))} if ch!=' '{o.push(ch.to_string())} } else {c.push(ch)} } if !c.is_empty(){o.push(c)} o}
fn skip(t:&[String],mut i:usize)->usize{ let mut d=0; loop{ match t[i].as_str(){"("|"["=>d+=1,")"|"]"=>d-=1,_=>{}} i+=1; if d==0{return i} } }
fn fits(a:&[String],t:&[String])->bool{ let mut j=0; for x in a{ if j>=t.len(){return false} if x=="_"{j=skip(t,j);continue} if x==")"&&t[j]!=")"{j=skip(t,j)} if j>=t.len()||*x!=t[j]{return false} j+=1 } j==t.len()}
impl S{
 fn new_hole(&mut self,par:u32,dep:u8)->u32{self.n.push(N{k:K::Hole,a:NONE,b:NONE,c:NONE,par,dep,need:0,uses:0,letl:false,leta:false});self.holes+=1;(self.n.len()-1) as u32}
 fn binder(&self,mut n:u32,i:u8)->u32{let mut i=i as i32;loop{let p=self.n[n as usize].par; if self.n[p as usize].k==K::Lam{if i==0{return p} i-=1} n=p;}}
 fn start(&mut self,e:usize)->M{
  self.env.truncate(1);
  let mut st=vec![];
  for &a in self.args.iter().rev(){ if a==b'f'{st.push(F::Fo);continue} st.push(F::Ap(match a{b't'=>V::Test,b'r'=>V::Raw(0),b'l'=>V::List(0),b'h'=>V::Elem(0),b'u'=>V::List(1),b's'=>V::Clo(0,0),b'x'=>V::HT,b'w'=>V::Test2,b'p'=>V::Prj,b'k'=>V::Key,b'e'=>V::Eq,_=>panic!()})); }
  let _=e; M{st,ctl:C::Ev(0,0),steps:0,seen:false,called:false,unl:false}}
 fn run(&mut self,m:&mut M,e:usize)->R{
  let len=self.ex[e].len() as u8;
  loop{ m.steps+=1; if m.steps>1500{return R::Fail}
   match m.ctl{
    C::Ev(n,env)=>{let nd=self.n[n as usize]; match nd.k{
      K::Hole=>return R::Hole(n,env),
      K::Var(i)=>{let mut x=env; for _ in 0..i{x=self.env[x as usize].1} m.ctl=C::Ret(self.env[x as usize].0)}
      K::Lam=>m.ctl=C::Ret(V::Clo(n,env)),
      K::App=>{m.st.push(F::Arg(nd.b,env));m.ctl=C::Ev(nd.a,env)}
      K::Case=>{m.st.push(F::Cs(n,env));m.ctl=C::Ev(nd.a,env)}
      K::Bi(b)=>m.ctl=C::Ret(if b==4{V::Eq}else{V::Bi(b)}),
      K::Force=>{m.st.push(F::Fo);m.ctl=C::Ev(nd.a,env)}
      K::Delay=>m.ctl=C::Ret(V::Del(n,env)), K::Rb(b)=>m.ctl=C::Ret(V::Rb(b)),
      K::Err=>return R::Fail,
      K::Res=>{ if m.seen && m.st.is_empty(){return R::Done} m.ctl=C::Ret(V::Opq)}
    }}
    C::Ret(v)=>{ match m.st.pop(){
      Some(F::Fo)=>match v{V::Del(n,env)=>m.ctl=C::Ev(self.n[n as usize].a,env),V::Rb(b)=>m.ctl=C::Ret(V::Bi(b)),_=>return R::Fail},
      None=>return if m.seen{R::Done}else{R::Fail},
      Some(F::Arg(b,env))=>{ match v{V::Clo(..)|V::Bi(_)|V::Test|V::Eq|V::Eq1(_)|V::HT|V::Test2|V::T2a(_)|V::Prj=>{},_=>return R::Fail} m.st.push(F::Fun(v)); m.ctl=C::Ev(b,env)}
      Some(F::Fun(f))=>{ if !self.apply(m,f,v,e,len){return R::Fail}}
      Some(F::Ap(a))=>{ if !self.apply(m,v,a,e,len){return R::Fail}}
      Some(F::Cs(n,env))=>{let nd=self.n[n as usize]; match v{
         V::List(p)=>{ if p<len {m.st.push(F::Ap(V::List(p+1)));m.st.push(F::Ap(V::Elem(p)));m.ctl=C::Ev(nd.b,env)}
            else { if nd.c==NONE{return R::Need1(n,env)} m.ctl=C::Ev(nd.c,env)}}
         V::Bool(b)=>{ if b{ if nd.c==NONE{return R::Need1(n,env)} m.ctl=C::Ev(nd.c,env)} else {m.ctl=C::Ev(nd.b,env)}}
         _=>return R::Fail}}
    }}
   }}
 }
 fn apply(&mut self,m:&mut M,f:V,a:V,e:usize,len:u8)->bool{
  let hit=|s:&S,p:u8|s.ex[e][p as usize];
  match f{
   V::Clo(n,env)=>{self.env.push((a,env));let id=(self.env.len()-1) as u32;m.ctl=C::Ev(self.n[n as usize].a,id);true}
   V::Bi(0)=>if let V::Raw(p)=a{m.unl=true;m.ctl=C::Ret(V::List(p));true}else{false},
   V::Bi(1)=>if let V::List(p)=a{m.ctl=C::Ret(V::Raw(p));true}else{false},
   V::Bi(2)=>if let V::List(p)=a{if p<len{m.ctl=C::Ret(V::Elem(p));true}else{false}}else{false},
   V::Bi(3)=>if let V::List(p)=a{if p<len{m.ctl=C::Ret(V::List(p+1));true}else{false}}else{false},
   V::Test=>if let V::Elem(p)=a{let b=hit(self,p);m.called=true;if b{m.seen=true} m.ctl=C::Ret(V::Bool(b));true}else{false},
   V::HT=>{m.st.push(F::Ap(a));m.st.push(F::Ap(V::Test));m.ctl=C::Ev(0,0);true}
   V::Test2=>if let V::Elem(p)=a{m.ctl=C::Ret(V::T2a(p));true}else{false},
   V::T2a(p)=>if let V::List(_)=a{let b=hit(self,p);m.called=true;if b{m.seen=true} m.ctl=C::Ret(V::Bool(b));true}else{false},
   V::Prj=>if let V::Elem(p)=a{m.ctl=C::Ret(V::Pe(p));true}else{false},
   V::Eq=>match a{V::Pe(p)=>{m.ctl=C::Ret(V::Eq1(p));true}V::Key=>{m.ctl=C::Ret(V::Eq1(255));true}V::Elem(p) if !self.args.contains(&b'p')=>{m.ctl=C::Ret(V::Eq1(p));true}_=>false},
   V::Eq1(q)=>{let p=match (q,a){(255,V::Elem(p)) if !self.args.contains(&b'p')=>p,(255,V::Pe(p))=>p,(p,V::Key) if p!=255=>p,_=>return false};let b=hit(self,p);m.called=true;if b{m.seen=true}m.ctl=C::Ret(V::Bool(b));true}
   _=>false}
 }
 fn lb(&self,m:&M)->i32{ let a=if self.resused||self.holes==0{self.lb0(m,self.holes)}else{self.lb0(m,self.holes).min(self.lb0(m,self.holes-1))}; if !self.fd{return a} a+if self.nf==0&&!self.args.contains(&b'f'){4}else{0}+if self.ns==0&&m.called{4}else{0} }
 fn lb0(&self,m:&M,ho:i32)->i32{ let mut qb=0; if self.qk{let p=self.pend; let mut x=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)}; let mut cat=0; let mut it=0; if self.raw&&self.nb0==0{cat+=15;it+=1} if !m.called{cat+=if p>0{35}else{47};it+=1} if cat>0{x=x.max(cat+12*p+4*(ho-it-p).max(0))} qb=x}
 // unfilled holes and owed variable uses
  let p=self.pend; let mut x=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)};
  // nodes every solution still needs. A case, application or test already placed and waiting on the stack isn't counted again.
  let hole=|n:u32|self.n[n as usize].k==K::Hole;
  let args=m.st.iter().filter(|f|matches!(f,F::Arg(b,_) if hole(*b))).count() as i32;
  let mut cat=0; let mut it=0;
  if self.raw && !m.unl { cat+= if m.st.iter().any(|f|matches!(f,F::Fun(V::Bi(0)))) || self.nb0>0{12}else if args>0{23}else{27}; it+=2; }
  if !m.called{ let cs=m.st.iter().any(|f|matches!(f,F::Cs(n,_) if hole(self.n[*n as usize].b)&&self.n[*n as usize].c==NONE));
    let part=m.st.iter().any(|f|matches!(f,F::Fun(V::Test)|F::Fun(V::Eq)|F::Fun(V::Eq1(_))|F::Fun(V::Test2)|F::Fun(V::T2a(_))));
    cat+=(if self.fd{12}else{13})+if cs{0}else{6}+if part{12}else if args>0{24}else{28+self.eqx}; it+=3; }
  if cat>0 { x=x.max(cat+if self.dup==0{12}else{0}+(12*p-12*self.plets.min(2)).max(0)+4*(ho-it-p).max(0)+if m.seen{0}else{4*(args-it-p).max(0)}); } else if !m.seen { x+=4*(args-p).max(0); }
  x.max(qb)}
 fn gp(&mut self,m:M,e:usize,nb0:i32){ if !self.tg.is_empty(){let a=toks(&self.show(0,0)); eprintln!("{}+{} h{} p{} called{} {}",self.bits,self.lb(&m),self.holes,self.pend,m.called,self.show(0,0)); if !fits(&a,&self.tg){return}} if self.npc>1&&nb0<self.cut&&self.bits>=self.cut{self.fills+=1; if self.fills%self.npc!=self.pc{return}} self.go(m,e)}
 fn go(&mut self,m:M,e:usize){
  self.nodes+=1; if self.out{return} if self.nodes&0xffff==0 && self.t0.elapsed().as_secs_f64()>self.lim{self.out=true;return}
  let mut m=m; let envl=self.env.len();
  let r=self.run(&mut m,e); let hitex=e<self.hits;
  match r{
   R::Done=>if hitex{ self.next(e) },
   R::Fail=>if !hitex && (self.dv || m.steps<=1500){ self.next(e) },
   R::Need1(n,env)=>{ let nb0=self.bits; if !hitex{self.next(e)} else if self.bits+1+self.lb(&m)<=self.max{
       let d=self.n[n as usize].dep; let l=self.n.len(); let h=self.new_hole(n,d); self.n[n as usize].c=h; self.bits+=1;
       let mut m2=m.clone(); m2.ctl=C::Ev(h,env); self.gp(m2,e,nb0);
       self.bits-=1; self.holes-=1; self.n[n as usize].c=NONE; self.n.truncate(l);} }
   R::Hole(n,env)=>{ if !hitex{ // error is enough: every succeeding example has already run
        self.n[n as usize].k=K::Err; self.bits+=4; self.holes-=1; if self.bits+self.lb(&m)<=self.max{self.next(e)} self.bits-=4; self.holes+=1; self.n[n as usize].k=K::Hole;
      } else {self.fill(m,e,n,env)} }
  }
  self.env.truncate(envl.max(1));
 }
 fn next(&mut self,e:usize){ if e+1<self.ex.len(){let save=self.env.clone(); let m=self.start(e+1); self.go(m,e+1); self.env=save;} else {self.report()} }
 fn try_leaf(&mut self,m:&M,e:usize,n:u32,env:u32,k:K,c:i32){ let nb0=self.bits;
  self.n[n as usize].k=k; self.bits+=c; self.holes-=1; let op=self.pend; let mut bn=NONE; let mut vb=NONE;
  if let K::Var(i)=k{ let b=self.binder(n,i); vb=b; let q=&mut self.n[b as usize]; q.uses+=1; if q.uses==2&&!q.letl{self.dup+=1} if q.need>0{q.need-=1;self.pend-=1;bn=b; if q.need==0{self.plets-=1}} }
  if k==K::Bi(0){self.nb0+=1}
  if self.bits+self.lb(m)<=self.max{ let mut m2=m.clone(); m2.ctl=C::Ev(n,env); self.gp(m2,e,nb0); }
  if k==K::Bi(0){self.nb0-=1}
  if vb!=NONE{let q=&mut self.n[vb as usize]; if q.uses==2&&!q.letl{self.dup-=1} q.uses-=1;} if bn!=NONE{let q=&mut self.n[bn as usize]; if q.need==0{self.plets+=1} q.need+=1;} self.pend=op; self.bits-=c; self.holes+=1; self.n[n as usize].k=K::Hole;
 }
 fn fill(&mut self,m:M,e:usize,n:u32,env:u32){
  let nd=self.n[n as usize]; let d=nd.dep; let nb0=self.bits;
  if m.st.is_empty() && m.seen { let o=self.resused; self.resused=true; self.try_leaf(&m,e,n,env,K::Res,0); self.resused=o; return; }
  let par=nd.par; let pk=if par==NONE{K::Err}else{self.n[par as usize].k};
  let isfun= pk==K::App && self.n[par as usize].a==n; let isscr= pk==K::Case && self.n[par as usize].a==n; let isarg=pk==K::App && !isfun;
  let top=m.st.last().copied(); let fo=matches!(top,Some(F::Fo)); let anyv=matches!(top,Some(F::Fun(V::Clo(..))));
  let empty=top.is_none();
  let (lamok,biok)=match top{None|Some(F::Fo)=>(false,false),Some(F::Cs(..))=>(false,false),Some(F::Fun(f))=>match f{V::Clo(..)=>(true,true),_=>(false,false)},_=>(true,true)};
  if !empty && !(isarg && self.n[par as usize].leta){ // variables
   for i in 0..d{ let mut x=env; for _ in 0..i{x=self.env[x as usize].1} let v=self.env[x as usize].0;
     let ok=match top{Some(F::Fo)=>matches!(v,V::Del(..)|V::Rb(_)),Some(F::Cs(..))=>matches!(v,V::List(_)|V::Bool(_)),Some(F::Arg(..))|Some(F::Ap(_))=>matches!(v,V::Clo(..)|V::Bi(_)|V::Test|V::Eq|V::Eq1(_)|V::HT|V::Test2|V::T2a(_)|V::Prj),
       Some(F::Fun(V::Bi(0)))=>matches!(v,V::Raw(_)),Some(F::Fun(V::Bi(_)))=>matches!(v,V::List(_)),Some(F::Fun(V::Test))=>matches!(v,V::Elem(_)),_=>true};
     if ok{self.try_leaf(&m,e,n,env,K::Var(i),12)} } }
  if biok && !(isarg && self.n[par as usize].leta){ for b in 0..5{ if (self.nb==1||self.nb==2||self.nb==4)&&b>=self.nb{continue} if self.nb==9&&b!=0&&b!=4{continue} self.try_leaf(&m,e,n,env,K::Bi(b as u8),BC[b]) } }
  // lets float out of applications and scrutinees at equal size; an application of a full case branch moves inside it
  let letbad= isfun && {let pp=self.n[par as usize].par; pp!=NONE && match self.n[pp as usize].k{K::App|K::Force=>true,K::Case=>self.n[pp as usize].a==par,_=>false}};
  let brbad= !self.full && pk==K::Lam && {let q=self.n[par as usize].par; q!=NONE && self.n[q as usize].k==K::Case && self.n[q as usize].b==par && self.n[q as usize].c==NONE && {let r=self.n[q as usize].par; r!=NONE && self.n[r as usize].k==K::App && self.n[r as usize].a==q}};
  if lamok && !letbad && !brbad { // lambda
   let islet=isfun; // [(\x b) a]
   let need= if islet{2}else{0};
   let l=self.n.len(); self.holes-=1; let h=self.new_hole(n,d+1); {let q=&mut self.n[n as usize]; q.k=K::Lam;q.a=h;q.need=need;q.letl=islet;} self.pend+=need as i32; if islet{self.plets+=1;self.dup+=1} self.bits+=4;
   if islet{self.n[par as usize].leta=true}
   if self.bits+self.lb(&m)<=self.max{ let mut m2=m.clone(); m2.ctl=C::Ev(n,env); self.gp(m2,e,nb0);}
   if islet{self.n[par as usize].leta=false}
   self.bits-=4; self.pend-=need as i32; if islet{self.plets-=1;self.dup-=1} self.n[n as usize]=nd; self.n.truncate(l);
  }
  if self.fd { if (anyv||fo)&&pk!=K::Force&&!(isarg&&self.n[par as usize].leta){ self.ns+=1; self.try_leaf(&m,e,n,env,K::Rb(2),11); self.try_leaf(&m,e,n,env,K::Rb(3),11); self.ns-=1 }
   for kind in 0..2{ if pk==K::Force{break} if kind==1&&!(anyv||fo){continue}
    let l=self.n.len(); self.holes-=1; let a=self.new_hole(n,d); {let q=&mut self.n[n as usize]; q.k=if kind==0{K::Force}else{K::Delay};q.a=a;} self.bits+=4; if kind==0{self.nf+=1}else{self.ns+=1}
    if self.bits+self.lb(&m)<=self.max{ let mut m2=m.clone(); m2.ctl=C::Ev(n,env); self.gp(m2,e,nb0);}
    self.bits-=4; if kind==0{self.nf-=1}else{self.ns-=1} self.n[n as usize]=nd; self.n.truncate(l);
   } }
  // application and case; a let in function or scrutinee position floats out at equal size, so skip App(App(Lam..)..) via check on creation of lam
  for kind in 0..2{ if kind==0 && false{continue}
   let _=isscr; let l=self.n.len(); self.holes-=1; let a=self.new_hole(n,d); let b=self.new_hole(n,d); let c=if kind==0{4}else{6};
   {let q=&mut self.n[n as usize]; q.k=if kind==0{K::App}else{K::Case};q.a=a;q.b=b;} self.bits+=c;
   if self.bits+self.lb(&m)<=self.max{ let mut m2=m.clone(); m2.ctl=C::Ev(n,env); self.gp(m2,e,nb0);}
   self.bits-=c; self.holes-=1; self.n[n as usize]=nd; self.n.truncate(l);
  }
 }
 fn show(&self,n:u32,d:usize)->String{ if n==NONE{return String::new()} let q=self.n[n as usize]; match q.k{
   K::Hole=>"_".into(),K::Err=>"error".into(),K::Res=>"RES".into(),K::Rb(b)=>format!("raw{}",BN[b as usize]),K::Force=>format!("(! {})",self.show(q.a,d)),K::Delay=>format!("(~ {})",self.show(q.a,d)),K::Bi(b)=>BN[b as usize].into(),K::Var(i)=>format!("v{}",d-1-i as usize),
   K::Lam=>format!("(\\ v{} {})",d,self.show(q.a,d+1)),K::App=>format!("[{} {}]",self.show(q.a,d),self.show(q.b,d)),
   K::Case=>format!("(case {} {}{}{})",self.show(q.a,d),self.show(q.b,d),if q.c==NONE{""}else{" "},self.show(q.c,d))}}
 fn report(&mut self){ let b=self.bits+4*self.holes; if b>self.max||self.fd&&self.nf==0&&!self.args.contains(&b'f'){return} let s=self.show(0,0); if b<self.best{self.best=b} println!("{} {}",b,s); self.sols.push((b,s)); }
}
fn main(){let a:Vec<String>=std::env::args().collect(); let max:i32=a[2].parse().unwrap(); let lim:f64=a[3].parse().unwrap();
 let p=|s:&str|s.bytes().map(|c|c==b'1').collect::<Vec<_>>();
 let args:Vec<u8>=a[1].bytes().collect(); let ht=args.contains(&b'h');
 let mut ex:Vec<Vec<bool>>=["001","1","00001","10","0101"].iter().map(|s|p(s)).collect(); let hits=ex.len();
 for s in if ht{vec!["0","000"]}else{vec!["","0","000"]}{ex.push(p(s))}
 let raw=args.contains(&b'r'); let eqx=if args.contains(&b't'){0}else if args.contains(&b'w'){-12}else if args.contains(&b'p'){31}else{15};
 let fl=if a.len()>4{a[4].as_str()}else{"-"}; let nb=if args.contains(&b'k')&&!args.contains(&b'e'){5}else{4};
 let mut s=S{n:vec![],env:vec![(V::Opq,0)],bits:0,holes:0,pend:0,max,ex,hits,nodes:0,t0:Instant::now(),lim,args,sols:vec![],nb,out:false,best:9999,resused:false,raw,nb0:0,eqx,plets:0,dup:0,fd:fl.contains('f'),dv:fl.contains('d'),qk:fl.contains('q'),pc:a.get(5).map_or(0,|x|x.parse().unwrap()),npc:a.get(6).map_or(1,|x|x.parse().unwrap()),cut:a.get(7).map_or(60,|x|x.parse().unwrap()),fills:0,nf:0,ns:0,tg:std::env::var("TARGET").map_or(vec![],|t|toks(&t)),full:fl.contains('b')};
 s.new_hole(NONE,0); let m=s.start(0); s.go(m,0); let _=s.resused;
 eprintln!("{} {} {}/{} budget {} : {} solutions, best {}, {} nodes, {:.1}s {}",a[1],fl,s.pc,s.npc,max,s.sols.len(),s.best,s.nodes,s.t0.elapsed().as_secs_f64(),if s.out{"TIMED OUT"}else{"complete"});
}
