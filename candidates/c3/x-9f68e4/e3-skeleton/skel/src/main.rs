// skel: the escrow as a stack machine with two scored runs side by side (award, refund). See ../memo.md
use std::collections::HashMap;
use std::hash::{BuildHasherDefault, Hasher};
#[derive(Default)] struct Id(u64);
impl Hasher for Id { fn finish(&self)->u64{self.0} fn write(&mut self,_:&[u8]){} fn write_u128(&mut self,x:u128){self.0=x as u64} }
type C = u16; type Pr = (C, C);
// ---- values. D(d) data, P(d) opened pair, G(d) tag, I(d) integer, F(d,i) fields from i on
const D:C=0; const P:C=32; const G:C=64; const I:C=96;
const JK:C=128; const NEL:C=129; const NIL:C=130; const M0:C=131; const M1:C=132; const ACC:C=133; const FALSE:C=134; const ANY:C=135; const UNIT:C=136; const NO:C=137;
const fn f(d:C,i:C)->C{256+d*17+i}
const NC:usize=700;
const CTX:C=0;const TX:C=1;const RED:C=2;const INFO:C=3;const OWN:C=4;const OPT:C=5;const DAT:C=6;const CRE:C=7;const DL:C=8;const INS:C=9;const OUTS:C=10;const RANGE:C=11;const SIGS:C=12;const REDS:C=13;const LB:C=14;const BND:C=15;const CLO:C=16;const START:C=17;const W:C=18;const CRED:C=19;const KEY:C=20;const OUTO:C=21;const VAL:C=22;
const ND:usize=23;
const NAMES:[&str;ND]=["ctx","tx","red","info","own","opt","dat","cre","dl","ins","outs","range","sigs","reds","lb","bnd","closed","start","w","cred","key","outo","val"];
const PAR:[(C,C);ND]=[(99,0),(CTX,0),(CTX,1),(CTX,2),(INFO,0),(INFO,1),(OPT,0),(DAT,0),(DAT,1),(TX,0),(TX,2),(TX,7),(TX,8),(TX,9),(RANGE,0),(LB,0),(LB,1),(BND,0),(RED,0),(W,0),(CRED,0),(99,0),(OUTO,1)];
const NF:[[C;ND];2]=[[3,16,1,2,0,1,2,0,0,0,0,2,0,0,2,0,0,0,2,1,0,4,0],[3,16,0,2,0,1,2,0,0,0,0,2,0,0,2,1,0,0,0,0,0,0,0]];
const TAG:[[C;ND];2]=[[0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,9,1,0,0,0,0,0,0],[0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0]];
fn ex(p:usize,d:C)->bool{ match d {W|CRED|KEY|OUTO|VAL=>p==0, START=>p==1, _=>true} }
fn openable(p:usize,d:C)->bool{ex(p,d)&&NF[p][d as usize]>0}
fn child(p:usize,d:C,i:C)->C{for c in 1..ND{if PAR[c]==(d,i)&&ex(p,c as C){return c as C}}JK}
// ---- facts
const SA:u16=1;const SR:u16=2;const T0:u16=4;const F0:u16=8;const R1:u16=16;const K0:u16=32;const NP:u16=64;const OUT:u16=128;const T1:u16=256;const FN:u16=512;const TI:u16=1024;
const AM:u16=SA|T0|F0|R1|K0|NP|OUT; const RM:u16=SR|T1|FN|TI; const PM:[u16;2]=[AM,RM];
#[derive(PartialEq,Clone,Copy,Debug)] enum L{Non,Nil,Fact(u16),Unk,Not}
fn lk(p:usize,c:C)->L{ match c{NEL|M0=>L::Non,NIL=>L::Nil,M1=>if p==0{L::Fact(R1)}else{L::Unk},
  c if c>=256=>{let d=(c-256)/17;let i=(c-256)%17; if d==RED{ if p==0{ if i==0{L::Non}else{L::Fact(F0)} } else {L::Fact(FN)} } else if d==BND&&p==0{L::Unk} else if i<NF[p][d as usize]{L::Non} else {L::Nil}}, _=>L::Not}}
fn sat(p:usize,w:C,v:C)->Option<u16>{ if w==NO||w==ANY||w==v{return Some(0)} match w{
  NEL=>if lk(p,v)==L::Non{Some(0)}else{None},
  ACC=>match lk(p,v){L::Fact(x)=>Some(x),L::Nil=>Some(0),_=>if v==G+RED&&p==1{Some(T1)}else if v==G+INFO||v==G+CLO{Some(0)}else{None}},
  FALSE=>if p==0&&v==G+RED{Some(T0)}else if p==0&&v==G+CRED{Some(K0)}else if v>=G&&v<I&&v!=G+RED&&TAG[p][(v-G) as usize]==0{Some(0)}else{None},
  _=>None}}
