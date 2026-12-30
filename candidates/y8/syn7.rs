// Needed-narrowing synthesis of the glue at the inputs search, with open, first and search as real code in scope.
// usage: syn2 T|M BUDGET SECONDS [id]     T: the test only.  M: the whole expression that yields the lock's value.
use std::time::Instant;
#[derive(Clone,Copy,PartialEq,Debug)] enum K{Hole,Var(u8),Lam,App,Case,Bi(u8),Err,Con1,False,Int(u8),Val(V)}
#[derive(Clone,Copy)] struct N{k:K,a:u32,b:u32,c:u32,par:u32,dep:u8,need:u8,leta:bool}
#[derive(Clone,Copy,PartialEq,Debug)] enum V{Clo(u32,u32),Bi(u8),Dat(u16),Lst(u16,u8),Pr(u16),Int(u8),Bool(bool),Con(u32),Eq1(u16),Miss,End,Dr(u8),K(u8),KA(u32),P,PV,TW,Mk(u16),Pay(u16),TT(u16),C1(u16,u8),C2(u16,u8,u32),Rs(u32)}
#[derive(Clone,Copy)] enum F{Arg(u32,u32),Fun(V),Ap(V),Cs(u32,u32),MkC}
const BN:[&str;9]=["#unConstrData","#headList","#tailList","#equalsData","#unListData","#dropList","#chooseList","#nullList","#mkCons"];
const BC:[i32;9]=[11,15,15,11,11,15,19,15,15];
const NONE:u32=u32::MAX;
// data: (kind, tag, children). kind 0 constr, 1 list, 2 atom
struct S{n:Vec<N>,env:Vec<(V,u32)>,cons:Vec<V>,d:Vec<(u8,u8,Vec<u16>)>,bits:i32,holes:i32,pend:i32,max:i32,ex:Vec<(Vec<V>,V)>,nodes:u64,t0:Instant,lim:f64,out:bool,root:u32,harn:Option<u32>,g:usize,names:Vec<&'static str>,ncon:i32,count:usize,kr:Vec<(u8,Vec<V>)>,free:bool,eqok:bool,ponce:bool,pn:i32,tw:bool,acc:u8,wt:Vec<Vec<V>>,want:Vec<Vec<V>>,req:bool,zed:bool,ld:Vec<i32>,used:Vec<i32>,oth:i32}
#[derive(Clone)] struct M{st:Vec<F>,ctl:(bool,u32,u32,V),steps:u32,eq:bool}
enum R{Hole(u32,u32),Val(V),Fail,Need1(u32,u32)}
fn s_glue(s:&S)->bool{s.want.len()>0}
impl S{
 fn hc(&mut self,c:Vec<u16>)->u16{ if let Some(i)=self.d.iter().position(|x|x.0==1&&x.2==c){return i as u16} self.d.push((1,0,c)); (self.d.len()-1) as u16 }
 fn norm(&mut self,v:V)->V{ if let V::Lst(d,o)=v{let c=self.d[d as usize].2[o as usize..].to_vec(); V::Lst(self.hc(c),0)}else{v} }

