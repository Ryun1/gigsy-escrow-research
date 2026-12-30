// Cheapest access prefix: uniform-cost search over (named values, waiting arguments). Unit: tenths of a bit (55 = 5.5 lovelace a bit; a step = 1.25 bits).
// usage: plan HELPERS SLACK_BITS MAXSOL [award=1 counts time]
use std::collections::{HashMap,BinaryHeap}; use std::cmp::Reverse;
#[derive(Clone,Copy,PartialEq,Eq,Hash,Debug)] enum Val{D(u8),L(u8,u8),T(u8)}
struct Tr{name:Vec<&'static str>,kids:Vec<Vec<u8>>}
type C=i64;
struct P{t:Tr,vals:Vec<Val>,id:HashMap<Val,usize>,useful:Vec<bool>,h:String,tm:C,dem:Vec<(usize,C,C)>}
const ST:C=125; // hundredths of a bit
impl P{
 fn b(&self,bits:C,steps:C,extra:C)->C{bits*100+self.tm*(steps*ST+extra)}
 // cheapest expression for every value from the named set; time counted when aw
 fn expr(&self,n:u64,aw:bool,tx:bool)->Vec<(C,String)>{ let t=if aw{self.tm}else{0}; let mut e:Vec<(C,String)>=vec![(1_000_000_000_000,String::new());self.vals.len()]; let hs=|c:char|self.h.contains(c);
  let mut q=BinaryHeap::new(); for i in 0..self.vals.len(){if n>>i&1==1{let c=1200+t*ST;e[i]=(c,if tx{self.nm(i)}else{String::new()});q.push(Reverse((c,i)))}}
  while let Some(Reverse((c,i)))=q.pop(){ if c>e[i].0{continue} let s=if tx{e[i].1.clone()}else{String::new()};
   let mut push=|v:Val,bits:C,steps:C,ex:C,txt:String,e:&mut Vec<(C,String)>|{ if let Some(&j)=self.id.get(&v){let k=c+bits*100+t*(steps*ST+ex); if k<e[j].0{e[j]=(k,txt);q.push(Reverse((k,j)))}} };
   match self.vals[i]{
    Val::L(d,o)=>{let k=&self.t.kids[d as usize]; let m=k.len() as u8;
      if o<m{push(Val::D(k[o as usize]),19,3,65,if tx{format!("[#headList {}]",s)}else{String::new()},&mut e);push(Val::L(d,o+1),19,3,65,if tx{format!("[#tailList {}]",s)}else{String::new()},&mut e);}
      if o+1<m{let hc=if hs('2'){18}else{25}; push(Val::D(k[o as usize+1]),hc,4,65,if tx{format!("(case {} (\\ _ #headList))",s)}else{String::new()},&mut e);push(Val::L(d,o+2),25,4,65,if tx{format!("(case {} (\\ _ #tailList))",s)}else{String::new()},&mut e);}
      for j in 2..=(m-o){push(Val::L(d,o+j),41,5,172,if tx{format!("[#dropList {} {}]",j,s)}else{String::new()},&mut e)}}
    Val::D(d)=>{let k=&self.t.kids[d as usize]; if k.len()>0{ let hc=if hs('2'){33}else{40};
       push(Val::D(k[0]),hc,6,150,if tx{format!("(case [#unConstrData {}] (\\ _ #headList))",s)}else{String::new()},&mut e);
       push(Val::L(d,1),40,6,150,if tx{format!("(case [#unConstrData {}] (\\ _ #tailList))",s)}else{String::new()},&mut e);
       push(Val::L(d,0),41,6,85,if tx{format!("(case [#unConstrData {}] (\\ _ f f))",s)}else{String::new()},&mut e);
       if hs('F'){push(Val::D(k[0]),16,9,150,if tx{format!("[first {}]",s)}else{String::new()},&mut e)}
       if hs('A')&&k.len()>1{ let hc=if hs('S'){16}else if hs('2'){32}else{39}; push(Val::D(k[1]),hc,16,150,if tx{format!("[open (\\ _ #headList) {}]",s)}else{String::new()},&mut e);push(Val::L(d,2),39,16,150,if tx{format!("[open (\\ _ #tailList) {}]",s)}else{String::new()},&mut e);} } }
    _=>{} } }
  e }
 fn nm(&self,i:usize)->String{match self.vals[i]{Val::D(d)=>self.t.name[d as usize].into(),Val::L(d,o)=>format!("{}_{}",self.t.name[d as usize],o),Val::T(d)=>format!("{}_tag",self.t.name[d as usize])}}
}
fn main(){ let a:Vec<String>=std::env::args().collect(); let h=a[1].clone(); let slack:C=(a[2].parse::<f64>().unwrap()*100.0) as C; let maxsol:usize=a[3].parse().unwrap(); let tm:C=if a.len()>4{a[4].parse().unwrap()}else{1};
 let names=vec!["ctx","tx","red","sinfo","ins","refs","outs","fee","mint","certs","wdrl","range","sigs","reds","dats","opt","own","datum","poster","d","lb","ub","ft","clo","s","z"];
 let ix=|s:&str|names.iter().position(|x|*x==s).unwrap() as u8; let mut kids=vec![vec![];names.len()];
 let mut set=|p:&str,c:&[&str]|{kids[ix(p) as usize]=c.iter().map(|x|ix(x)).collect::<Vec<u8>>()};
 set("ctx",&["tx","red","sinfo"]);set("tx",&["ins","refs","outs","fee","mint","certs","wdrl","range","sigs","reds","dats"]);set("sinfo",&["own","opt"]);set("opt",&["datum"]);set("datum",&["poster","d"]);
 set("range",&["lb","ub"]);set("lb",&["ft","clo"]);set("ft",&["s"]);
 // the transaction really goes on after dats; its tail is never needed
 let mut vals=vec![]; for (i,k) in kids.iter().enumerate(){vals.push(Val::D(i as u8)); if k.len()>0{for o in 0..=k.len(){vals.push(Val::L(i as u8,o as u8))}}} vals.push(Val::T(ix("red")));
 assert!(vals.len()<=64,"{}",vals.len());
 let id:HashMap<Val,usize>=vals.iter().enumerate().map(|(i,v)|(*v,i)).collect();
 let g=|v:Val|id[&v]; let need:Vec<Val>=vec![Val::D(ix("ins")),Val::D(ix("outs")),Val::D(ix("own")),Val::D(ix("poster")),Val::D(ix("d")),Val::D(ix("red")),Val::L(ix("tx"),8),Val::D(ix("range")),Val::D(ix("lb")),Val::D(ix("ft"))];
 fn has(v:Val,k:&Vec<Vec<u8>>,need:&Vec<Val>)->bool{ if need.contains(&v){return true} match v{Val::D(d)=>k[d as usize].len()>0&&has(Val::L(d,0),k,need),Val::L(d,o)=>{(o as usize)<k[d as usize].len()&&(has(Val::D(k[d as usize][o as usize]),k,need)||has(Val::L(d,o+1),k,need))},_=>false}}
 let useful:Vec<bool>=vals.iter().map(|v|has(*v,&kids,&need)).collect();
 let p=P{t:Tr{name:names.clone(),kids:kids.clone()},vals:vals.clone(),id:id.clone(),useful,h:h.clone(),tm,dem:vec![]}; let _=&p.dem;
 // helper definitions beyond open, with binding, minus what they save in the body after the prefix
 let mut base:C=0; for c in h.chars(){base+=match c{'A'=>8700,'O'=>5600,'M'=>6200,'B'=>5900,'F'=>4000,'S'=>4300-2300,'2'=>2700-1400,'L'=>4000,_=>0};}
 let aa=h.contains('A');
 let term=|n:u64,w:&Vec<u8>,tx:bool|->Option<(C,String)>{ // what the rest pays
   let e=p.expr(n,true,tx); let r=p.expr(n,false,tx); let inf=100_000_000_000; let ev=|x:&Vec<(C,String)>,s:&str|x[g(Val::D(ix(s)))].0;
   let mut c=0; for s in ["ins","outs","own"]{c+=ev(&e,s)} c+=2*ev(&e,"poster"); if c>inf{return None}
   let dv=(ev(&r,"d")+0).min(inf); c+=dv; c+=ev(&e,"red"); c+=e[g(Val::L(ix("tx"),8))].0; if c>inf{return None}
   let mut best=inf; let mut bs=String::new();
   for (s,adj) in if h.contains('O'){[("range",-1600),("lb",-3600),("ft",-4000)]}else{[("range",0),("lb",-2000),("ft",-4000)]}{ let i=g(Val::D(ix(s)));
     if w.is_empty(){let k=p.b(4,1,0)+e[i].0+adj; if k<best{best=k;bs=format!("[BODY {}]",e[i].1)}}
     if w.len()==1&&w[0] as usize==i{let k=p.b(20,3,0)+adj; if k<best{best=k;bs=format!("BODY<-waiting {}",s)}} }
   if best>=inf{return None} 
   Some((c+best,format!("{} | ins={} outs={} own={} poster={} d={} red={} g={}",bs,e[g(Val::D(ix("ins")))].1,e[g(Val::D(ix("outs")))].1,e[g(Val::D(ix("own")))].1,e[g(Val::D(ix("poster")))].1,r[g(Val::D(ix("d")))].1,e[g(Val::D(ix("red")))].1,e[g(Val::L(ix("tx"),8))].1))) };
 type S=(u64,Vec<u8>); let start:S=(0,vec![id[&Val::D(0)] as u8]);
 let mut dist:HashMap<S,C>=HashMap::new(); let mut par:HashMap<S,(S,String)>=HashMap::new(); let mut q=BinaryHeap::new();
 // lower bound on what is still to pay: one variable for each use, and an opening for each record not yet opened
 let opens=[ix("ctx"),ix("tx"),ix("sinfo"),ix("opt"),ix("datum")];
 fn under(v:Val,x:u8,k:&Vec<Vec<u8>>)->bool{ // v lies strictly inside x
   match v{Val::L(d,_)|Val::T(d)=>d==x||inside(d,x,k),Val::D(d)=>inside(d,x,k)}} fn inside(d:u8,x:u8,k:&Vec<Vec<u8>>)->bool{k[x as usize].iter().any(|c|*c==d||inside(d,*c,k))}
 let um:Vec<u8>=vals.iter().map(|v|{let mut m=0;for (j,o) in opens.iter().enumerate(){if under(*v,*o,&kids){m|=1<<j}} m}).collect();
 let mut minopen= if aa{1600+tm*(12*ST+80)}else{2100+tm*(4*ST+80)}; if h.contains('O')||h.contains('M'){minopen/=2}
 let varc=1200+tm*ST; let lam=400+tm*ST; let vi=|v:Val|id[&v]; let tx_=ix("tx");
 let dn:Vec<usize>=["ins","outs","own","poster","d","red"].iter().map(|x|vi(Val::D(ix(x)))).chain([vi(Val::L(tx_,8))]).collect();
 let li=if h.contains('L')||h.contains('M'){1600}else{1800+tm*2*ST}; let (sf,c2,op)=(vi(Val::D(ix("sinfo"))),vi(Val::L(ix("ctx"),2)),vi(Val::D(ix("opt")))); let msk=|x:u8|vals.iter().enumerate().filter(|(_,v)|under(**v,x,&kids)).fold(0u64,|a,(i,_)|a|1<<i);
 let (usf,uop)=(msk(ix("sinfo"))|1<<sf,msk(ix("opt"))|1<<op); let txl:Vec<usize>=(0..=8).map(|o|vi(Val::L(tx_,o))).collect();
 let hb=|s:&S|->C{ let mut a=s.0; for w in &s.1{a|=1<<*w} let mut m=0u8; for i in 0..64{if a>>i&1==1{m|=um[i]}}
   let mut c=varc*7+1200+400+tm*ST; for d in &dn{if s.0>>d&1==0{c+=lam}} c+=(5-m.count_ones() as C)*minopen;
   // extra beyond the lambda already counted for each demand
   let on=|v:Val|a>>vi(v)&1==1; let lh=h.contains('L')||h.contains('M'); let q=|b:C,st:C|b*100+tm*st*ST;
   if !on(Val::D(ix("outs"))){c+=if h.contains('2'){q(14,2)}else{q(18,2)}} if !on(Val::D(ix("d"))){c+=q(15,0)-tm*ST}
   if a&usf==0{ c+= if a>>c2&1==1{if lh{1600}else{q(22,3)}}else if lh{3200}else{q(41,6)-if h.contains('2'){700}else{0}}; }
   if a&uop==0{c+=if lh{1600}else{q(26,4)}} if !on(Val::D(ix("poster")))&&a>>vi(Val::L(ix("datum"),0))&1==0&&a>>vi(Val::D(ix("datum")))&1==0{c+=if h.contains('O'){0}else{lam}}
   for w in &s.1{ if !p.useful[*w as usize]{c+=lam} }
   let o=(0..=8).rev().find(|o|a>>txl[*o]&1==1).unwrap_or(0); let rg=on(Val::D(ix("range")))||a&msk(ix("range"))!=0;
   c+=match o{8=>0,7=>q(18,2),6=>q(25,3),_=>q(41,4)}; if h.contains('O'){c-=1600} if on(Val::D(ix("ft"))){c-=4000}else if on(Val::D(ix("lb"))){c-=2000} if !rg{c+=q(22,2)-if o==7{q(22,2)}else{0}} c };
 let mut best=1_000_000_000_000; let mut sols:Vec<(C,S,String)>=vec![]; { // the prefix of base c3, as the first upper bound
   let nm:u64=[Val::D(ix("ins")),Val::L(tx_,1),Val::D(ix("red")),Val::D(ix("own")),Val::D(ix("poster")),Val::L(ix("datum"),1),Val::D(ix("range")),Val::L(tx_,8)].iter().fold(0,|a,v|a|1<<vi(*v));
   if aa{let c=8700+p.b(249,28+5*12+4,5*80+172+130)+term(nm,&vec![],false).unwrap().0; println!("c3 prefix {:.2}, bound at the start {:.2}",c as f64/100.0,(base+hb(&start)) as f64/100.0); best=if h.len()>1{(if tm==0{49200}else{62337})}else{c};} }
 dist.insert(start.clone(),base); q.push(Reverse((base+hb(&start),base,start.clone()))); let mut cnt=0u64;
 while let Some(Reverse((f,c,s)))=q.pop(){ if f>best+slack{break} if c>dist[&s]{continue} cnt+=1; if cnt>40_000_000{eprintln!("state limit");break}
  if let Some((tc,txt))=term(s.0,&s.1,false){ let tot=c+tc; if tot<best{best=tot} if tot<=best+slack{{let _=txt; sols.push((tot,s.clone(),String::new()))}} }
  let mut nx:Vec<(C,S,String)>=vec![]; let (n,w)=(s.0,&s.1);
  let list=|d:u8,o:u8,rest:&[u8]|->Vec<u8>{let k=&kids[d as usize];let mut v=vec![g(Val::D(k[o as usize])) as u8,g(Val::L(d,o+1)) as u8];v.extend_from_slice(rest);v};
  if let Some(&x)=w.first(){ let rest=&w[1..]; let v=vals[x as usize];
   nx.push((p.b(4,1,0),(n,rest.to_vec()),"\\_".into())); if p.useful[x as usize]&&n>>x&1==0{nx.push((p.b(4,1,0),(n|1<<x,rest.to_vec()),format!("\\{}",p.nm(x as usize))))}
   match v{ Val::D(d) if kids[d as usize].len()>0=>{ if aa{nx.push((p.b(16,12,80),(n,list(d,0,rest)),"open".into()))}
       if h.contains('O'){let k=kids[d as usize][0]; if kids[k as usize].len()>0{let mut r=vec![g(Val::L(d,1)) as u8];r.extend_from_slice(rest);nx.push((p.b(16,30,160),(n,list(k,0,&r)),"open2".into()))}}
       if h.contains('B'){let mut r=vec![g(Val::T(2)) as u8,g(Val::L(d,0)) as u8];r.extend_from_slice(rest);nx.push((p.b(16,8,80),(n,r),"B".into()))} }
     Val::L(d,o) if (o as usize)<kids[d as usize].len()=>{ if h.contains('L'){nx.push((p.b(16,6,0),(n,list(d,o,rest)),"L".into()))}
       if h.contains('M'){let k=kids[d as usize][o as usize]; if kids[k as usize].len()>0{let mut r=vec![g(Val::L(d,o+1)) as u8];r.extend_from_slice(rest);nx.push((p.b(16,18,80),(n,list(k,0,&r)),"M".into()))}} }
     _=>{} } }
  if n!=0&&w.len()<=6{ let e=p.expr(n,true,false); for i in 0..vals.len(){ if e[i].0>=100_000_000_000||!p.useful[i]{continue} match vals[i]{
     Val::L(d,o) if (o as usize)<kids[d as usize].len()=>nx.push((p.b(6,1,0)+e[i].0,(n,list(d,o,w)),format!("case {}",e[i].1))),
     Val::D(d) if kids[d as usize].len()>0=>{ let mut r=vec![g(Val::T(2)) as u8,g(Val::L(d,0)) as u8];r.extend_from_slice(w);nx.push((p.b(21,4,80)+e[i].0,(n,r),format!("case [#unConstrData {}]",e[i].1)));
        let mut r=vec![i as u8];r.extend_from_slice(w);nx.push((p.b(4,1,0)+e[i].0,(n,r),format!("push {}",e[i].1)))}
     _=>{} } } }
  for (dc,ns,t) in nx{ let nc=c+dc; let f=nc+hb(&ns); if f>best+slack{continue} if nc<*dist.get(&ns).unwrap_or(&C::MAX){dist.insert(ns.clone(),nc);par.insert(ns.clone(),(s.clone(),t));q.push(Reverse((f,nc,ns)))} }
 }
 sols.sort(); let mut bad=0; let mut shown=0; println!("helpers {} : best {:.2} bits-equivalent, {} states, {} endings within slack",h,best as f64/100.0,cnt,sols.len());
 for (t,s,_) in sols.iter().take(maxsol){ let txt=term(s.0,&s.1,true).unwrap().1; let mut path=vec![]; let mut k=s.clone(); while let Some((q,l))=par.get(&k){path.push(l.clone()); if dist[&k]+hb(&k)>*t{bad+=1} k=q.clone()} path.reverse(); if shown<12 {println!("  {:.2}  {} => {}",*t as f64/100.0,path.join(" ; "),txt);} shown+=1; } if bad>0{println!("  LOWER BOUND BROKEN {} times",bad)}
}
