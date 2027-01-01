// planner for the award's branch: cheapest terms for a goal, given names in scope and values waiting on the stack.
use std::collections::HashMap; use std::rc::Rc;
type V=u8;
// values
const NAMES:[&str;38]=["w","ex","fs","tx","ins","own","cre","dl","nil","closed","bnd","g","tag","at","wf","cr","st","stk","e1","kt","kf","key","e2","refs","tu","outs","tv","i","it","if","r","res","out","e3","ot","of","sa","t"];
const W_:V=0;const EX:V=1;const FS:V=2;const TX:V=3;const INS:V=4;const OWN:V=5;const NIL:V=8;const CLOSED:V=9;const TAG:V=12;const AT:V=13;const WF:V=14;const C:V=15;const ST:V=16;const STK:V=17;const E1:V=18;const KT:V=19;const KF:V=20;const KEY:V=21;const E2:V=22;const REFS:V=23;const TU:V=24;const OUTS:V=25;const TVV:V=26;const I:V=27;const IT:V=28;const IF:V=29;const R:V=30;const RES:V=31;const OUT:V=32;const E3:V=33;const OT:V=34;const OF:V=35;const SA:V=36;const T:V=37;
const VAL:V=38;const T2:V=39;const EXP:V=40;const ND:V=41;const L0:V=42;const L1:V=43;const L2:V=44;
fn nm(v:V)->&'static str{ if v==JUNK{return "_";} if (v as usize)<38{NAMES[v as usize]}else{["val","t2","exp","nd","l0","l1","l2"][v as usize-38]} }
const LISTS:[(V,V,V);15]=[(FS,W_,EX),(WF,C,ST),(ST,STK,E1),(KF,KEY,E2),(TX,REFS,TU),(TU,OUTS,TVV),(IF,R,RES),(RES,OUT,E3),(OF,SA,T),(T,VAL,T2),(L0,W_,L1),(L1,VAL,L2),(L2,ND,CLOSED),(200,200,200),(201,201,201)];
const RECS:[(V,V,V);4]=[(W_,AT,WF),(C,KT,KF),(I,IT,IF),(OUT,OT,OF)];
const PAY:u8=1;const KEYP:u8=2;const EXP_:u8=4;
#[derive(Clone,PartialEq,Eq,Hash,Debug)]
enum G{Val(V),Eqk,Scr(Option<V>),Any}
#[derive(Clone,PartialEq,Eq,Hash,Debug)]
struct S{g:G,pi:u8,e:u64,s:Vec<V>,pre:bool}
const INF:i32=100000;
struct Rule{c:i32,subs:Vec<S>,left:u8,t:String} // left: proofs still to hand out to subs; t: template with @0 @1..
struct P{named_h:bool,am:HashMap<(S,i32),Rc<Vec<(i32,Rc<str>)>>>,memo:HashMap<S,(i32,bool)>,named_n:bool,named_f:bool,named_s:bool,nhit:bool,n:u64}
fn b(v:V)->u64{1u64<<v}
fn head(l:V)->Option<(V,V)>{LISTS.iter().find(|x|x.0==l).map(|x|(x.1,x.2))}
fn rec(r:V)->Option<(V,V)>{RECS.iter().find(|x|x.0==r).map(|x|(x.1,x.2))}
fn first(r:V)->Option<(V,V)>{rec(r).and_then(|x|head(x.1))}
fn val(v:V,e:u64,pre:bool)->S{S{g:G::Val(v),pi:0,e,s:vec![],pre}}
fn lbpi(pi:u8)->i32{ if pi&PAY!=0{31+16+15+16+16+57+16+16+15+32}else{(if pi&KEYP!=0{18}else{0})+(if pi&EXP_!=0{16}else{0})} }
fn vlb(v:V,e:u64,pre:bool)->i32{ if e&b(v)!=0{return 16;} let a=e&anc(v);
  match v{ VAL|T|OF|OUT|RES|IF|R|I=>{ if a!=0{32}else if pre{INF}else{ 147 } }
   KT|C|KF|KEY|WF=>if a&!(b(FS)|b(W_))!=0{ if v==KT&&a&b(C)!=0||v==KEY&&a&b(KF)!=0||v==C&&a&b(WF)!=0{32}else{32} }else{ match v{KT=>70,KEY=>48,C=>32,KF=>70,_=>50} },
   OUTS=>if a&b(TU)!=0{32}else{33}, ND=>31+16, L2=>19+16+(if e&b(ND)!=0{16}else{47}), L1=>19+vlb(VAL,e,pre)+vlb(L2,e,pre).min(16.max(if e&b(L2)!=0{16}else{INF})), L0=>19+16+(if e&b(L1)!=0{16}else{vlb(L1,e,pre)}), EXP=>31+vlb(L0,e,pre), _=>30 } }
