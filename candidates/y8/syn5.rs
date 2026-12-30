// Needed-narrowing synthesis of the glue at the inputs search, with open, first and search as real code in scope.
// usage: syn2 T|M BUDGET SECONDS [id]     T: the test only.  M: the whole expression that yields the lock's value.
use std::time::Instant;
#[derive(Clone,Copy,PartialEq,Debug)] enum K{Hole,Var(u8),Lam,App,Case,Bi(u8),Err,Con1,False,Int(u8),Val(V)}
#[derive(Clone,Copy)] struct N{k:K,a:u32,b:u32,c:u32,par:u32,dep:u8,need:u8,leta:bool}
#[derive(Clone,Copy,PartialEq,Debug)] enum V{Clo(u32,u32),Bi(u8),Dat(u16),Lst(u16,u8),Pr(u16),Int(u8),Bool(bool),Con(u32),Eq1(u16),Miss,End,Dr(u8)}
#[derive(Clone,Copy)] enum F{Arg(u32,u32),Fun(V),Ap(V),Cs(u32,u32),MkC}
const BN:[&str;6]=["#unConstrData","#headList","#tailList","#equalsData","#unListData","#dropList"];
const BC:[i32;6]=[11,15,15,11,11,15];
const NONE:u32=u32::MAX;
// data: (kind, tag, children). kind 0 constr, 1 list, 2 atom
struct S{n:Vec<N>,env:Vec<(V,u32)>,cons:Vec<V>,d:Vec<(u8,u8,Vec<u16>)>,bits:i32,holes:i32,pend:i32,max:i32,ex:Vec<(Vec<V>,V)>,nodes:u64,t0:Instant,lim:f64,out:bool,root:u32,harn:Option<u32>,g:usize,names:Vec<&'static str>,ncon:i32,count:usize,nown:i32,neq:i32,nf:i32,nop:i32,wop:i32}
#[derive(Clone)] struct M{st:Vec<F>,ctl:(bool,u32,u32,V),steps:u32,eq:bool,r:bool,f:bool}
enum R{Hole(u32,u32),Val(V),Fail,Need1(u32,u32)}
impl S{
 fn mk(&mut self,k:K,a:u32,b:u32,c:u32)->u32{self.n.push(N{k,a,b,c,par:NONE,dep:0,need:0,leta:false});(self.n.len()-1) as u32}
 fn new_hole(&mut self,par:u32,dep:u8)->u32{self.n.push(N{k:K::Hole,a:NONE,b:NONE,c:NONE,par,dep,need:0,leta:false});self.holes+=1;(self.n.len()-1) as u32}
 fn binder(&self,mut n:u32,i:u8)->u32{let mut i=i as i32;loop{let p=self.n[n as usize].par; if p==NONE{return NONE} if self.n[p as usize].k==K::Lam{if i==0{return p} i-=1} n=p;}}
 fn start(&mut self,e:usize)->M{ self.env.truncate(1); self.cons.clear(); let mut x=0u32;
  let gl=self.ex[e].0.clone(); let (gl,arg)=if self.harn.is_some(){(gl[..gl.len()-1].to_vec(),Some(gl[gl.len()-1]))}else{(gl,None)};
  for v in gl{self.env.push((v,x)); x=(self.env.len()-1) as u32}
  let mut st=vec![]; if let Some(h)=self.harn{st.push(F::Cs(h,0));st.push(F::Ap(arg.unwrap()));}
  M{st,ctl:(true,self.root,x,V::End),steps:0,eq:false,r:false,f:false}}
 fn run(&mut self,m:&mut M)->R{ loop{ m.steps+=1; if m.steps>3000{return R::Fail}
   if m.ctl.0{ let (n,env)=(m.ctl.1,m.ctl.2); let nd=self.n[n as usize]; let r=match nd.k{
      K::Hole=>return R::Hole(n,env), K::Err=>return R::Fail,
      K::Var(i)=>{let mut x=env; for _ in 0..i{x=self.env[x as usize].1} self.env[x as usize].0}
      K::Lam=>V::Clo(n,env), K::Bi(b)=>V::Bi(b), K::False=>V::Bool(false),K::Int(i)=>V::Int(i), K::Val(v)=>v,
      K::App=>{m.st.push(F::Arg(nd.b,env));m.ctl.1=nd.a;continue}
      K::Case=>{m.st.push(F::Cs(n,env));m.ctl.1=nd.a;continue}
      K::Con1=>{m.st.push(F::MkC);m.ctl.1=nd.a;continue}}; m.ctl=(false,0,0,r); }
   else { let v=m.ctl.3; match m.st.pop(){ None=>return R::Val(v),
      Some(F::MkC)=>{m.f=true;self.cons.push(v);m.ctl.3=V::Con(self.cons.len() as u32-1)}
      Some(F::Arg(b,env))=>{ if !matches!(v,V::Clo(..)|V::Bi(_)|V::Eq1(_)|V::Dr(_)){return R::Fail} m.st.push(F::Fun(v));m.ctl=(true,b,env,V::End)}
      Some(F::Fun(f))=>if !self.apply(m,f,v){return R::Fail},
      Some(F::Ap(a))=>if !self.apply(m,v,a){return R::Fail},
      Some(F::Cs(n,env))=>{let nd=self.n[n as usize]; let (br,a1,a2)=match v{
          V::Lst(d,o)=>{let c=&self.d[d as usize].2; if (o as usize)<c.len(){(0,Some(V::Dat(c[o as usize])),Some(V::Lst(d,o+1)))}else{(1,None,None)}}
          V::Pr(d)=>(0,Some(V::Int(self.d[d as usize].1)),Some(V::Lst(d,0))),
          V::Bool(b)=>(b as u8,None,None), V::Int(i)=>(i,None,None), V::Con(c)=>(1,Some(self.cons[c as usize]),None), _=>return R::Fail};
        if br>1{return R::Fail} let t=if br==0{nd.b}else{nd.c}; 
        if t==NONE{return R::Need1(n,env)}
        if let Some(x)=a2{m.st.push(F::Ap(x))} if let Some(x)=a1{m.st.push(F::Ap(x))} m.ctl=(true,t,env,V::End)}
   }}}}
 fn apply(&mut self,m:&mut M,f:V,a:V)->bool{ let r=match (f,a){
   (V::Clo(n,env),_)=>{self.env.push((a,env));m.ctl=(true,self.n[n as usize].a,(self.env.len()-1) as u32,V::End);return true}
   (V::Bi(5),V::Int(i))=>V::Dr(i),(V::Dr(i),V::Lst(d,o))=>V::Lst(d,(o+i).min(self.d[d as usize].2.len() as u8)),
   (V::Bi(0),V::Dat(d)) if self.d[d as usize].0==0=>V::Pr(d),
   (V::Bi(4),V::Dat(d)) if self.d[d as usize].0==1=>V::Lst(d,0),
   (V::Bi(1),V::Lst(d,o)) if (o as usize)<self.d[d as usize].2.len()=>V::Dat(self.d[d as usize].2[o as usize]),
   (V::Bi(2),V::Lst(d,o)) if (o as usize)<self.d[d as usize].2.len()=>V::Lst(d,o+1),
   (V::Bi(3),V::Dat(d))=>{if d!=0{m.r=true} V::Eq1(d)}, (V::Eq1(x),V::Dat(y))=>{m.eq=true;m.r=true;V::Bool(x==y)}, _=>return false}; m.ctl=(false,0,0,r); true}
 fn lb(&self,m:&M,e:usize)->i32{ let (ho,p)=(self.holes,self.pend); let base=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)};
   if e>0{return base.max(if self.nf==0{11}else{0})}
   // what every solution must still contain: own, equalsData, the reference, constr and its field, a miss value, one opener for each record, a two-way case
   let hole=|n:u32|self.n[n as usize].k==K::Hole; let mut c=0; let mut l=0; let mut cap=0;
   let mut leaf=|b:i32|{c+=b;l+=1}; if self.nown==0{leaf(12)} if self.neq==0{leaf(11)} if !m.r{leaf(12)} if !m.f{leaf(12)} if self.nf==0{leaf(11)} for _ in self.nop..self.wop{leaf(11)}
   if self.ncon==0{c+=14}
   // each record opened has to be taken apart: two lambdas, or one list builtin, for each
   let pr:i32=self.n[self.g..].iter().map(|x|match x.k{K::Lam=>1,K::Bi(1)|K::Bi(2)|K::Bi(5)=>2,_=>0}).sum(); c+=4*(2*self.wop-pr).max(0);
   if !m.f{ let half=self.n[self.g..].iter().any(|x|x.k==K::Case&&x.c==NONE&&hole(x.b)); let done=self.n[self.g..].iter().any(|x|x.k==K::Case&&x.c!=NONE); if !done{ if half{c+=1;cap=1}else{c+=7;cap=2} } }
   c+=4*(l-ho-cap).max(0)+4*(ho-l).max(0); base.max(c+(12*p-24).max(0)) }
 fn go(&mut self,m:M,e:usize){ self.nodes+=1; if self.out{return} if self.nodes&0xffff==0&&self.t0.elapsed().as_secs_f64()>self.lim{self.out=true;return}
  let mut m=m; let el=self.env.len(); let cl=self.cons.len(); let want=self.ex[e].1;
  match self.run(&mut m){
   R::Val(v)=>if v==want{self.next(e)}, R::Fail=>if want==V::End&&m.steps<=3000{self.next(e)},
   R::Need1(n,env)=>{ if n<self.g as u32{ if want==V::End{self.next(e)} } else if self.bits+1<=self.max{
      let l=self.n.len(); let d=self.n[n as usize].dep; let h=self.new_hole(n,d); self.n[n as usize].c=h; self.bits+=1; let mut m2=m.clone(); m2.st.push(F::Cs(n,env));
      // replay the scrutinee: only bool true, nil, int 1 and constr 1 get here; constr 1 carries its field
      let sv=m.ctl.3; m2.ctl=(false,0,0,sv); self.go(m2,e);
      self.bits-=1; self.holes-=1; self.n[n as usize].c=NONE; self.n.truncate(l);} }
   R::Hole(n,env)=>self.fill(m,e,n,env)}
  self.env.truncate(el); self.cons.truncate(cl); }
 fn next(&mut self,e:usize){ if e+1<self.ex.len(){let s=self.env.clone();let c=self.cons.clone();let m=self.start(e+1);self.go(m,e+1);self.env=s;self.cons=c}
   else {let b=self.bits+4*self.holes; if b<=self.max{self.count+=1; println!("{} {}",b,self.show(self.root,self.names.len()));}} }
 fn bump(&mut self,n:u32,k:K,x:i32){ match k{K::False=>self.nf+=x,K::Bi(3)=>self.neq+=x,K::Bi(0)=>self.nop+=x,K::Var(i)=>{let g=self.n[n as usize].dep as i32-1-i as i32; if g==self.names.len() as i32-1{self.nown+=x} else if g==0{self.nop+=x}}_=>{}} }
 fn leaf(&mut self,m:&M,e:usize,n:u32,env:u32,k:K,c:i32){ self.bump(n,k,1); self.leaf2(m,e,n,env,k,c); self.bump(n,k,-1); }
 fn leaf2(&mut self,m:&M,e:usize,n:u32,env:u32,k:K,c:i32){ self.n[n as usize].k=k;self.bits+=c;self.holes-=1;let op=self.pend;let mut bn=NONE;
  if let K::Var(i)=k{let b=self.binder(n,i); if b!=NONE&&self.n[b as usize].need>0{self.n[b as usize].need-=1;self.pend-=1;bn=b}}
  let mut q=m.clone(); match m.st.last(){Some(F::Fun(V::Bi(3)))|Some(F::Fun(V::Eq1(_)))=>q.r=true,Some(F::MkC)=>q.f=true,_=>{}}
  if self.bits+self.lb(&q,e)<=self.max{let mut m2=m.clone();m2.ctl=(true,n,env,V::End);self.go(m2,e)}
  if bn!=NONE{self.n[bn as usize].need+=1} self.pend=op;self.bits-=c;self.holes+=1;self.n[n as usize].k=K::Hole;}
 fn fill(&mut self,m:M,e:usize,n:u32,env:u32){ let nd=self.n[n as usize]; let d=nd.dep; let par=nd.par; let pk=if par==NONE{K::Err}else{self.n[par as usize].k};
  let isfun=pk==K::App&&self.n[par as usize].a==n; let isarg=pk==K::App&&!isfun; let leta=isarg&&self.n[par as usize].leta;
  let top=m.st.last().copied(); let isf=|v:V|matches!(v,V::Clo(..)|V::Bi(_)|V::Eq1(_)|V::Dr(_));
  let scr=|v:V|matches!(v,V::Lst(..)|V::Pr(_)|V::Bool(_)|V::Int(_)|V::Con(_));
  if !leta{ for i in 0..d{ let mut x=env; for _ in 0..i{x=self.env[x as usize].1} let v=self.env[x as usize].0;
    let ok=match top{Some(F::Cs(..))=>scr(v),Some(F::Arg(..))|Some(F::Ap(_))=>isf(v),Some(F::Fun(V::Bi(b)))=>if b==1||b==2{matches!(v,V::Lst(..))}else{matches!(v,V::Dat(_))},Some(F::Fun(V::Eq1(_)))=>matches!(v,V::Dat(_)),_=>true};
    if ok{self.leaf(&m,e,n,env,K::Var(i),12)} } }
  let fpos=matches!(top,Some(F::Arg(..))|Some(F::Ap(_)))||matches!(top,Some(F::Fun(V::Clo(..))))||matches!(top,Some(F::MkC));
  if fpos&&!leta{for b in 0..6{if b==4{continue} self.leaf(&m,e,n,env,K::Bi(b),BC[b as usize])}}
  if !leta&&matches!(top,Some(F::Cs(..))){self.leaf(&m,e,n,env,K::False,11)} if !leta&&(matches!(top,Some(F::Fun(V::Bi(5))))||matches!(top,Some(F::Fun(V::Clo(..))))){for i in 1..3{self.leaf(&m,e,n,env,K::Int(i),18)}}
  let letbad=isfun&&{let pp=self.n[par as usize].par; pp!=NONE&&match self.n[pp as usize].k{K::App=>true,K::Case=>self.n[pp as usize].a==par,_=>false}};
  let brbad=pk==K::Lam&&{let q=self.n[par as usize].par; q!=NONE&&self.n[q as usize].k==K::Case&&self.n[q as usize].b==par&&self.n[q as usize].c==NONE&&{let r=self.n[q as usize].par; r!=NONE&&self.n[r as usize].k==K::App&&self.n[r as usize].a==q}};
  let rec=|s:&mut S,k:K,c:i32,kids:u8,dd:u8,need:u8|{ let l=s.n.len(); s.holes-=1; let a=s.new_hole(n,d+dd); let b=if kids>1{s.new_hole(n,d)}else{NONE};
    {let q=&mut s.n[n as usize];q.k=k;q.a=a;q.b=b;q.need=need;} s.bits+=c; s.pend+=need as i32; if need>0{s.n[par as usize].leta=true} if k==K::Con1{s.ncon+=1}
    if s.bits+s.lb(&m,e)<=s.max{let mut m2=m.clone();m2.ctl=(true,n,env,V::End);s.go(m2,e)}
    if k==K::Con1{s.ncon-=1} if need>0{s.n[par as usize].leta=false} s.pend-=need as i32; s.bits-=c; s.holes-=kids as i32; s.holes+=1; s.n[n as usize]=nd; s.n.truncate(l);};
  if fpos&&!letbad&&!brbad{rec(self,K::Lam,4,1,1,if isfun{2}else{0})}
  rec(self,K::App,4,2,0,0); rec(self,K::Case,6,2,0,0); if matches!(top,Some(F::Cs(..))){rec(self,K::Con1,14,1,0,0)}
 }
 fn show(&self,n:u32,d:usize)->String{let q=self.n[n as usize]; let v=|i:usize|if i<self.names.len(){self.names[i].to_string()}else{format!("v{}",i)}; match q.k{
  K::Hole=>"_".into(),K::Err=>"error".into(),K::Bi(b)=>BN[b as usize].into(),K::False=>"false".into(),K::Int(i)=>format!("{}",i),K::Val(_)=>"?".into(),K::Var(i)=>v(d-1-i as usize),
  K::Lam=>format!("(\\ {} {})",v(d),self.show(q.a,d+1)),K::App=>format!("[{} {}]",self.show(q.a,d),self.show(q.b,d)),K::Con1=>format!("(constr 1 {})",self.show(q.a,d)),
  K::Case=>format!("(case {} {}{}{})",self.show(q.a,d),self.show(q.b,d),if q.c==NONE{""}else{" "},if q.c==NONE{String::new()}else{self.show(q.c,d)})}}
}
fn main(){let a:Vec<String>=std::env::args().collect(); let mode=&a[1]; let max:i32=a[2].parse().unwrap(); let lim:f64=a[3].parse().unwrap(); let id=a.len()>4&&a[4]=="id";
 let mut s=S{n:vec![],env:vec![(V::End,0)],cons:vec![],d:vec![],bits:0,holes:0,pend:0,max,ex:vec![],nodes:0,t0:Instant::now(),lim,out:false,root:0,harn:None,g:0,names:vec![],ncon:0,count:0,nown:0,neq:0,nf:0,nop:0,wop:1};
 // fixed code: open, first, search, harness
 let var=|s:&mut S,i:u8|s.mk(K::Var(i),NONE,NONE,NONE);
 let open={ // \k x. case [unConstr x] (\_ fs. case fs k)
  let u=s.mk(K::Bi(0),NONE,NONE,NONE);let x=var(&mut s,0);let p=s.mk(K::App,u,x,NONE);let fs=var(&mut s,0);let k=var(&mut s,3);let c=s.mk(K::Case,fs,k,NONE);let l=s.mk(K::Lam,c,NONE,NONE);let l=s.mk(K::Lam,l,NONE,NONE);
  let c=s.mk(K::Case,p,l,NONE);let l=s.mk(K::Lam,c,NONE,NONE);s.mk(K::Lam,l,NONE,NONE)};
 let k2={let v=var(&mut s,1);let l=s.mk(K::Lam,v,NONE,NONE);s.mk(K::Lam,l,NONE,NONE)};
 // first = \x. open (\a _ a) x, with open spelled out
 let first={let o=s.mk(K::Val(V::Clo(open,0)),NONE,NONE,NONE);let p=s.mk(K::App,o,k2,NONE);let x=var(&mut s,0);let q=s.mk(K::App,p,x,NONE);s.mk(K::Lam,q,NONE,NONE)};
 let hit=if id{let v=var(&mut s,0);s.mk(K::Lam,v,NONE,NONE)}else{s.mk(K::Bi(1),NONE,NONE,NONE)};
 let search={ let p=var(&mut s,0);let q=var(&mut s,0);let pp=s.mk(K::App,p,q,NONE);let w=s.mk(K::Lam,pp,NONE,NONE);
  let t=var(&mut s,4);let h=var(&mut s,1);let th=s.mk(K::App,t,h,NONE);let s1=var(&mut s,2);let s2=var(&mut s,2);let ss=s.mk(K::App,s1,s2,NONE);let tl=var(&mut s,0);let c=s.mk(K::Case,tl,ss,NONE);
  let c=s.mk(K::Case,th,c,hit);let l=s.mk(K::Lam,c,NONE,NONE);let l=s.mk(K::Lam,l,NONE,NONE);let l=s.mk(K::Lam,l,NONE,NONE);let kn=s.mk(K::App,w,l,NONE);
  let u=s.mk(K::Bi(4),NONE,NONE,NONE);let r=var(&mut s,0);let ur=s.mk(K::App,u,r,NONE);let c=s.mk(K::Case,ur,kn,NONE);let l=s.mk(K::Lam,c,NONE,NONE);s.mk(K::Lam,l,NONE,NONE)};
 let miss=s.mk(K::Val(V::Miss),NONE,NONE,NONE); let harn=s.mk(K::Case,miss,miss,hit);
 // data
 let mut at=|s:&mut S,k:u8,t:u8,c:Vec<u16>|{s.d.push((k,t,c));(s.d.len()-1) as u16};
 let own=at(&mut s,2,0,vec![]); let refx=at(&mut s,2,0,vec![]); let refy=at(&mut s,2,0,vec![]);
 let mut item=|s:&mut S,r:u16|{let ad=at(s,2,0,vec![]);let mo=at(s,2,0,vec![]);let da=at(s,2,0,vec![]);let rs=at(s,2,0,vec![]);let o=at(s,0,0,vec![ad,mo,da,rs]);let i=at(s,0,0,vec![r,o]);(i,o,mo)};
 let (io,oo,mo)=item(&mut s,own); let (ix,_,_)=item(&mut s,refx); let (iy,_,_)=item(&mut s,refy);
 let o=V::Clo(open,0); let f=V::Clo(first,0); let sr=V::Clo(search,0);
 if mode=="T"||mode=="TM"{ s.names=vec!["open","own"]; s.harn=Some(harn); if mode=="TM"{s.wop=2}
   let want= if id {let q=s.d[io as usize].2.clone(); let _=q; V::Lst(io,1)} else if mode=="TM"{V::Dat(mo)} else {V::Dat(oo)};
   s.ex=vec![(vec![o,V::Dat(own),V::Dat(io)],want),(vec![o,V::Dat(own),V::Dat(ix)],V::Miss)];
 } else { s.names=vec!["open","first","search","own","ins"];
   let mut lists=vec![]; for l in [vec![ix,io,iy],vec![io],vec![io,ix],vec![ix,iy,io]]{s.d.push((1,0,l));lists.push((s.d.len()-1) as u16)}
   s.ex=lists.iter().map(|l|(vec![o,f,sr,V::Dat(own),V::Dat(*l)],V::Dat(mo))).collect(); }
 s.g=s.n.len(); let d=s.names.len() as u8; s.root=s.new_hole(NONE,d); let m=s.start(0); s.go(m,0);
 eprintln!("{} budget {} : {} solutions, {} nodes, {:.1}s {}",a[1],max,s.count,s.nodes,s.t0.elapsed().as_secs_f64(),if s.out{"TIMED OUT"}else{"complete"});
}