fn sat2(w:Pr,v:Pr)->Option<u16>{Some(sat(0,w.0,v.0)?|sat(1,w.1,v.1)?)}
#[derive(Clone,PartialEq,Debug)] struct St{m:u8,s:u16,w:Pr,env:Vec<Pr>,st:Vec<Pr>}   // st: top is last
#[derive(Clone,Debug)] enum Op{Leaf(&'static str),Var(Pr),Lam,Open,CaseL,OpenV,AsF,AsA,Split,Let,LetAny,Push(Pr),Conv,B(&'static str,u8),Drop(C,u8),Sig(u8),Pay(u8,u8,u8),Int(u8)}
struct Mv{c:i32,op:Op,sub:Vec<St>}
struct Cfg{lets:bool,push:bool,again:bool,open:bool,step:f64,bit:f64}
const UNC:f64=3.623;
const EQ8:f64=64.755+1.967*8.0+0.058; const EQ17:f64=64.755+1.967*17.0+0.058; const EQ55:f64=64.755+1.967*55.0+0.058;
struct M{cfg:Cfg,memo:HashMap<u128,(i32,bool),BuildHasherDefault<Id>>,topo:[Vec<(C,Vec<C>)>;2],n:u64,odyn:(f64,f64),wdyn:(f64,f64),maxn:u64,trace:bool,depth:usize,tally:HashMap<String,u64>}
fn has(b:&[u64;11],c:C)->bool{b[c as usize/64]>>(c%64)&1==1} fn put(b:&mut[u64;11],c:C){b[c as usize/64]|=1<<(c%64)}
impl M{
 fn nd(&self,m:u8,bits:f64,steps:f64,run:f64)->i32{let w=if m==0{1.0}else{0.5};((bits*self.cfg.bit+w*(steps*self.cfg.step+run))*1000.0).round() as i32}
 fn direct(&self,p:usize,st:&St,b:&mut[u64;11]){ let s=st.s; let w=if p==0{st.w.0}else{st.w.1}; put(b,w);
  if s&(if p==0{SA}else{SR})!=0{put(b,D+CRE);put(b,D+SIGS)}
  if p==0{ if s&OUT!=0{for x in [D+W,D+VAL,D+OUTS,f(LB,1)]{put(b,x)} if s&F0!=0{put(b,G+RED);}}
   if s&T0!=0{put(b,G+RED)} if s&F0!=0{put(b,f(RED,1))} if s&K0!=0{put(b,G+CRED)} if s&NP!=0{put(b,D+CRE);put(b,D+KEY)} if s&R1!=0{put(b,M1)}
  } else { if s&T1!=0{put(b,G+RED)} if s&FN!=0{put(b,f(RED,0))} if s&TI!=0{put(b,I+START);put(b,I+DL)} }
  if st.m==0&&(s&!(SA|SR)!=0||st.w.0!=st.w.1){put(b,G+RED);put(b,f(RED,0))}
 }
 // useful[c]: directly wanted, or something below it is and isn't in a name yet
 fn useful(&self,p:usize,st:&St)->([u64;11],[u64;11]){ let mut e=[0u64;11]; for x in &st.env{let c=if p==0{x.0}else{x.1}; put(&mut e,c)} let mut u=[0u64;11]; self.direct(p,st,&mut u);
  for (c,ch) in &self.topo[p]{ if !has(&u,*c)&&ch.iter().any(|x|has(&u,*x)&&!has(&e,*x)){put(&mut u,*c)} } (u,e)}
 fn canon(&self,st:&St)->(St,[[u64;11];2],[[u64;11];2]){ let mut us=[[0u64;11];2]; let mut es=[[0u64;11];2]; for p in 0..2{ if st.m as usize==2-p{continue} let (u,e)=self.useful(p,st); us[p]=u; es[p]=e; }
  let ch=st.s&(F0|R1|FN)!=0;
  let g=|x:Pr|{ let q=|p:usize,c:C|->C{ if st.m as usize==2-p{return NO} if has(&us[p],c)&&c!=JK{return c} match lk(p,c){L::Non if ch=>NEL,L::Nil if ch=>NIL,_=>JK}}; (q(0,x.0),q(1,x.1))};
  let mut env:Vec<Pr>=st.env.iter().map(|x|g(*x)).filter(|x|!matches!(x.0,JK|NO|NIL)||!matches!(x.1,JK|NO|NIL)).collect(); env.sort_unstable(); env.dedup();
  (St{m:st.m,s:st.s,w:st.w,env,st:st.st.iter().map(|x|g(*x)).collect()},us,es)}
 fn key(&self,s:&St)->u128{ let mut a:u64=0x9E3779B97F4A7C15; let mut b:u64=0xD1B54A32D192ED03; let mut f=|x:u64|{a=(a^x).wrapping_mul(0x9FB21C651E98DF25);a^=a>>29;b=(b.rotate_left(23)^x).wrapping_mul(0xE7037ED1A0B428DB);b^=b>>31;};
  f((s.m as u64)<<32|s.s as u64); f((s.w.0 as u64)<<16|s.w.1 as u64|1<<40); for x in &s.env{f((x.0 as u64)<<16|x.1 as u64)} f(1<<50); for x in &s.st{f((x.0 as u64)<<16|x.1 as u64)} (a as u128)<<64|b as u128}
 // ---- a cost nothing can go under. Each record still to open and each element still to fetch is its own piece of code; so is each fact.
 // An item is (id, bits, steps, run, which searches could hand it over for free: 1 signers', 2 payment's)
 fn h(&self,st:&St)->i32{ let bit=self.cfg.bit; let stp=self.cfg.step; let s=st.s; let mut bits=0.0; let mut run=0.0; let mut nsearch=[0u8;2];
  let mut items:[Vec<(u16,f64,f64,f64,u8)>;2]=[vec![],vec![]];
  for p in 0..2{ if st.m as usize==2-p{continue} let mut ev=[0u64;11]; let mut sk=[0u64;11]; for x in &st.env{put(&mut ev,if p==0{x.0}else{x.1})} for x in &st.st{put(&mut sk,if p==0{x.0}else{x.1})}
   let av=|c:C|has(&ev,c)||has(&sk,c); let got_out=av(VAL)||av(OUTO)||av(P+OUTO)||av(f(OUTO,0))||av(f(OUTO,1)); let mut b=[0u64;11]; let w=if p==0{st.w.0}else{st.w.1}; let mut todo:Vec<C>=vec![]; let mut vneed=false;
   if (w<ACC||w>=256)&&w!=NEL&&w!=NIL{todo.push(w)}
   if s&(if p==0{SA}else{SR})!=0{todo.push(CRE);todo.push(SIGS);nsearch[p]|=1}
   if p==0{ if s&OUT!=0{ nsearch[0]|=2; todo.push(W);todo.push(OUTS); if !got_out{vneed=true;} } if s&T0!=0{todo.push(G+RED)} if s&F0!=0{todo.push(f(RED,1))} if s&K0!=0{todo.push(G+CRED)} if s&NP!=0{todo.push(CRE);todo.push(KEY)} if s&R1!=0{todo.push(M1)} }
   else { if s&T1!=0{todo.push(G+RED)} if s&FN!=0{todo.push(f(RED,0))} if s&TI!=0{todo.push(START);todo.push(DL)} }
   if (w==VAL||w==OUTO)&&!got_out{vneed=true} if vneed{todo.push(INS);todo.push(OWN)} let mut late=false;
   while let Some(c)=todo.pop(){ if c==OUTO&&!got_out&&!vneed{vneed=true;todo.push(INS);todo.push(OWN);} if has(&b,c)||av(c)||c==VAL||c==OUTO{continue} put(&mut b,c);
     let mut opn=|d:C,todo:&mut Vec<C>|{ if av(P+d){return} let id=d; if items[p].iter().any(|x|x.0==id){return} let named=has(&ev,d)&&!has(&sk,d); let inl=33.0*bit+0.5*(4.0*stp+UNC); let o=(if named{32.0}else{16.0},if named{4.0}else{2.0}+self.odyn.0);
       let oc=o.0*bit+0.5*(o.1*stp+self.odyn.1); if self.cfg.open&&oc<=inl{items[p].push((id,o.0,o.1,self.odyn.1,0))}else{ items[p].push((id,if self.cfg.open{o.0.min(33.0)}else{33.0},4.0,UNC,0)) } todo.push(d); };
     let (d,i)= if c<32{ if PAR[c as usize].0>90{continue} PAR[c as usize] } else if c<64{ opn(c-32,&mut todo); continue } else if c<96{ opn(c-64,&mut todo); continue } else if c<128{todo.push(c-I);continue} else if c==M0{todo.push(REDS);continue} else if c==M1{todo.push(M0);continue} else if c>=256{((c-256)/17,(c-256)%17)} else {continue};
     let mut best:Option<(f64,f64)>=None; let mut near=99; for j in 0..=i{ if av(f(d,j)){ let off=i-j; near=near.min(off); let t=if off==0||d==TX&&i>=7{(15.0,2.0)}else{(25.0,4.0)}; if best.map_or(true,|b|t.0<b.0){best=Some(t)} } }
     if best.is_none(){ opn(d,&mut todo); if i>=1{ best=Some(if i==1||d==TX&&i>=7{(15.0,2.0)}else{(25.0,4.0)}) } }
     if d==TX&&i>=7&&near>2{late=true}
     if c<32{ if let Some((eb,es))=best{ let fr=(if c!=SIGS&&c!=CRE{1}else{0})|(if p==0&&!matches!(c,OUTS|W|INS|OWN){2}else{0}); items[p].push((1000+c,eb,es,0.0,fr)); } }
   }
   if late{items[p].push((2000,37.0,4.0,8.4,0))}
   let mut ad=|b:f64,n:f64,r:f64|{bits+=b; run+=0.5*(n*stp+r)};
   if st.m!=0&&st.st.is_empty()&&(w<ACC||w>=256)&&w!=NIL&&(w==NEL||av(w)){ad(12.0,1.0,0.0)}
   if s&(if p==0{SA}else{SR})!=0{ ad(if st.m!=0||p==0{43.0}else{0.0},5.0+self.wdyn.0,self.wdyn.1+EQ8) }
   if p==0{ if s&OUT!=0{ ad(31.0+31.0+35.0+23.0+78.0,20.0+self.wdyn.0,self.wdyn.1+EQ55+3.44+14.1+3.7); if !vneed{ad(12.0,1.0,0.0)} }
     if vneed{{let only=w!=VAL&&s&OUT==0; if only{ad(143.0,16.0+self.odyn.0+self.wdyn.0,self.odyn.1+self.wdyn.1+EQ17)}else{ad(178.0,20.0+2.0*self.odyn.0+self.wdyn.0,2.0*self.odyn.1+self.wdyn.1+EQ17)}}}
     if s&NP!=0{ad(27.0,3.0,EQ8)} if s&R1!=0&&!av(M0)&&!av(M1){ad(11.0,1.0,3.62)} }
   else if s&TI!=0{ad(61.0,7.0,9.9)}
   if s&(if p==0{T0}else{T1})!=0&&st.m!=0{ad(12.0,1.0,0.0)}
  }
  if st.w.0==UNIT||st.w.1==UNIT{ let jw=if st.m==0{1.0}else{0.5}; bits+=if s!=0{21.0}else{10.0}; run+=jw*stp*(if s!=0{2.0}else{1.0}) }
  if st.m==0&&(s&!(SA|SR)!=0||st.w.0!=st.w.1){bits+=19.0;run+=2.0*stp}
  // items on both paths are written once; a piece for one path may be shared with a piece for the other
  let mut both=0.0; let mut one=[0.0f64;2]; let mut fr:[f64;2]=[0.0,0.0]; let ns=nsearch[0]|nsearch[1];
  for p in 0..2{ for x in &items[p]{ run+=0.5*(x.2*stp+x.3); if items[1-p].iter().any(|y|y.0==x.0){ both+=x.1*0.5 } else { one[p]+=x.1 } } }
  for z in 0..2u8{ if ns&(1<<z)!=0{ let mut m=0.0f64; for p in 0..2{for x in &items[p]{ if x.4&(1<<z)!=0{m=m.max(x.1*bit+(if st.m==0{1.0}else{0.5})*x.2*stp)} }} fr[z as usize]=m; } }
  let tot=(bits+both+one[0].max(one[1]))*bit+run-fr[0]-fr[1]; (tot.max(0.0)*1000.0) as i32 }
 fn allowed(&self,m:u8,w:Pr,s:u16)->bool{ if s==0{return true} let q=|x:C|matches!(x,ACC|FALSE|UNIT); if q(w.0)||q(w.1){return true} if w==(ANY,ANY)||w==(ANY,NO)||w==(NO,ANY){return s&!(SA|SR|OUT|K0|T0|F0)==0}
  let el=|c:C|c==NO||c<G||c==M0; if !el(w.0)||!el(w.1){return false}
  if m==0{return s==SA|SR} if s&!(SA|SR)==0{return true} if s&OUT!=0{return s&!(OUT|K0|T0|F0|SA)==0} s.count_ones()==1 }
 fn subsets(&self,s:u16)->Vec<u16>{let mut v=vec![];let mut x=s;loop{v.push(x);if x==0{break}x=(x-1)&s}v}
 // builtin with wanted arguments; k from the stack are its last ones
 fn build(&self,st:&St,op:Op,base:(f64,f64,f64),args:&[Pr],mut pf:u16,fixed:&[Pr],out:&mut Vec<Mv>){ let k=st.st.len(); let n=args.len(); if k>n{return}
  for j in 0..k{ match sat2(args[n-k+j],st.st[k-1-j]){Some(x)=>pf|=x,None=>return} }
  let s=st.s&!pf; let push:Vec<Pr>=fixed.iter().chain(args[..n-k].iter()).cloned().collect(); let c=self.nd(st.m,base.0+4.0*(n-k) as f64,base.1+(n-k) as f64,base.2);
  let mut cur=vec![0u16;push.len()]; self.spread(st,&op,c,&push,0,s,&mut cur,out) }
 fn spread(&self,st:&St,op:&Op,c:i32,push:&[Pr],j:usize,left:u16,cur:&mut Vec<u16>,out:&mut Vec<Mv>){ if j==push.len(){ if left==0{ out.push(Mv{c,op:op.clone(),sub:push.iter().zip(cur.iter()).map(|(w,s)|St{m:st.m,s:*s,w:*w,env:st.env.clone(),st:vec![]}).collect()}) } return }
  let fixedk=0; let _=fixedk; if left==0{cur[j]=0;return self.spread(st,op,c,push,j+1,0,cur,out)}
  for x in self.subsets(left){ if self.allowed(st.m,push[j],x){ cur[j]=x; self.spread(st,op,c,push,j+1,left&!x,cur,out) } } cur[j]=0; }
 fn gen(&self,st:&St,us:&[[u64;11];2],es:&[[u64;11];2])->Vec<Mv>{ let mut o:Vec<Mv>=vec![]; let m=st.m; let w=st.w; let s=st.s; let k=st.st.len(); let act=[m!=2,m!=1];
  let mk=|a:C,b:C|->Pr{(if act[0]{a}else{NO},if act[1]{b}else{NO})}; let same=|c:C|mk(c,c);
  let mut hs=*es; if !self.cfg.again{for x in &st.st{put(&mut hs[0],x.0);put(&mut hs[1],x.1)}} let hs=hs;
  let isv=|x:Pr|->bool{(act[0]&&x.0!=NO&&x.0!=JK&&has(&us[0],x.0)&&!has(&hs[0],x.0))||(act[1]&&x.1!=NO&&x.1!=JK&&has(&us[1],x.1)&&!has(&hs[1],x.1))};
  let isu=|x:Pr|->bool{(act[0]&&x.0!=NO&&x.0!=JK&&has(&us[0],x.0)&&!has(&es[0],x.0))||(act[1]&&x.1!=NO&&x.1!=JK&&has(&us[1],x.1)&&!has(&es[1],x.1))};
  let wboth=|c:C|(!act[0]||w.0==c)&&(!act[1]||w.1==c);
  let sub=|s:u16,w:Pr,stk:Vec<Pr>,env:Vec<Pr>|St{m,s,w,env,st:stk};
  if k==0{
   if s==0&&(wboth(UNIT)||wboth(ANY)){o.push(Mv{c:self.nd(m,10.0,1.0,0.0),op:Op::Leaf("unit"),sub:vec![]});return o}
   if s==0&&m!=0&&(wboth(ACC)||wboth(FALSE)){o.push(Mv{c:self.nd(m,11.0,1.0,0.0),op:Op::Leaf(if wboth(ACC){"true"}else{"false"}),sub:vec![]});}
   let mut hit=false; for x in &st.env{ if let Some(pf)=sat2(w,*x){ if s&!pf==0{o.push(Mv{c:self.nd(m,12.0,1.0,0.0),op:Op::Var(*x),sub:vec![]});hit=true;break} } }
   if hit&&s==0{return o}
   if wboth(NEL){return o}
  }
  if wboth(ANY)&&s==0{ }
  if k>0{ let mut st2=st.st.clone(); let t=st2.pop().unwrap(); let mut e=st.env.clone(); if t!=same(JK){e.push(t);} o.push(Mv{c:self.nd(m,4.0,1.0,0.0),op:Op::Lam,sub:vec![sub(s,w,st2,e)]});
   if self.cfg.open{ if let Some(ps)=self.opened(act,t){ if ps.iter().any(|x|isu(*x)){ let mut st2=st.st.clone(); st2.pop(); st2.push(ps[1]); st2.push(ps[0]); o.push(Mv{c:self.nd(m,16.0,2.0+self.odyn.0,self.odyn.1),op:Op::Open,sub:vec![sub(s,w,st2,st.env.clone())]}); } } }
  }
  let sg=s&(SA|SR); let mut vs:Vec<u16>=vec![0]; if m==0{ if sg!=0{vs.push(sg)} } else { for x in self.subsets(s){ if x!=0&&self.allowed(m,same(D),x){vs.push(x)} } }
  // taking a list or an opened record apart
  let mut cands:Vec<(Pr,Pr,Pr)>=vec![]; let mut lists:Vec<Pr>=vec![]; let mut datas:Vec<Pr>=vec![];
  let ps:&[usize]=if m==0{&[0,1]}else if m==1{&[0]}else{&[1]};
  let okp=|x:Pr|->bool{ps.iter().all(|&p|{let c=if p==0{x.0}else{x.1}; c!=NO})};
  let useful=|x:Pr|->bool{(act[0]&&has(&us[0],x.0))||(act[1]&&has(&us[1],x.1))};
  for d in 0..ND as C{ let good=ps.iter().all(|&p|ex(p,d)&&d!=OUTO); if !good&&d!=OUTO{continue} if d==OUTO&&(m!=1){continue}
    if d!=CTX||true{ let x=same(D+d); if useful(x){datas.push(x)} }
    if ps.iter().all(|&p|openable(p,d)||d==RED){ let x=same(P+d); if useful(x){cands.push((x,same(G+d),same(f(d,0))))} }
    if ps.iter().all(|&p|openable(p,d)){ for i in 0..NF[ps[0]][d as usize]{ let h=child(ps[0],d,i); let nx=if i+1<NF[ps[0]][d as usize]{child(ps[0],d,i+1)}else{JK}; if h==JK&&nx==JK{continue} let x=same(f(d,i)); if useful(x){lists.push(x);cands.push((x,same(h),same(f(d,i+1))))} } }
  }
  if m!=2 { let x=same(f(RED,1)); if useful(x)&&m==1{lists.push(x)} }
  { let x=same(M0); if useful(x){cands.push((x,same(JK),same(M1)));lists.push(x)} let x=same(M1); if useful(x){lists.push(x)} }
  if m==0{ for a in [RED,W,CRED]{for b in [RANGE,LB,BND]{ let x=(D+a,D+b); if has(&us[0],x.0)&&has(&us[1],x.1){datas.push(x); if a!=RED{cands.push(((f(a,0),f(b,0)),(child(0,a,0),child(1,b,0)),(f(a,1),f(b,1))))}} }} }
  if !(wboth(NEL)||wboth(ANY)&&s==0){
  for (v,h,t) in &cands{ let plain=(v.0>=256||v.0==NO)&&(v.1>=256||v.1==NO); let sec={let g=|p:usize,c:C|if c>=256&&(c-256)%17<NF[p][((c-256)/17) as usize]{child(p,(c-256)/17,(c-256)%17)}else if c==NO{NO}else{JK}; (g(0,t.0),g(1,t.1))};
   if !okp(*v)||!(isv(*h)||(plain&&isv(sec))||(!plain&&isv(*t))){continue} for &x in &vs{ if x&!s!=0||!self.allowed(m,*v,x){continue} let mut st2=st.st.clone(); st2.push(*t); st2.push(*h); o.push(Mv{c:self.nd(m,6.0,1.0,0.0),op:Op::CaseL,sub:vec![sub(x,*v,vec![],st.env.clone()),sub(s&!x,w,st2,st.env.clone())]}); } }
  if self.cfg.open{ for v in &datas{ if let Some(ps)=self.opened(act,*v){ if !(isv(ps[0])||isv(ps[1])){continue} for &x in &vs{ let mut st2=st.st.clone(); st2.push(ps[1]); st2.push(ps[0]); o.push(Mv{c:self.nd(m,20.0,3.0+self.odyn.0,self.odyn.1),op:Op::OpenV,sub:vec![sub(s&!x,w,st2,st.env.clone()),sub(x,*v,vec![],st.env.clone())]}); } } } }
  // names for values
  if self.cfg.lets { let mut lv:Vec<Pr>=datas.iter().chain(lists.iter()).cloned().filter(|x|isu(*x)&&*x!=w).collect(); let x=same(G+RED); if isu(x){lv.push(x)}
    for v in &lv{ for &x in &vs{ let mut e=st.env.clone(); e.push(*v); o.push(Mv{c:self.nd(m,8.0,2.0,0.0),op:Op::Let,sub:vec![sub(s&!x,w,st.st.clone(),e),sub(x,*v,vec![],st.env.clone())]}); } }
    for x in self.subsets(s){ if x==0||!self.allowed(m,same(ANY),x)||(m==0&&x!=SA|SR){continue} o.push(Mv{c:self.nd(m,8.0,2.0,0.0),op:Op::LetAny,sub:vec![sub(s&!x,w,st.st.clone(),st.env.clone()),sub(x,same(ANY),vec![],st.env.clone())]}); } }
  // checks that stand alone
  for x in self.subsets(s){ if x==0{continue} if x==s&&k==0&&(wboth(ACC)||wboth(FALSE)){continue}
    if m==0{ let a=x&AM&!(SA|T0); let r=x&RM&!(SR|T1); let t=x&(T0|T1); if (x&SA!=0)!=(x&SR!=0){continue} if t!=0&&t!=s&(T0|T1){continue} if x!=s&&(a==0||r==0){continue} }
    if !(m==0&&x&TI==0) { o.push(Mv{c:self.nd(m,6.0,1.0,0.0),op:Op::AsF,sub:vec![sub(x,same(FALSE),vec![],st.env.clone()),sub(s&!x,w,st.st.clone(),st.env.clone())]}); }
    o.push(Mv{c:self.nd(m,11.0,1.0,0.0),op:Op::AsA,sub:vec![sub(x,same(ACC),vec![],st.env.clone()),sub(s&!x,w,st.st.clone(),st.env.clone())]}); }
  // the two paths part
  if m==0&&(s&!(SA|SR)!=0||w.0!=w.1){ let pj=|a:bool|->(Vec<Pr>,Vec<Pr>){let g=|x:&Pr|if a{(x.0,NO)}else{(NO,x.1)};(st.env.iter().map(g).collect(),st.st.iter().map(g).collect())}; let (ea,sa)=pj(true);let (er,sr)=pj(false);
    let q=St{m:0,s:0,w:(G+RED,G+RED),env:st.env.clone(),st:vec![]};
    o.push(Mv{c:self.nd(0,7.0,1.0,0.0),op:Op::Split,sub:vec![q.clone(),St{m:1,s:s&AM&!T0,w:(w.0,NO),env:ea.clone(),st:sa.clone()},St{m:2,s:s&RM&!T1,w:(NO,w.1),env:er.clone(),st:sr.clone()}]});
    let mut sa2=sa.clone(); sa2.push((f(RED,1),NO)); sa2.push((W,NO)); let q=St{m:0,s:0,w:(f(RED,0),f(RED,0)),env:st.env.clone(),st:vec![]};
    o.push(Mv{c:self.nd(0,7.0,1.0,0.0),op:Op::Split,sub:vec![q,St{m:1,s:s&AM,w:(w.0,NO),env:ea,st:sa2},St{m:2,s:s&RM&!FN,w:(NO,w.1),env:er,st:sr}]}); }
  // a list left waiting under what comes
  if self.cfg.push&&k<5&&s&(F0|R1|FN)!=0{ let mut seen=vec![]; for x in &st.env{ let y=(if act[0]{lk(0,x.0)}else{L::Not},if act[1]{lk(1,x.1)}else{L::Not}); if y.0==L::Not&&y.1==L::Not||seen.contains(&y)||y.0==L::Nil||y.1==L::Nil{continue} seen.push(y); let mut st2=st.st.clone(); st2.push(*x); o.push(Mv{c:self.nd(m,16.0,2.0,0.0),op:Op::Push(*x),sub:vec![sub(s,w,st2,st.env.clone())]}); } }
  }
  // ---- endings: a builtin that takes what waits
  let par=|c:C|->Option<(C,C)>{ if c<32{let p=PAR[c as usize]; if p.0<90{Some(p)}else{None}}else{None}};
  let lst=|g:&dyn Fn(C)->Option<C>|->Option<Pr>{ let a=if act[0]{g(w.0)?}else{NO}; let b=if act[1]{g(w.1)?}else{NO}; Some((a,b))};
  let hl=lst(&|c|par(c).map(|(d,i)|f(d,i)));
  if let Some(l)=hl{ self.build(st,Op::B("headList",1),(15.0,2.0,7.84),&[l],0,&[],&mut o); }
  let anyl=if wboth(ANY){Some(same(NEL))}else{None};
  if let Some(l)=hl.or(anyl){ let sv=st.s&if m==0{SA|SR}else if m==1{SA}else{SR}; if sv!=0&&(m!=0||sv==SA|SR){ self.build(st,Op::Sig(k as u8),(31.0,4.0+self.wdyn.0,self.wdyn.1+EQ8),&[same(D+SIGS),l],sv,&[same(D+CRE)],&mut o); }
    if m==1&&s&OUT!=0{ // the payment: its tag, and what proves the redeemer's tag, the key and the leftovers
      for (ai,a) in [(0u8,0u16),(1,K0),(2,T0)]{ if a&!s!=0{continue} for (di,dt) in [(0u8,0u16),(1,0),(2,T0),(3,K0)]{ for (fi,ft) in [(0u8,0u16),(1,F0)]{ if di==0&&fi!=0{continue}
        let mut pf=OUT|a; let mut fx=vec![same(W),same(VAL)]; let mut b=31.0+8.0+11.0+23.0+23.0; let mut n=4.0+3.0+4.0+4.0; let mut r=self.wdyn.1+EQ55+3.44+14.12;
        if ai==0{b+=18.0;n+=1.0}else{fx.push(same(if ai==1{G+CRED}else{G+RED}))}
        if di==0{ b+=4.0+11.0+83.0; n+=3.0; r+=3.72 } else { if di==1&&fi==0{continue} if ft&!s!=0||(fi==0&&dt&!s!=0){continue} pf|=if fi==1{F0}else{dt}; if ai==1&&di==3&&fi==0||ai==2&&di==2&&fi==0{continue}
          b+=23.0+8.0+11.0; n+=4.0+3.0; r+=7.06+3.44; if di==1{b+=18.0;n+=1.0}else{fx.push(same(if di==2{G+RED}else{G+CRED}))} if fi==0{b+=21.0;n+=1.0}else{fx.push(same(f(RED,1)))} fx.push(same(f(LB,1))); }
        if fi==1&&di==2&&s&T0!=0&&ai!=2{ /* the link proves one of the two only */ }
        self.build(st,Op::Pay(ai,di,fi),(b,n+self.wdyn.0,r),&[same(D+OUTS),l],pf,&fx,&mut o); }}} }
  }
  if m==1&&w.0==OUTO&&has(&es[0],OWN){ self.build(st,Op::Int(0),(127.0,14.0+self.odyn.0+self.wdyn.0,self.odyn.1+self.wdyn.1+EQ17),&[same(INS)],0,&[],&mut o) }
  let tl=lst(&|c|if c==M1{Some(M0)}else if c>=256&&(c-256)%17>0{Some(c-1)}else{None}); if let Some(l)=tl{ self.build(st,Op::B("tailList",1),(15.0,2.0,7.73),&[l],0,&[],&mut o); }
  for n in 2..10u16{ if let Some(l)=lst(&|c|if c>=256&&(c-256)%17>=n{Some(c-n)}else{None}){ self.build(st,Op::Drop(n,1),(37.0,4.0,8.415+0.231+0.141*n as f64),&[l],0,&[],&mut o); } }
  { let g=|p:usize,c:C|->Option<C>{ if c>=256{let d=(c-256)/17; if TAG[p][d as usize]==(c-256)%17&&openable(p,d){return Some(d)}} None}; let a=if act[0]{g(0,w.0)}else{Some(99)}; let b=if act[1]{g(1,w.1)}else{Some(99)};
    if let (Some(a),Some(b))=(a,b){ let q=|x:C,k:C|if x==99{NO}else if k==0{G+x}else{f(x,0)}; self.build(st,Op::B("dropList",2),(15.0,2.0,8.415+0.231),&[(q(a,0),q(b,0)),(q(a,1),q(b,1))],if a==CRED{K0}else{0},&[],&mut o); } }
  let pr=lst(&|c|if c>=256&&(c-256)%17==0{Some(P+(c-256)/17)}else{None}); if let Some(l)=pr{ self.build(st,Op::B("sndPair",1),(19.0,3.0,12.08),&[l],0,&[],&mut o); }
  let pr=lst(&|c|if c>=G&&c<I{Some(P+c-G)}else{None}); if let Some(l)=pr{ self.build(st,Op::B("fstPair",1),(19.0,3.0,12.08),&[l],0,&[],&mut o); }
  let pr=lst(&|c|if c>=P&&c<G{Some(c-P)}else{None}); if let Some(l)=pr{ self.build(st,Op::B("unConstrData",1),(11.0,1.0,UNC),&[l],0,&[],&mut o); }
  let pr=lst(&|c|if c==M0{Some(REDS)}else{None}); if let Some(l)=pr{ self.build(st,Op::B("unMapData",1),(11.0,1.0,3.62),&[l],0,&[],&mut o); }
  let pr=lst(&|c|if c>=I&&c<128{Some(c-I)}else{None}); if let Some(l)=pr{ self.build(st,Op::B("unIData",1),(11.0,1.0,3.34),&[l],0,&[],&mut o); }
  let conv=|p:Pr,pf:u16,o:&mut Vec<Mv>|{ if pf&s!=0{ if let Some(_)=Some(0){ o.push(Mv{c:0,op:Op::Conv,sub:vec![sub(s&!pf,p,st.st.clone(),st.env.clone())]}) } } };
  if m==1&&w.0==FALSE{ if s&NP!=0{ for a in [[same(CRE),same(KEY)],[same(KEY),same(CRE)]]{ self.build(st,Op::B("equalsData",2),(11.0,1.0,EQ8),&a,NP,&[],&mut o) } } conv((G+RED,NO),T0,&mut o); conv((G+CRED,NO),K0,&mut o); }
  if m==2&&w.1==FALSE&&s&TI!=0{ self.build(st,Op::B("lessThanEqualsInteger",2),(11.0,1.0,3.22),&[same(I+START),same(I+DL)],TI,&[],&mut o) }
  if m==2&&w.1==ACC{ if s&TI!=0{ self.build(st,Op::B("lessThanInteger",2),(11.0,1.0,3.32),&[same(I+DL),same(I+START)],TI,&[],&mut o) } conv((NO,f(RED,0)),FN,&mut o); conv((NO,G+RED),T1,&mut o); }
  if m==1&&w.0==ACC{ conv((f(RED,1),NO),F0,&mut o); conv((M1,NO),R1,&mut o); }
  if m==0&&w==(ACC,ACC)&&k>0{ for (a,pa) in [(f(RED,1),F0),(M1,R1)]{for (b,pb) in [(f(RED,0),FN),(G+RED,T1)]{ if pa&s!=0&&pb&s!=0{conv((a,b),pa|pb,&mut o)} }} }
  // chooseList: proves a list empty and goes on with the second, or gives the third
  if s&(F0|R1|FN)!=0&&!wboth(ANY)&&!wboth(UNIT)&&k<=3{ let mut xa:Vec<C>=vec![]; if act[0]{ if s&F0!=0{xa.push(f(RED,1))} if s&R1!=0{xa.push(M1)} xa.push(NEL) } else {xa.push(NO)} let mut xb:Vec<C>=vec![]; if act[1]{ if s&FN!=0{xb.push(f(RED,0))} xb.push(NEL) } else {xb.push(NO)}
   for a in &xa{ for b in &xb{ if (*a==NEL||*a==NO)&&(*b==NEL||*b==NO){continue}
     let y=|p:usize,x:C,w:C|->Option<(C,C)>{ if x==NO{Some((NO,NO))}else if x==NEL{Some((ANY,w))}else{ let _=p; if w==ACC||w<32{Some((w,NEL))}else{None} } };
     if let (Some(p),Some(q))=(y(0,*a,w.0),y(1,*b,w.1)){ let mut pf=0; if *a!=NEL&&*a!=NO{if let L::Fact(z)=lk(0,*a){pf|=z}} if *b!=NEL&&*b!=NO{pf|=FN}
       self.build(st,Op::B("chooseList",3),(19.0,3.0,11.436),&[(*a,*b),(p.0,q.0),(p.1,q.1)],pf,&[],&mut o) } }} }
  o }
 fn opened(&self,act:[bool;2],t:Pr)->Option<[Pr;2]>{ let g=|p:usize,c:C|->Option<(C,C)>{ if !act[p]{return Some((NO,NO))} if c<32&&openable(p,c){Some((child(p,c,0),f(c,1)))}else{None}}; let a=g(0,t.0)?; let b=g(1,t.1)?; Some([(a.0,b.0),(a.1,b.1)]) }
 // the least cost of a state if it's at most `bud`, else None
 fn solve(&mut self,st:&St,bud:i32)->Option<i32>{ let (c,us,es)=self.canon(st); let key=self.key(&c); let e=match self.memo.get(&key){Some(x)=>*x,None=>{let h=self.h(&c); self.memo.insert(key,(h,false)); (h,false)}};
  if e.0>bud{return None} if e.1{return Some(e.0)}
  self.n+=1; if self.n>self.maxn{return None}
  let mvs=self.gen(&c,&us,&es); let mut q:Vec<(i32,Vec<(i32,St)>,i32)>=Vec::with_capacity(mvs.len());
  for mv in mvs{ let mut t=mv.c; let mut v=Vec::with_capacity(mv.sub.len()); for x in mv.sub{ let (c2,_,_)=self.canon(&x); let k2=self.key(&c2); let l=match self.memo.get(&k2){Some(z)=>z.0,None=>{let h=self.h(&c2); self.memo.insert(k2,(h,false)); h}}; t+=l; v.push((l,c2)); if t>bud{break} } if t<=bud{ if self.trace{ let nm=format!("{:?}",mv.op); let short=nm.split('(').next().unwrap().to_string(); let ks=if short=="B"{nm.clone()}else{short}; *self.tally.entry(format!("{} want {:?}",ks,c.w)).or_insert(0)+=1;
     if self.depth<3{ println!("{}{:.1}/{:.1} {:?} c={:.1} -> {}",".  ".repeat(self.depth),t as f64/1000.0,bud as f64/1000.0,mv.op,mv.c as f64/1000.0,v.iter().map(|(l,x)|format!("[{:.1} s{} w{:?} env{} st{:?}]",*l as f64/1000.0,x.s,x.w,x.env.len(),x.st)).collect::<Vec<_>>().join(" ")); } }
   q.push((t,v,mv.c))} }
  q.sort_by_key(|x|x.0); let mut best=i32::MAX; let mut lim=bud;
  for (t,mut v,c0) in q{ if t>lim||best==e.0{break} v.sort_by_key(|x|-x.0); let mut tot=t; let mut ok=true; let _=c0;
    for (l,x) in v.iter(){ self.depth+=1; let rr=self.solve(x,lim-tot+l); self.depth-=1; match rr{Some(r)=>{tot+=r-l; if tot>lim{ok=false;break}},None=>{ok=false;break}} }
    if ok&&tot<best{best=tot;lim=tot-1} }
  if self.n>self.maxn{return None}
  if best<i32::MAX{self.memo.insert(key,(best,true));Some(best)}else{let x=self.memo.get_mut(&key).unwrap(); if x.0<=bud{x.0=bud+1} None} }
 fn txt(&mut self,st:&St,names:&Vec<(String,Pr)>,cnt:&mut u32)->String{ let b=self.solve(st,i32::MAX/2).unwrap(); let (_,us,es)=self.canon(st);
  for mv in self.gen(st,&us,&es){ let mut t=mv.c; let mut ok=true; for x in &mv.sub{ match self.solve(x,b-t){Some(r)=>t+=r,None=>{ok=false;break}} } if ok&&t==b{ return self.emit(st,&mv,names,cnt) } }
  panic!("no move gives {} for {:?}",b,st) }
 fn emit(&mut self,st:&St,mv:&Mv,nm:&Vec<(String,Pr)>,cnt:&mut u32)->String{ let look=|p:Pr|nm.iter().rev().find(|x|x.1==p).map(|x|x.0.clone()).unwrap_or("?".into());
  let new=|p:Pr,cnt:&mut u32|{*cnt+=1; let q=|c:C|if c<32{NAMES[c as usize].to_string()}else if c>=256{format!("{}~{}",NAMES[((c-256)/17) as usize],(c-256)%17)}else if c>=G&&c<I{format!("{}.t",NAMES[(c-G) as usize])}else if c==M1{"mapt".into()}else{"_".into()}; let a=q(p.0);let b=q(p.1); format!("{}'{}",if p.0==NO||a=="_"{b}else if p.1==NO||a==b||b=="_"{a}else{format!("{}/{}",a,b)},cnt)};
  match &mv.op{ Op::Leaf(x)=>x.to_string(), Op::Var(p)=>look(*p), Op::Conv=>self.txt(&mv.sub[0],nm,cnt),
   Op::Lam=>{ let t=*st.st.last().unwrap(); let n=new(t,cnt); let mut v=nm.clone(); v.push((n.clone(),t)); let b=self.txt(&mv.sub[0],&v,cnt); format!("(\\ {} {})",n,b)}
   Op::Open=>format!("[O {}]",self.txt(&mv.sub[0],nm,cnt)),
   Op::CaseL=>{let a=self.txt(&mv.sub[0],nm,cnt);format!("(case {} {})",a,self.txt(&mv.sub[1],nm,cnt))}
   Op::OpenV=>{let a=self.txt(&mv.sub[0],nm,cnt);format!("[O {} {}]",a,self.txt(&mv.sub[1],nm,cnt))}
   Op::AsF=>{let a=self.txt(&mv.sub[0],nm,cnt);format!("(case {} {})",a,self.txt(&mv.sub[1],nm,cnt))}
   Op::AsA=>{let a=self.txt(&mv.sub[0],nm,cnt);format!("(case {} error {})",a,self.txt(&mv.sub[1],nm,cnt))}
   Op::Split=>{let a=self.txt(&mv.sub[0],nm,cnt);let b=self.txt(&mv.sub[1],nm,cnt);format!("(case {} {} {})",a,b,self.txt(&mv.sub[2],nm,cnt))}
   Op::Let=>{let t=*mv.sub[0].env.last().unwrap(); let n=new(t,cnt); let mut v=nm.clone(); v.push((n.clone(),t)); let b=self.txt(&mv.sub[0],&v,cnt); format!("[(\\ {} {}) {}]",n,b,self.txt(&mv.sub[1],nm,cnt))}
   Op::LetAny=>{let b=self.txt(&mv.sub[0],nm,cnt);format!("[(\\ _ {}) {}]",b,self.txt(&mv.sub[1],nm,cnt))}
   Op::Push(p)=>{let b=self.txt(&mv.sub[0],nm,cnt);format!("[{} {}]",b,look(*p))}
   Op::B(n,_)=>{ if mv.sub.is_empty(){return format!("#{}",n)} let a:Vec<String>=mv.sub.iter().map(|x|self.txt(x,nm,cnt)).collect(); format!("[#{} {}]",n,a.join(" "))}
   Op::Drop(k,_)=>{ let a:Vec<String>=mv.sub.iter().map(|x|self.txt(x,nm,cnt)).collect(); format!("[#dropList {} {}]",k,a.join(" "))}
   Op::Sig(_)=>{let a:Vec<String>=mv.sub.iter().map(|x|self.txt(x,nm,cnt)).collect(); format!("[W [#equalsData {}] {}]",a[0],a[1..].join(" "))}
   Op::Int(_)=>{let a:Vec<String>=mv.sub.iter().map(|x|self.txt(x,nm,cnt)).collect(); format!("[W [O (\\ r res (case [#equalsData r {}] false (constr 1 res)))] {}]",look((OWN,NO)).replace("?",&nm.iter().rev().find(|x|x.1.0==OWN).map(|x|x.0.clone()).unwrap_or("?".into())),a.join(" "))}
   Op::Pay(ai,di,fi)=>{let a:Vec<String>=mv.sub.iter().map(|x|self.txt(x,nm,cnt)).collect(); let mut i=2; let mut nx=||{i+=1;a[i-1].clone()}; let at=if *ai==0{"0".to_string()}else{nx()};
     let l3=if *di==0{"[#unListData (data 82d87980d87a80)]".to_string()}else{ let t=if *di==1{"0".to_string()}else{nx()}; let fl=if *fi==0{"nil".to_string()}else{nx()}; format!("[#mkCons [#constrData {} {}] {}]",t,fl,nx())}; let rest:Vec<String>=a[i..].to_vec();
     format!("[W [#equalsData [#constrData {} [#mkCons {} [#mkCons {} {}]]]] {}]",at,a[0],a[1],l3,rest.join(" "))}
  } }
}
fn topo(p:usize)->Vec<(C,Vec<C>)>{ // children first
 let mut out:Vec<(C,Vec<C>)>=vec![]; let mut done=vec![false;NC];
 fn go(p:usize,c:C,out:&mut Vec<(C,Vec<C>)>,done:&mut Vec<bool>){ if done[c as usize]{return} done[c as usize]=true; let mut ch=vec![];
  if c<32{ if openable(p,c)||c==RED||c==BND&&p==1{ch.push(P+c)} if c==REDS{ch.push(M0)} if c==INS||c==OWN{if p==0{ch.push(OUTO)}} if c==DL||c==START{ch.push(I+c)} if openable(p,c){ch.push(f(c,1));ch.push(child(p,c,0))} }
  else if c<64{ch.push(G+c-32);ch.push(f(c-32,0))} else if c==M0{ch.push(M1)} else if c>=256{let d=(c-256)/17;let i=(c-256)%17; if i<NF[p][d as usize]{ch.push(child(p,d,i));ch.push(f(d,i+1))}}
  for x in &ch{if *x!=JK{go(p,*x,out,done)}} out.push((c,ch)); }
 go(p,CTX,&mut out,&mut done); go(p,OUTO,&mut out,&mut done); if p==0{ // outo is found again under ins and own; order is kept by done[]
 } out }