fn slb(v:V)->i32{ let _=v; 15 }
fn lb(s:&S)->i32{
  let mut e=s.e; for &v in &s.s{ if v<60{e|=b(v);} }
  let pops=if s.s.is_empty(){0}else{4};
  let paylb=if s.pi&PAY!=0{ vlb(EXP,e,false)+31+if s.s.contains(&OUTS){0}else if e&b(OUTS)!=0{16}else{35} }else{0};
  match &s.g{
   G::Val(v)=>{ let own=if s.s.is_empty(){vlb(*v,s.e,s.pre)}else{ let q=anc(*v); if s.s.iter().any(|&x|x<60&&q&b(x)!=0){15}else{4*s.s.len() as i32+vlb(*v,s.e,s.pre)} };
      own.max(if paylb>0{paylb+if s.s.is_empty(){16}else{0}}else{0}) }
   G::Eqk=>{ let own=15+if s.s.is_empty(){vlb(KEY,s.e,s.pre)}else if s.s.iter().any(|&x|x<60&&anc(KEY)&b(x)!=0){0}else{vlb(KEY,s.e,s.pre)+4}; own.max(if paylb>0{15+paylb}else{0}) }
   G::Any=>paylb.max(14),
   G::Scr(l)=>{ let mut c=pops-1+15+16+15+if e&b(R)!=0{16}else{32}; if let Some(99)=l{c+=14+(if paylb>0{paylb}else{14});}else if let Some(l)=l{ c+=11; c+=16.max(0).max(if paylb>0{paylb+16}else{0}); }else{ c+=(if paylb>0{paylb}else{15}); } c } } }
fn lbold(s:&S)->i32{
  let base=match &s.g{
    G::Val(v)=>if s.e&b(*v)!=0 && s.s.is_empty(){16}else if s.s.is_empty(){ match *v{EXP=>200,L0=>150,L1=>115,L2=>75,ND=>47,VAL=>if s.e&(b(T)|b(OUT)|b(RES)|b(OF)|b(I))!=0{35}else{100},OUT if s.e&b(RES)==0=>if s.e&b(I)!=0{35}else{90},_=>30}}else{16},
    G::Eqk=>15, G::Scr(_)=>if s.s.is_empty(){-1+15+16+16+15+14}else{60}, G::Any=>14};
  // values known only through our own input inside a payment proof aren't counted
  if s.pi&PAY!=0{ let p=lbpi(s.pi); p.max(base) } else {base+lbpi(s.pi)*0}
}
fn anc(v:V)->u64{ let mut m=b(v); loop{ let mut n=m; for &(l,h,t) in &LISTS{ if l<L0&&(m&b(h)!=0||m&b(t)!=0){n|=b(l);} } for &(r,tg,f) in &RECS{ if m&b(tg)!=0||m&b(f)!=0{n|=b(r);} } if n==m{return m;} m=n; } }
fn rel0(g:&G,pi:u8)->u64{
  let ow=anc(VAL); let nd=anc(KT)|b(ND)|b(L2); let ex=ow|nd|b(W_)|b(L1);
  let mut m=match g{ G::Val(v)=>match *v{EXP|L0=>ex,L1=>ow|nd,L2|ND=>nd,x=>anc(x)}, G::Eqk=>anc(KEY), G::Any=>0, G::Scr(l)=>anc(R)|l.filter(|&l|l<60).map(|l|anc(l)).unwrap_or(0) };
  if pi&PAY!=0{m|=ex|anc(OUTS);} if pi&KEYP!=0{m|=anc(KT);} m }