 fn mk(&mut self,k:K,a:u32,b:u32,c:u32)->u32{self.n.push(N{k,a,b,c,par:NONE,dep:0,need:0,leta:false});(self.n.len()-1) as u32}
 fn new_hole(&mut self,par:u32,dep:u8)->u32{self.n.push(N{k:K::Hole,a:NONE,b:NONE,c:NONE,par,dep,need:0,leta:false});self.holes+=1;(self.n.len()-1) as u32}
 fn binder(&self,mut n:u32,i:u8)->u32{let mut i=i as i32;loop{let p=self.n[n as usize].par; if p==NONE{return NONE} if self.n[p as usize].k==K::Lam{if i==0{return p} i-=1} n=p;}}
 fn start(&mut self,e:usize)->M{ self.env.truncate(1); self.cons.clear(); self.kr.clear(); let mut x=0u32;
  let gl=self.ex[e].0.clone(); let (gl,arg)=if self.harn.is_some(){(gl[..gl.len()-1].to_vec(),Some(gl[gl.len()-1]))}else{(gl,None)};
  for v in gl{self.env.push((v,x)); x=(self.env.len()-1) as u32}
  let mut st=vec![]; if self.wt.len()>0{for v in self.wt[e].iter().rev(){st.push(F::Ap(*v))}} if self.free{for v in self.ex[e].0.iter().rev(){st.push(F::Ap(*v))} return M{st,ctl:(true,self.root,0,V::End),steps:0,eq:true}} if let Some(h)=self.harn{st.push(F::Cs(h,0));st.push(F::Ap(arg.unwrap()));}
  M{st,ctl:(true,self.root,x,V::End),steps:0,eq:false}}
 fn run(&mut self,m:&mut M)->R{ loop{ m.steps+=1; if m.steps>3000{return R::Fail}
   if m.ctl.0{ let (n,env)=(m.ctl.1,m.ctl.2); let nd=self.n[n as usize]; let r=match nd.k{
      K::Hole=>return R::Hole(n,env), K::Err=>return R::Fail,
      K::Var(i)=>{let mut x=env; for _ in 0..i{x=self.env[x as usize].1} self.env[x as usize].0}
      K::Lam=>V::Clo(n,env), K::Bi(b)=>V::Bi(b), K::False=>V::Bool(false), K::Int(i)=>V::Int(i), K::Val(v)=>v,
      K::App=>{m.st.push(F::Arg(nd.b,env));m.ctl.1=nd.a;continue}
      K::Case=>{m.st.push(F::Cs(n,env));m.ctl.1=nd.a;continue}
      K::Con1=>{m.st.push(F::MkC);m.ctl.1=nd.a;continue}}; m.ctl=(false,0,0,r); }
   else { let v=m.ctl.3; match m.st.pop(){ None=>return R::Val(v),
      Some(F::MkC)=>{self.cons.push(v);m.ctl.3=V::Con(self.cons.len() as u32-1)}
      Some(F::Arg(b,env))=>{ if !matches!(v,V::Clo(..)|V::Bi(_)|V::Eq1(_)|V::Dr(_)|V::K(_)|V::KA(_)|V::P|V::PV|V::TW|V::Mk(_)|V::Pay(_)|V::TT(_)|V::C1(..)|V::C2(..)){return R::Fail} m.st.push(F::Fun(v));m.ctl=(true,b,env,V::End)}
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
   (V::TW,V::Dat(d)) if self.d[d as usize].0==0=>{self.tw=true;V::Bool(self.d[d as usize].1==1)}
   (V::Bi(6),V::Lst(d,o))=>V::C1(d,o), (V::C1(d,o),_)=>{self.cons.push(a);V::C2(d,o,self.cons.len() as u32-1)}
   (V::C2(d,o,i),_)=>if self.d[d as usize].2.len()==o as usize{self.cons[i as usize]}else{a},
   (V::Bi(7),V::Lst(d,o))=>V::Bool(self.d[d as usize].2.len()==o as usize),
   (V::Bi(8),V::Dat(x))=>V::Mk(x),
   (V::Mk(x),V::Lst(d,o))=>{let mut c=vec![x];c.extend_from_slice(&self.d[d as usize].2[o as usize..]);V::Lst(self.hc(c),0)}
   (V::TT(x),V::Dat(d))=>if x==d{self.cons.push(V::Lst(d,1));V::Con(self.cons.len() as u32-1)}else{V::Bool(false)},
   (V::Pay(x),V::Dat(d))=>V::Bool(x==d),
   (V::P,V::Int(0))=>V::Bi(1),
   (V::PV,V::Lst(..))=>{m.ctl=(false,0,0,a);return self.apply(m,V::Bi(1),a)}
   (V::K(n),_)=>{self.kr.push((n,vec![a])); let i=self.kr.len() as u32-1; if n==1{V::Rs(i)}else{V::KA(i)}}
   (V::KA(i),_)=>{let (n,mut l)=self.kr[i as usize].clone(); l.push(a); let c=l.len(); self.kr.push((n,l)); let j=self.kr.len() as u32-1; if c==n as usize{V::Rs(j)}else{V::KA(j)}}
   (V::Bi(5),V::Int(i))=>V::Dr(i),
   (V::Dr(i),V::Lst(d,o))=>V::Lst(d,(o+i).min(self.d[d as usize].2.len() as u8)),
   (V::Bi(0),V::Dat(d)) if self.d[d as usize].0==0=>V::Pr(d),
   (V::Bi(4),V::Dat(d)) if self.d[d as usize].0==1=>V::Lst(d,0),
   (V::Bi(1),V::Lst(d,o)) if (o as usize)<self.d[d as usize].2.len()=>V::Dat(self.d[d as usize].2[o as usize]),
   (V::Bi(2),V::Lst(d,o)) if (o as usize)<self.d[d as usize].2.len()=>V::Lst(d,o+1),
   (V::Bi(3),V::Dat(d))=>V::Eq1(d), (V::Eq1(x),V::Dat(y))=>{m.eq=true;V::Bool(x==y)}, _=>return false}; m.ctl=(false,0,0,r); true}
 fn lb(&self,m:&M,e:usize)->i32{ if self.ld.len()>0 { let nn=self.names.len(); let (ho,p)=(self.holes,self.pend); let mut c=0;let mut l=0; for i in 0..nn{if self.used[i]==0{c+=self.ld[i];if self.ld[i]>0{l+=1}}} if self.used[5]==0{c+=15;l+=1} if self.used[6]==0{c+=self.ld[nn];if self.ld[nn]>0{l+=1}} let mine=&self.n[self.g..]; let lam=mine.iter().any(|x|x.k==K::Lam); for i in self.oth..self.ld[nn+1]{c+=if i==self.oth{11}else{12};l+=1} if self.zed&&self.used[0]==0&&!mine.iter().any(|x|x.k==K::Case){c+=1}
     let b=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)}; return b.max(c+4*(l-ho).max(0)+4*(ho-l).max(0)); }
  if self.req { let (ho,p)=(self.holes,self.pend); let mut c=0; let mut l=0;
     for i in 0..5{if self.used[i]==0{c+=12;l+=1}} if self.used[5]==0{c+=11;l+=1} if self.used[6]==0{c+=11;l+=1} let mine=&self.n[self.g..]; let lam=mine.iter().any(|x|x.k==K::Lam); let cs=mine.iter().any(|x|x.k==K::Case);
     // a leaf that isn't one of the names is a list builtin (15) or a variable with its own lambda (16); the opened pair needs a case (6, not 4)
     for _ in self.oth..2{c+=if lam{12}else{15};l+=1} if !cs{c+=2}
     let b=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)}; return b.max(c+4*(l-ho).max(0)+4*(ho-l).max(0)); }
   let (ho,p)=(self.holes,self.pend); let mut x=if p>=ho{16*p-4*ho}else{12*p+4*(ho-p)};
   let hole=|n:u32|self.n[n as usize].k==K::Hole; let args=m.st.iter().filter(|f|matches!(f,F::Arg(b,_) if hole(*b))).count() as i32;
   let mut cat=0; let mut it=0; if !s_glue(self)&&!m.eq&&e==0{cat+=if m.st.iter().any(|f|matches!(f,F::Fun(V::Eq1(_)))){12}else if m.st.iter().any(|f|matches!(f,F::Fun(V::Bi(3)))){24}else{43-4*args.min(2)};it+=3}
   if self.harn.is_some()&&self.ncon==0{cat+=26;it+=1}
   if cat>0{x=x.max(cat+(12*p-36).max(0)+4*(ho-it-p).max(0))} x}
 fn go(&mut self,m:M,e:usize){ self.nodes+=1; if self.out{return} if self.nodes&0xffff==0&&self.t0.elapsed().as_secs_f64()>self.lim{self.out=true;return}
  let mut m=m; let el=self.env.len(); let cl=self.cons.len(); let kl=self.kr.len(); let want={let w=self.ex[e].1; self.norm(w)};
  match self.run(&mut m){
   R::Val(v)=>{let v=self.norm(v); let ok=if self.zed{if let V::Rs(i)=v{let a:Vec<V>=self.kr[i as usize].1.clone(); a.len()==self.want[e].len()&&a.iter().zip(self.want[e].clone()).all(|(x,y)|self.norm(*x)==self.norm(y))}else{false}}else if self.acc>0{let y=if self.acc==1{matches!(v,V::Bool(true)|V::Int(1))||matches!(v,V::Lst(d,o) if self.d[d as usize].2.len()==o as usize)}else{matches!(v,V::Bool(false)|V::Int(0))}; y==(want==V::Miss)}else if self.free&&self.want[e].len()>0{if let V::Rs(i)=v{let a:Vec<V>=self.kr[i as usize].1.clone(); a.len()==self.want[e].len()&&a.iter().zip(self.want[e].clone()).all(|(x,y)|self.norm(*x)==self.norm(y))}else{false}}else{v==want}; if ok{self.next(e)}}, R::Fail=>if self.acc>0{if want==V::End&&m.steps<=3000{self.next(e)}}else if !self.free&&want==V::End&&m.steps<=3000{self.next(e)},
   R::Need1(n,env)=>{ if n<self.g as u32{ if !self.free&&want==V::End{self.next(e)} } else if s_glue(self)&&!self.free&&want==V::End{self.next(e)} else if self.bits+1+self.lb(&m,e)<=self.max{
      let l=self.n.len(); let d=self.n[n as usize].dep; let h=self.new_hole(n,d); self.n[n as usize].c=h; self.bits+=1; let mut m2=m.clone(); m2.st.push(F::Cs(n,env));
      // replay the scrutinee: only bool true, nil, int 1 and constr 1 get here; constr 1 carries its field
      let sv=m.ctl.3; m2.ctl=(false,0,0,sv); self.go(m2,e);
      self.bits-=1; self.holes-=1; self.n[n as usize].c=NONE; self.n.truncate(l);} }
   R::Hole(n,env)=>if s_glue(self)&&want==V::End{self.next(e)}else{self.fill(m,e,n,env)}}
  self.env.truncate(el); self.cons.truncate(cl); self.kr.truncate(kl); }
 fn next(&mut self,e:usize){ if e+1<self.ex.len(){let s=self.env.clone();let c=self.cons.clone();let kk=self.kr.clone();let m=self.start(e+1);self.go(m,e+1);self.env=s;self.cons=c;self.kr=kk}
   else {let b=self.bits+4*self.holes; if b<=self.max{self.count+=1; println!("{} {}",b,self.show(self.root,self.names.len()));}} }
 fn bump(&mut self,n:u32,k:K,x:i32){ if self.ld.len()>0{ let nn=self.names.len() as i32; match k{K::Bi(8)=>self.used[5]+=x,K::Bi(0)=>self.used[6]+=x,K::Bi(_)=>self.oth+=x,K::Var(i)=>{let g=self.n[n as usize].dep as i32-1-i as i32; if g<nn{if (x>0&&self.used[g as usize]>0)||(x<0&&self.used[g as usize]>1){self.oth+=x} self.used[g as usize]+=x; if g==0{self.used[6]+=x}}else{self.oth+=x}}_=>{}} return}
  if !self.req{return} match k{K::Bi(3)=>self.used[5]+=x,K::Bi(0)=>self.used[6]+=x,K::Bi(_)=>self.oth+=x,K::Var(i)=>{let g=self.n[n as usize].dep as i32-1-i as i32; if g<5{self.used[g as usize]+=x}else{self.oth+=x}}_=>{}} }
 fn leaf(&mut self,m:&M,e:usize,n:u32,env:u32,k:K,c:i32){ self.bump(n,k,1);self.n[n as usize].k=k;self.bits+=c;self.holes-=1;let op=self.pend;let mut bn=NONE;
  if let K::Var(i)=k{let b=self.binder(n,i); if b!=NONE&&self.n[b as usize].need>0{self.n[b as usize].need-=1;self.pend-=1;bn=b}}
  if self.bits+self.lb(m,e)<=self.max{let mut m2=m.clone();m2.ctl=(true,n,env,V::End);self.go(m2,e)}
  if bn!=NONE{self.n[bn as usize].need+=1} self.pend=op;self.bits-=c;self.holes+=1;self.n[n as usize].k=K::Hole;self.bump(n,k,-1);}
 fn fill(&mut self,m:M,e:usize,n:u32,env:u32){ let nd=self.n[n as usize]; let d=nd.dep; let par=nd.par; let pk=if par==NONE{K::Err}else{self.n[par as usize].k};
  let isfun=pk==K::App&&self.n[par as usize].a==n; let isarg=pk==K::App&&!isfun; let leta=isarg&&self.n[par as usize].leta;
  let top=m.st.last().copied(); let isf=|v:V|matches!(v,V::Clo(..)|V::Bi(_)|V::Eq1(_)|V::Dr(_)|V::K(_)|V::KA(_)|V::P|V::PV|V::TW|V::Mk(_)|V::Pay(_)|V::TT(_)|V::C1(..)|V::C2(..));
  let scr=|v:V|matches!(v,V::Lst(..)|V::Pr(_)|V::Bool(_)|V::Int(_)|V::Con(_));
  if !leta{ for i in 0..d{ let mut x=env; for _ in 0..i{x=self.env[x as usize].1} let v=self.env[x as usize].0;
    let ok=match top{Some(F::Cs(..))=>scr(v),Some(F::Arg(..))|Some(F::Ap(_))=>isf(v),Some(F::Fun(V::Bi(b)))=>if b==1||b==2||b==6||b==7{matches!(v,V::Lst(..))}else if b==5{matches!(v,V::Int(_))}else{matches!(v,V::Dat(_))},Some(F::Fun(V::Eq1(_)))=>matches!(v,V::Dat(_)),Some(F::Fun(V::Dr(_)))=>matches!(v,V::Lst(..)),_=>true};
    let isp=self.ponce&&matches!(v,V::P|V::PV); if ok&&!(isp&&self.pn>0){if isp{self.pn+=1} self.leaf(&m,e,n,env,K::Var(i),12); if isp{self.pn-=1}} } }
  let fpos=matches!(top,Some(F::Arg(..))|Some(F::Ap(_)))||matches!(top,Some(F::Fun(V::Clo(..))))||matches!(top,Some(F::MkC));
  if fpos&&!leta{for b in 0..(if self.acc>0{8}else if self.ld.len()>0{9}else{6}){ if self.ld.len()>0&&(b==3||b==4||b==6||b==7){continue}if s_glue(self)&&((b==3&&!self.eqok)||(b==4&&self.wt.len()==0)){continue} self.leaf(&m,e,n,env,K::Bi(b),BC[b as usize])}}
  if !leta&&!s_glue(self)&&matches!(top,Some(F::Cs(..))){self.leaf(&m,e,n,env,K::False,11)} if s_glue(self)&&!leta&&!matches!(top,Some(F::Arg(..))|Some(F::Ap(_))|Some(F::Cs(..))){for i in 0..2{self.leaf(&m,e,n,env,K::Int(i),18)}}
  let letbad=isfun&&{let pp=self.n[par as usize].par; pp!=NONE&&match self.n[pp as usize].k{K::App=>true,K::Case=>self.n[pp as usize].a==par,_=>false}};
  let brbad=pk==K::Lam&&{let q=self.n[par as usize].par; q!=NONE&&self.n[q as usize].k==K::Case&&self.n[q as usize].b==par&&self.n[q as usize].c==NONE&&{let r=self.n[q as usize].par; r!=NONE&&self.n[r as usize].k==K::App&&self.n[r as usize].a==q}};
  let rec=|s:&mut S,k:K,c:i32,kids:u8,dd:u8,need:u8|{ let l=s.n.len(); s.holes-=1; let a=s.new_hole(n,d+dd); let b=if kids>1{s.new_hole(n,d)}else{NONE};
    {let q=&mut s.n[n as usize];q.k=k;q.a=a;q.b=b;q.need=need;} s.bits+=c; s.pend+=need as i32; if need>0{s.n[par as usize].leta=true} if k==K::Con1{s.ncon+=1}
    if s.bits+s.lb(&m,e)<=s.max{let mut m2=m.clone();m2.ctl=(true,n,env,V::End);s.go(m2,e)}
    if k==K::Con1{s.ncon-=1} if need>0{s.n[par as usize].leta=false} s.pend-=need as i32; s.bits-=c; s.holes-=kids as i32; s.holes+=1; s.n[n as usize]=nd; s.n.truncate(l);};
  if fpos&&!letbad&&!brbad{rec(self,K::Lam,4,1,1,if isfun{2}else{0})}
  rec(self,K::App,4,2,0,0); rec(self,K::Case,6,2,0,0); if !s_glue(self)&&matches!(top,Some(F::Cs(..))){rec(self,K::Con1,14,1,0,0)}
 }
 fn show(&self,n:u32,d:usize)->String{let q=self.n[n as usize]; let v=|i:usize|if i<self.names.len(){self.names[i].to_string()}else{format!("v{}",i)}; match q.k{
  K::Hole=>"_".into(),K::Err=>"error".into(),K::Bi(b)=>BN[b as usize].into(),K::False=>"false".into(),K::Int(i)=>format!("{}",i),K::Val(_)=>"?".into(),K::Var(i)=>v(d-1-i as usize),
  K::Lam=>format!("(\\ {} {})",v(d),self.show(q.a,d+1)),K::App=>format!("[{} {}]",self.show(q.a,d),self.show(q.b,d)),K::Con1=>format!("(constr 1 {})",self.show(q.a,d)),
  K::Case=>format!("(case {} {}{}{})",self.show(q.a,d),self.show(q.b,d),if q.c==NONE{""}else{" "},if q.c==NONE{String::new()}else{self.show(q.c,d)})}}
}
fn main(){let a:Vec<String>=std::env::args().collect(); let mode=&a[1]; let max:i32=a[2].parse().unwrap(); let lim:f64=a[3].parse().unwrap(); let id=a.len()>4&&a[4]=="id";
 let mut s=S{n:vec![],env:vec![(V::End,0)],cons:vec![],d:vec![],bits:0,holes:0,pend:0,max,ex:vec![],nodes:0,t0:Instant::now(),lim,out:false,root:0,harn:None,g:0,names:vec![],ncon:0,count:0,kr:vec![],free:false,eqok:false,ponce:false,pn:0,tw:false,acc:0,wt:vec![],want:vec![],req:false,zed:false,ld:vec![],used:vec![0;8],oth:0};
 // fixed code: open, first, search, harness
 let var=|s:&mut S,i:u8|s.mk(K::Var(i),NONE,NONE,NONE);
 let open={ // \k x. case [unConstr x] (\_ fs. case fs k)
  let u=s.mk(K::Bi(0),NONE,NONE,NONE);let x=var(&mut s,0);let p=s.mk(K::App,u,x,NONE);let fs=var(&mut s,0);let k=var(&mut s,3);let c=s.mk(K::Case,fs,k,NONE);let l=s.mk(K::Lam,c,NONE,NONE);let l=s.mk(K::Lam,l,NONE,NONE);
  let c=s.mk(K::Case,p,l,NONE);let l=s.mk(K::Lam,c,NONE,NONE);s.mk(K::Lam,l,NONE,NONE)};
 let k2={let v=var(&mut s,1);let l=s.mk(K::Lam,v,NONE,NONE);s.mk(K::Lam,l,NONE,NONE)};
 // first = \x. open (\a _ a) x, with open spelled out
 let first={let o=s.mk(K::Val(V::Clo(open,0)),NONE,NONE,NONE);let p=s.mk(K::App,o,k2,NONE);let x=var(&mut s,0);let q=s.mk(K::App,p,x,NONE);s.mk(K::Lam,q,NONE,NONE)};
 let hit=if mode=="F"&&a.len()>4&&a[4]!="id"{s.mk(K::Bi(a[4].parse().unwrap()),NONE,NONE,NONE)}else if id{let v=var(&mut s,0);s.mk(K::Lam,v,NONE,NONE)}else{s.mk(K::Bi(1),NONE,NONE,NONE)};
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
 if let Some(sp)=mode.strip_prefix("O:"){ // O:ARGS:WANT:TAGS e.g. O:kx:ht:01
   s.free=true; let p:Vec<&str>=sp.split(':').collect(); 
   for t in p[2].bytes(){ let t=t-b'0'; let a1=at(&mut s,2,0,vec![]);let b1=at(&mut s,2,0,vec![]);let c1=at(&mut s,2,0,vec![]);
     let y=at(&mut s,0,0,vec![a1,b1]); let lx=at(&mut s,0,t,vec![y,c1]);
     let vals=|c:u8|match c{b'h'=>V::Dat(y),b't'=>V::Lst(lx,1),b'f'=>V::Lst(lx,0),b'g'=>V::Int(t),b'H'=>V::Dat(a1),b'T'=>V::Lst(y,1),b's'=>V::Dat(c1),_=>panic!()};
     let w:Vec<V>=p[1].bytes().map(vals).collect(); let direct=!p[0].contains('k');
     let l0=at(&mut s,1,0,vec![lx,c1]);
     let ar:Vec<V>=p[0].bytes().map(|c|match c{b'k'=>V::K(w.len() as u8),b'x'=>V::Dat(lx),b'l'=>V::Lst(l0,0),_=>panic!()}).collect();
     s.ex.push((ar,if direct{w[0]}else{V::End})); s.want.push(if direct{vec![]}else{w}); }
 } else if let Some(sp)=mode.strip_prefix("N:"){ // N:ACC:WAITING:NAMED
   let p:Vec<&str>=sp.split(':').collect(); s.acc=p[0].parse().unwrap(); s.names=vec!["fields","T"]; for c in p[2].bytes(){s.names.push(match c{b'r'=>"rest",b'X'=>"X",_=>"nil"})}
   for t in 0..5usize{ let a0=at(&mut s,2,0,vec![]); let w=at(&mut s,0,(t==3) as u8,vec![a0]); let z=at(&mut s,2,0,vec![]);
     let f=at(&mut s,1,0,if t==1||t==4{vec![w,z]}else{vec![w]}); let r=at(&mut s,1,0,if t==2||t==4{vec![z]}else{vec![]}); let ni=at(&mut s,1,0,vec![]); let x=at(&mut s,2,0,vec![]);
     let vl=|c:u8|match c{b'r'=>V::Lst(r,0),b'X'=>V::Dat(x),_=>V::Lst(ni,0)};
     let mut g=vec![V::Lst(f,0),V::TW]; g.extend(p[2].bytes().map(vl)); s.ex.push((g,if t==0{V::Miss}else{V::End})); s.want.push(vec![]); s.wt.push(p[1].bytes().map(vl).collect()); }
 } else if mode=="S2"||mode=="L2"||mode=="L6" { s.names=vec!["open","x"]; // second field of a record; second and seventh+eighth of a list
   let c:Vec<u16>=(0..9).map(|_|at(&mut s,2,0,vec![])).collect(); let r=at(&mut s,if mode=="S2"{0}else{1},0,c.clone());
   s.ex.push((vec![V::Clo(open,0),if mode=="S2"{V::Dat(r)}else{V::Lst(r,0)}],V::Dat(c[1]))); s.want.push(vec![]);
 } else if mode=="D" { s.names=vec!["open","search","T","ins"]; // from the lock's test to the value
   for t in 0..4usize{ let v:Vec<(u16,u16,u16)>=(0..3).map(|_|{let r=at(&mut s,2,0,vec![]);item(&mut s,r)}).collect(); let l=match t{0=>vec![v[1].0,v[0].0,v[2].0],1=>vec![v[0].0],2=>vec![v[0].0,v[1].0],_=>vec![v[1].0,v[2].0]};
     let l=at(&mut s,1,0,l); s.ex.push((vec![V::Clo(open,0),sr,V::TT(v[0].0),V::Dat(l)],if t<3{V::Dat(v[0].2)}else{V::End})); s.want.push(vec![]); s.wt.push(vec![]); }
 } else if mode=="A"||mode=="B" { // A: the winner's fields to (credential, w before L), the rest of the fields waiting. B: the lock's output to its value before L.
   s.names=if mode=="A"{vec!["open","L","fields","Z"]}else{vec!["open","L","out"]}; s.ld=if mode=="A"{vec![0,12,12,12,11,2]}else{vec![0,12,12,11,1]}; s.zed=mode=="A";
   for t in 0..2usize{ let v:Vec<u16>=(0..9).map(|_|at(&mut s,2,0,vec![])).collect(); let l=at(&mut s,1,0,vec![v[0],v[1]]);
     if mode=="A"{ let c=at(&mut s,0,t as u8,vec![v[2]]); let w=at(&mut s,0,0,vec![c,v[3]]); let f=at(&mut s,1,0,if t==0{vec![w]}else{vec![w,v[4]]}); let pl=at(&mut s,1,0,vec![w,v[0],v[1]]);
       s.ex.push((vec![V::Clo(open,0),V::Lst(l,0),V::Lst(f,0),V::K(3)],V::Miss)); s.want.push(vec![V::Dat(c),V::Lst(pl,0),V::Lst(f,1)]); }
     else { let o=at(&mut s,0,0,vec![v[2],v[3],v[4],v[5]]); let pl=at(&mut s,1,0,vec![v[3],v[0],v[1]]); s.ex.push((vec![V::Clo(open,0),V::Lst(l,0),V::Dat(o)],V::Lst(pl,0))); s.want.push(vec![]); }
     s.wt.push(vec![]); }
 } else if mode=="F" { s.names=vec!["search","E","txr","cred","poster"]; s.req=true; s.eqok=true; let pay=at(&mut s,2,0,vec![]); let po=at(&mut s,2,0,vec![]);
   for t in 0..6usize{ let mut c:Vec<u16>=(0..8).map(|_|at(&mut s,2,0,vec![])).collect(); let mut g:Vec<u16>=(0..2).map(|_|at(&mut s,2,0,vec![])).collect(); if t==0||t==3{g[0]=pay} if t==1{g[1]=pay} if t==2||t==4{g=vec![pay]}
     c[1]=at(&mut s,1,0,g); c[0]=at(&mut s,1,0,vec![]); let k=if t==2{po}else{at(&mut s,2,0,vec![])}; let cr=at(&mut s,0,(t==3||t==4) as u8,vec![k]); let tx=at(&mut s,1,0,c);
     s.ex.push((vec![sr,V::Pay(pay),V::Lst(tx,0),V::Dat(cr),V::Dat(po)],if t<3{V::Bool(t==2)}else{V::End})); s.want.push(vec![]); s.wt.push(vec![]); }
 } else if mode=="C" { s.names=vec!["search","E","txr"]; let pay=at(&mut s,2,0,vec![]);
   for t in 0..5usize{ let mut c:Vec<u16>=(0..6).map(|_|at(&mut s,2,0,vec![])).collect(); let mut g:Vec<u16>=(0..2).map(|_|at(&mut s,2,0,vec![])).collect(); if t==0{g[0]=pay} if t==1{g[1]=pay} if t==2{g=vec![pay]}
     c[1]=at(&mut s,1,0,g.clone()); let refs=at(&mut s,2,0,vec![]); c[0]=at(&mut s,1,0,if t==4{vec![pay,refs]}else{vec![refs]}); let k=at(&mut s,2,0,vec![]); let cf=at(&mut s,1,0,vec![k]); let tx=at(&mut s,1,0,c);
     s.ex.push((vec![sr,V::Pay(pay),V::Lst(tx,0)],if t<3{V::Dat(k)}else{V::End})); s.want.push(vec![]); s.wt.push(vec![V::Lst(cf,0)]); }
 } else if mode=="J"||mode=="JV"{ s.names=vec!["open","w","P","poster"]; s.eqok=true; s.ponce=true; let pv=if mode=="JV"{V::PV}else{V::P};
   let po=at(&mut s,2,0,vec![]);
   for t in 0..3u8{ let k=if t==2{po}else{at(&mut s,2,0,vec![])};let st=at(&mut s,2,0,vec![]);let c=at(&mut s,0,(t==1) as u8,vec![k]);let w=at(&mut s,0,0,vec![c,st]);
     s.ex.push((vec![V::Clo(open,0),V::Dat(w),pv,V::Dat(po)],if t==1{V::End}else{V::Bool(t==2)})); s.want.push(vec![]); }
   s.ex.swap(1,2);
 } else if mode=="W"||mode=="V"||mode=="W1"{ s.ponce=true; s.names=if mode=="W1"{vec!["open","first","w","P"]}else{vec!["open","w","P"]};
   let pv=if mode=="V"{V::PV}else{V::P};
   for t in 0..2u8{ let k=at(&mut s,2,0,vec![]);let st=at(&mut s,2,0,vec![]);let c=at(&mut s,0,t,vec![k]);let w=at(&mut s,0,0,vec![c,st]);
     let mut g=vec![V::Clo(open,0)]; if mode=="W1"{g.push(V::Clo(first,0))} g.push(V::Dat(w)); g.push(pv); s.ex.push((g,if t==0{V::Dat(k)}else{V::End})); s.want.push(vec![]); }
 } else if mode=="T"{ s.names=vec!["open","first","own"]; s.harn=Some(harn);
   let want= if id {let q=s.d[io as usize].2.clone(); let _=q; V::Lst(io,1)} else {V::Dat(oo)};
   s.ex=vec![(vec![o,f,V::Dat(own),V::Dat(io)],want),(vec![o,f,V::Dat(own),V::Dat(ix)],V::Miss)];
 } else { s.names=vec!["open","first","search","own","ins"];
   let mut lists=vec![]; for l in [vec![ix,io,iy],vec![io],vec![io,ix],vec![ix,iy,io]]{s.d.push((1,0,l));lists.push((s.d.len()-1) as u16)}
   s.ex=lists.iter().map(|l|(vec![o,f,sr,V::Dat(own),V::Dat(*l)],V::Dat(mo))).collect(); }
 s.g=s.n.len(); let d=if s.free{0}else{s.names.len() as u8}; s.root=s.new_hole(NONE,d); let m=s.start(0); s.go(m,0);
 eprintln!("{} budget {} : {} solutions, {} nodes, {:.1}s {}",a[1],max,s.count,s.nodes,s.t0.elapsed().as_secs_f64(),if s.out{"TIMED OUT"}else{"complete"});
}