fn main(){ std::thread::Builder::new().stack_size(4<<30).spawn(run).unwrap().join().unwrap() }
fn run(){ let a:Vec<String>=std::env::args().collect(); let num=|n:&str,d:f64|a.iter().position(|x|x==n).map(|i|a[i+1].parse().unwrap()).unwrap_or(d);
 let step=5.77+1.1536; let mut m=M{cfg:Cfg{lets:a.contains(&"--lets".to_string()),push:!a.contains(&"--no-push".to_string()),again:a.contains(&"--again".to_string()),open:!a.contains(&"--no-open".to_string()),step,bit:5.5},memo:HashMap::default(),topo:[topo(0),topo(1)],n:0,odyn:(10.0,UNC),wdyn:(19.0,3.72),maxn:num("--max",1e9) as u64,trace:a.contains(&"--trace".to_string()),depth:0,tally:HashMap::new()};
 let all=SA|SR|T0|F0|R1|K0|NP|OUT|T1|FN|TI; let root=St{m:0,s:all,w:(UNIT,UNIT),env:vec![],st:vec![(CTX,CTX)]};
 let root=if a.contains(&"-A".to_string()){St{m:1,s:AM,w:(UNIT,NO),env:vec![],st:vec![(CTX,NO)]}}else if a.contains(&"-R".to_string()){St{m:2,s:RM,w:(NO,UNIT),env:vec![],st:vec![(NO,CTX)]}}else{root};
 let mut root=root;
 // --state MODE WANT ENV STACK: names by comma, a/b for a pair, x~i for the fields from i on, x.t for a tag; the stack's top comes first
 if let Some(i)=a.iter().position(|x|x=="--state"){ let one=|z:&str|->C{ let id=|n:&str|NAMES.iter().position(|y|*y==n).unwrap_or_else(||panic!("no value {}",n)) as C; match z{"-"=>NO,"_"=>JK,"map"=>M0,"mapt"=>M1,"ACC"=>ACC,"FALSE"=>FALSE,"UNIT"=>UNIT,"ANY"=>ANY,_=>if let Some((n,k))=z.split_once('~'){f(id(n),k.parse().unwrap())}else if let Some(n)=z.strip_suffix(".t"){G+id(n)}else{id(z)}} };
  let md:u8=match a[i+1].as_str(){"J"=>0,"A"=>1,_=>2}; let pr=|z:&str|->Pr{ let (x,y)=z.split_once('/').unwrap_or((z,z)); (if md==2{NO}else{one(x)},if md==1{NO}else{one(y)}) }; let ls=|z:&str|->Vec<Pr>{z.split(',').filter(|x|!x.is_empty()).map(|x|pr(x)).collect()};
  let mut stk=ls(&a[i+4]); stk.reverse(); root=St{m:md,s:if md==0{AM|RM}else if md==1{AM}else{RM},w:pr(&a[i+2]),env:ls(&a[i+3]),st:stk}; }
 let only=num("--facts",0.0) as u16; if only!=0{root.s&=only}
 let (c,_,_)=m.canon(&root); println!("bound at the root {:.1}",m.h(&c) as f64/1000.0);
 let from=num("--from",0.0); let to=num("--to",9000.0); let by=num("--by",50.0); let mut b=if from>0.0{from}else{m.h(&c) as f64/1000.0}; let t0=std::time::Instant::now();
 while b<=to{ let r=m.solve(&root,(b*1000.0) as i32); println!("budget {:.1}: {:?}  states {} memo {}  {:.1}s",b,r.map(|x|x as f64/1000.0),m.n,m.memo.len(),t0.elapsed().as_secs_f64());
  if m.trace{ let mut v:Vec<_>=m.tally.iter().collect(); v.sort_by_key(|x|-(*x.1 as i64)); for (k,n) in v.iter().take(25){println!("{:>8} {}",n,k)} }
  if r.is_some(){ let nm:Vec<(String,Pr)>=root.env.iter().map(|x|(format!("e{}_{}",x.0,x.1),*x)).collect(); let t=m.txt(&root,&nm,&mut 0); println!("{}",t); break } if m.n>m.maxn{break} b+=by } }