const BASE:u64=0b1111111111100;
fn canon(mut s:S)->S{ let r=rel0(&s.g,s.pi)|BASE|(if s.pi&EXP_!=0{b(EX)}else{0}); s.e&=r; for v in s.s.iter_mut(){ if *v!=OUTS && r&!BASE&b(*v)==0{*v=JUNK;} } if s.s.iter().all(|&v|v==JUNK)&&false{} s }
const JUNK:V=60;
impl P{
 fn rules(&self,x:&S)->Vec<Rule>{
  let mut o:Vec<Rule>=vec![]; let e=x.e; let rl=rel0(&x.g,x.pi); let us=|v:V|rl&b(v)!=0; let pre=x.pre; let pi=x.pi;
  let sub=|g:&G,e:u64,s:Vec<V>|S{g:g.clone(),pi:0,e,s,pre};
  let has=|v:V|e&b(v)!=0;
  // pop
  if let Some(&v)=x.s.first(){ o.push(Rule{c:4,subs:vec![sub(&x.g,e|b(v),x.s[1..].to_vec())],left:pi,t:format!("(\\ {} @0)",nm(v))}); }
  if x.s.len()<3{
   for &(l,h,t) in &LISTS{ if l<200 && l!=FS && l<EXP { // open a list
     if (us(h)||us(t)) && (l==WF||l==KF||l==IF||l==OF||l==TX||l==TU||l==RES||l==T||l==ST) && !Self::dup(x,h,t,rl) {
       if l>=IF && !has(I)&&!has(RES)&&!has(OUT)&&!has(IF)&&!has(OF)&&!has(T) {continue;}
       let mut s=vec![h,t]; s.extend(&x.s); o.push(Rule{c:2,subs:vec![val(l,e,pre),sub(&x.g,e,s)],left:pi,t:"(case @0 @1)".into()}); } } }
   for &(r,tg,f) in &RECS{ if (r==I||r==OUT)&&!has(I)&&!has(RES)&&!has(OUT)&&!(r==OUT&&!pre){continue;}
     if (us(tg)||us(f))&&!Self::dup(x,tg,f,rl){ let mut s=vec![tg,f]; s.extend(&x.s); o.push(Rule{c:17,subs:vec![val(r,e,pre),sub(&x.g,e,s)],left:pi,t:"(case [#unConstrData @0] @1)".into()}); }
     let (h,t)=head(f).unwrap(); if (us(h)||us(t))&&!Self::dup(x,h,t,rl){ let mut s=vec![h,t]; s.extend(&x.s); o.push(Rule{c:16,subs:vec![val(r,e,pre),sub(&x.g,e,s)],left:pi,t:"[O @1 @0]".into()}); } }
   for v in [C,OUT,T,VAL,ND,OUTS,WF,KEY,KF,OF,KT,TU,L2]{ if has(v)||!us(v){continue;} o.push(Rule{c:4,subs:vec![val(v,e,pre),sub(&x.g,e|b(v),x.s.clone())],left:pi,t:format!("[(\\ {} @1) @0]",nm(v))}); }
  }
  if let Some(&v)=x.s.first(){ if let Some((h,t))=first(v){ let mut s=vec![h,t]; s.extend(&x.s[1..]); o.push(Rule{c:16,subs:vec![sub(&x.g,e,s)],left:pi,t:"[O @0]".into()}); } }
  if pi&KEYP!=0 && has(KT){ o.push(Rule{c:18,subs:vec![sub(&x.g,e,x.s.clone())],left:pi&!KEYP,t:"(case kt @0)".into()}); }
  if pi&EXP_!=0 && has(EX){ o.push(Rule{c:23,subs:vec![sub(&x.g,e,x.s.clone())],left:pi&!EXP_,t:"(case ex error @0)".into()}); }
  // the searches as functions that take the head of a list; k = how many come off the stack before
  let nh=self.nhit;
  // hit = (\ _ #headList): shape k = what is handed over: 0 nothing (stack [J,L]), 1 J (stack [L]), 2 J and L
  let nq=|o:&mut Vec<Rule>,l:Option<V>,k:usize,s0:bool|{ if pre{return;}
     let anyf=S{g:G::Any,pi:0,e,s:vec![],pre:false};
     if pi&PAY!=0{ let mut subs=vec![val(EXP,e,pre)]; let mut t=String::from("[W [#equalsData @0]"); if !s0{t+=" @1";subs.push(val(OUTS,e,pre));}
        if k>0{t+=&format!(" @{}",subs.len());subs.push(anyf.clone());} if k>1{t+=&format!(" @{}",subs.len());subs.push(val(l.unwrap(),e,pre));} t+="]"; o.push(Rule{c:31,subs,left:pi&!PAY,t}); }
     if s0{return;}
     { let mut subs=vec![S{g:G::Scr(None),pi:0,e,s:vec![I],pre:true}]; let mut t=String::from("[W @0 ins"); if k>0{t+=&format!(" @{}",subs.len());subs.push(anyf.clone());} if k>1{t+=&format!(" @{}",subs.len());subs.push(val(l.unwrap(),e,pre));} t+="]"; o.push(Rule{c:32,subs,left:pi,t}); }
     if k>0{ let mut subs=vec![S{g:G::Scr(Some(if k==2{l.unwrap()}else{99})),pi:0,e,s:vec![I],pre:true}]; let mut t=String::from("[W @0 ins]"); o.push(Rule{c:32,subs:subs.clone(),left:pi,t:t.clone()});
        if k==2{ subs[0].g=G::Scr(Some(99)); t=String::from("[W @0 ins @1]"); subs.push(val(l.unwrap(),e,pre)); o.push(Rule{c:32,subs,left:pi,t}); } } };
  let out_search=|o:&mut Vec<Rule>,arg:Option<S>,s0:bool|{ if pi&PAY==0||pre||(nh&&arg.is_some()){return;}
     let mut subs=vec![val(EXP,e,pre)]; let mut c=31; let mut t=String::from("[W [#equalsData @0]");
     if !s0{subs.push(val(OUTS,e,pre)); t+=" @1";}
     if let Some(a)=arg{ t+=&format!(" @{}",subs.len()); subs.push(a);} t+="]"; c+=0;
     o.push(Rule{c,subs,left:pi&!PAY,t}); };
  let in_search=|o:&mut Vec<Rule>,l:Option<V>,arg:Option<S>|{ if pre||nh{return;}
     let mut subs=vec![S{g:G::Scr(l),pi:0,e,s:vec![I],pre:true}]; let mut t=String::from("[W @0 ins"); if let Some(a)=arg{subs.push(a);t+=" @1";} t+="]";
     o.push(Rule{c:32,subs,left:pi,t}); };
  match &x.g{
   G::Any=>{ if x.s.is_empty(){ if self.nhit{} out_search(&mut o,None,false); if pi==0{o.push(Rule{c:14,subs:vec![],left:0,t:"unit".into()});} } }
   G::Eqk=>{ if x.s.is_empty(){ o.push(Rule{c:15,subs:vec![val(KEY,e,pre)],left:pi,t:"[#equalsData @0]".into()}); }
             if x.s==[KEY]&&pi==0{ o.push(Rule{c:15,subs:vec![],left:0,t:"#equalsData".into()}); } }
   G::Scr(l)=>{ if x.s.is_empty()&&pre{
      let r=val(R,e,true);
      match l{ Some(99)=>o.push(Rule{c:-1+15+16+15+14,subs:vec![r,S{g:G::Any,pi:0,e,s:vec![],pre:false}],left:pi|128,t:"(case [#equalsData @0 own] false (constr 1 @1))".into()}),
       Some(l) if nh=>o.push(Rule{c:-1+15+16+15+11,subs:vec![r,S{g:G::Any,pi:0,e,s:vec![],pre:false},S{g:G::Val(*l),pi:0,e,s:vec![],pre:false}],left:pi|128,t:"(case [#equalsData @0 own] false (constr 1 @1 @2))".into()}),
       Some(l)=>o.push(Rule{c:-1+15+16+15+14,subs:vec![r,S{g:G::Val(*l),pi:0,e,s:vec![],pre:false}],left:pi,t:"(case [#equalsData @0 own] false (constr 1 @1))".into()}),
       None=>{ if pi==0{o.push(Rule{c:-1+15+16+15+15,subs:vec![r],left:0,t:"(case [#equalsData @0 own] false true)".into()});}
        else{ o.push(Rule{c:-1+15+16+15+19,subs:vec![r.clone(),S{g:G::Any,pi:0,e,s:vec![],pre:false}],left:pi|128,t:"(case [#equalsData @0 own] false [(\\ _ true) @1])".into()});
              if self.nhit{o.push(Rule{c:-1+15+16+15+14,subs:vec![r,S{g:G::Any,pi:0,e,s:vec![],pre:false}],left:pi|128,t:"(case [#equalsData @0 own] false (constr 1 @1))".into()});} } } } } }
   G::Val(v)=>{ let v=*v;
     if x.s.is_empty(){
       if has(v)&&pi==0{ o.push(Rule{c:16,subs:vec![],left:0,t:nm(v).into()}); }
       let z=|o:&mut Vec<Rule>,f:V|{ for tg in [KT,TAG]{ if tg!=KT&&!has(tg){continue;} let l=if tg==KT{pi&!KEYP}else{pi};
            if f==ND{ for em in [EX,NIL]{ if has(em){ let l=if em==EX{l&!EXP_}else{l}; o.push(Rule{c:31,subs:vec![val(tg,e,pre)],left:l,t:format!("[#constrData @0 {}]",nm(em))}); } } }
            else{ o.push(Rule{c:15,subs:vec![val(tg,e,pre),val(L0,e,pre)],left:l,t:"[#constrData @0 @1]".into()}); } } };
       if v==EXP{z(&mut o,EXP);} if v==ND{z(&mut o,ND);}
       if v==L0||v==L1||v==L2{ let (h,t)=head(v).unwrap(); o.push(Rule{c:19,subs:vec![val(h,e,pre),val(t,e,pre)],left:pi,t:"[#mkCons @0 @1]".into()}); }
       for &(r,tg,f) in &RECS{ if tg==v{o.push(Rule{c:38,subs:vec![val(r,e,pre)],left:pi,t:"[#fstPair [#unConstrData @0]]".into()});} if f==v{o.push(Rule{c:38,subs:vec![val(r,e,pre)],left:pi,t:"[#sndPair [#unConstrData @0]]".into()});} }
       for &(l,h,t) in &LISTS{ if l>=L0{continue;}
         if h==v{ o.push(Rule{c:if self.named_h{16}else{19},subs:vec![val(l,e,pre)],left:pi,t:"[#headList @0]".into()});
                  if nh{nq(&mut o,Some(l),2,false);} out_search(&mut o,Some(val(l,e,pre)),false);
                  if !pre{ if l>=IF && !self.nhit{in_search(&mut o,Some(l),None);} in_search(&mut o,None,Some(val(l,e,pre))); } }
         if t==v{ o.push(Rule{c:19,subs:vec![val(l,e,pre)],left:pi,t:"[#tailList @0]".into()}); } }
     }
     if x.s.len()==1{ if let Some((h,t))=head(x.s[0]){ if h==v{ if pi==0{o.push(Rule{c:if self.named_h{16}else{19},subs:vec![],left:0,t:"#headList".into()});} if nh{nq(&mut o,None,1,false);}else{out_search(&mut o,None,false); in_search(&mut o,None,None);} }
        if t==v&&pi==0{ o.push(Rule{c:19,subs:vec![],left:0,t:"#tailList".into()}); } } }
     if nh&&x.s.len()==2{ if let Some((h,_))=head(x.s[1]){ if h==v{ nq(&mut o,None,0,false);} } if x.s[0]==OUTS{ if let Some((h,_))=head(x.s[1]){ if h==v{ nq(&mut o,None,1,true);} } } }
     if nh&&x.s.len()==3&&x.s[0]==OUTS{ if let Some((h,_))=head(x.s[2]){ if h==v{ nq(&mut o,None,0,true);} } }
     if x.s.len()==2{ if x.s[0]==OUTS{ if let Some((h,_))=head(x.s[1]){ if h==v&&!nh{ out_search(&mut o,None,true);} } }
        if self.named_n&&pi==0{ if let Some((h,_))=head(x.s[1]){ if h==v{o.push(Rule{c:16,subs:vec![],left:0,t:"N".into()});} } } }
     for &(r,_,f) in &RECS{ let (h,t)=head(f).unwrap();
       if self.named_f&&h==v{ if x.s==[r]&&pi==0{o.push(Rule{c:16,subs:vec![],left:0,t:"F".into()});} if x.s.is_empty(){o.push(Rule{c:16,subs:vec![val(r,e,pre)],left:pi,t:"[F @0]".into()});} }
       if self.named_s{ if let Some((h2,_))=head(t){ if h2==v{ if x.s==[r]&&pi==0{o.push(Rule{c:16,subs:vec![],left:0,t:"S".into()});} if x.s.is_empty(){o.push(Rule{c:16,subs:vec![val(r,e,pre)],left:pi,t:"[S @0]".into()});} } } } }
   } }
  o }
 // every way of handing the proofs in `left` to the subs. pre subs can't take the payment.
 fn dup(x:&S,h:V,t:V,rl:u64)->bool{ let mut e=x.e; for &v in &x.s{if v<60{e|=b(v);}} [h,t].iter().all(|&v|rl&b(v)==0||e&b(v)!=0) }
 fn deals(&self,r:&Rule)->Vec<Vec<S>>{ let force=r.left&128!=0; let left=r.left&127; let n=r.subs.len(); if left==0{return vec![r.subs.iter().cloned().map(canon).collect()];} if n==0{return vec![];}
  let mut out=vec![];
  for k in 0..n{ if force&&k==0{continue;} let g=&r.subs[k].g; if r.subs[k].pre&&!matches!(g,G::Scr(_)){continue;}
    if left&PAY==0&&!matches!(g,G::Val(EXP|L0|L1|L2|ND)){continue;}
    let mut q=r.subs.clone(); q[k].pi|=left; out.push(q); }
  out.into_iter().map(|d|d.into_iter().map(canon).collect()).collect() }
 fn solve(&mut self,x:&S,ub:i32)->i32{
  if lb(x)>ub{return INF;}
  if let Some(&(c,ex))=self.memo.get(x){ if ex{return if c<=ub{c}else{INF};} if c>ub{return INF;} }
  self.n+=1; if self.n%1000000==0{eprintln!("{} memo {} ub {} {:?}",self.n,self.memo.len(),ub,x);}
  let mut best=INF; let mut lim=ub;
  let mut rs=self.rules(x); rs.sort_by_key(|r|r.c+r.subs.iter().map(|s|lb(s)).sum::<i32>());
  for r in &rs{ for d in self.deals(r){
    let lbs:Vec<i32>=d.iter().map(|s|lb(s)).collect(); let mut rest:i32=lbs.iter().sum(); let mut c=r.c; if c+rest>lim{continue;}
    let mut ord:Vec<usize>=(0..d.len()).collect(); ord.sort_by_key(|&k|(d[k].pi&PAY!=0||matches!(d[k].g,G::Scr(_)),k));
    let mut ok=true; for k in ord{ rest-=lbs[k]; let v=self.solve(&d[k],lim-c-rest); if v>=INF{ok=false;break;} c+=v; }
    if ok&&c<best{best=c;lim=c-1;} } }
  if best<lb(x){eprintln!("BAD lb {} best {} {:?}",lb(x),best,x);}
  if best<INF{self.memo.insert(x.clone(),(best,true));}else{self.memo.insert(x.clone(),(ub+1,false));}
  best }
 fn all(&mut self,x:&S,ub:i32,depth:usize)->Rc<Vec<(i32,Rc<str>)>>{
  let mut out:HashMap<Rc<str>,i32>=HashMap::new(); let mm=self.solve(x,ub); if mm>=INF{return Rc::new(vec![]);} let key=(x.clone(),ub); if let Some(r)=self.am.get(&key){return r.clone();}
  for r in self.rules(x){ for d in self.deals(&r){
    let lbs:Vec<i32>=d.iter().map(|s|lb(s)).collect(); let mut rest:i32=lbs.iter().sum(); let mut tot=r.c; if tot+rest>ub{continue;}
    let mut m=vec![0;d.len()]; let mut ord:Vec<usize>=(0..d.len()).collect(); ord.sort_by_key(|&k|(d[k].pi&PAY!=0||matches!(d[k].g,G::Scr(_)),k));
    let mut ok=true; for k in ord{ rest-=lbs[k]; let v=self.solve(&d[k],ub-tot-rest); if v>=INF{ok=false;break;} m[k]=v; tot+=v; } if !ok||tot>ub{continue;}
    let mut acc:Vec<(i32,String)>=vec![(r.c,r.t.clone())];
    for (k,s) in d.iter().enumerate(){ let l=self.all(s,ub-tot+m[k],depth+1); let restmin:i32=m[k+1..].iter().sum(); let mut nx=vec![]; for (c,t) in &acc{ for (c2,t2) in l.iter(){ if c+c2+restmin<=ub{ nx.push((c+c2,t.replace(&format!("@{}",k),t2))); } } } acc=nx; }
    for (c,t) in acc{ let k:Rc<str>=t.into(); let q=out.entry(k).or_insert(c); if c<*q{*q=c;} } } }
  let r:Rc<Vec<_>>=Rc::new(out.into_iter().map(|(t,c)|(c,t)).collect()); self.am.insert(key,r.clone()); r }
}
fn main(){ let a:Vec<String>=std::env::args().collect(); let fl=&a[1]; let ub:i32=a[2].parse().unwrap(); let slack:i32=a[3].parse().unwrap();
 let mut p=P{named_h:fl.contains('H'),am:HashMap::new(),memo:HashMap::new(),named_n:fl.contains('N'),named_f:fl.contains('F'),named_s:fl.contains('S'),nhit:fl.contains('Q'),n:0};
 let mut e=0; for v in 0..13{e|=b(v);} e&=!(b(W_)|b(EX));
 let pi=if fl.contains('u'){PAY}else if fl.contains('k'){PAY|EXP_}else if fl.contains('x'){PAY|KEYP}else{PAY|KEYP|EXP_};
 let s=S{g:G::Eqk,pi,e,s:vec![W_,EX],pre:false};
 let m=p.solve(&s,ub); eprintln!("flags {} min {} states {} memo {}",fl,m,p.n,p.memo.len());
 if m<INF&&slack>=0{ let mut l:Vec<_>=p.all(&s,m+slack,0).iter().cloned().collect(); l.sort(); for (c,t) in l{println!("{} {}",c,t);} } }
