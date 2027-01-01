// enum9 GOAL BITS [vars..]: every term over the named variables up to BITS bits, run on two contexts that
// differ only in the number of redeemers (one, two). Values are interned; a value is a pair (in context 1, in context 2).
// Terms: variables, builtins with their forces, small constants, application, `case` whose branches are values or
// lambdas that take the case's own arguments, and (let) of a value. Not covered: a lambda passed to another function.
use std::collections::HashMap;
use std::rc::Rc;
type Id = u32; const BAD: Id = 0;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
enum V { Bad, Int(i64), Bool(bool), Unit, Bytes(Vec<u8>), Opaque(&'static str, Vec<Id>),
  // Data
  DC(i64, Id), DM(Id), DL(Id), DI(i64), DB(Vec<u8>),
  List(u8, Vec<Id>), Pair(Id, Id), Arr(Vec<Id>), P(u8, Vec<Id>) }
use V::*;
struct B { n: &'static str, bits: u32, ar: usize }
const BS: &[B] = &[
 B{n:"#headList",bits:15,ar:1},B{n:"#tailList",bits:15,ar:1},B{n:"#dropList",bits:15,ar:2},B{n:"#mkCons",bits:15,ar:2},
 B{n:"#nullList",bits:15,ar:1},B{n:"#chooseList",bits:19,ar:3},B{n:"#ifThenElse",bits:15,ar:3},B{n:"#chooseUnit",bits:15,ar:2},
 B{n:"#chooseData",bits:15,ar:6},B{n:"#fstPair",bits:19,ar:1},B{n:"#sndPair",bits:19,ar:1},B{n:"#listToArray",bits:15,ar:1},
 B{n:"#indexArray",bits:15,ar:2},B{n:"#lengthOfArray",bits:15,ar:1},B{n:"#unConstrData",bits:11,ar:1},B{n:"#unMapData",bits:11,ar:1},
 B{n:"#unListData",bits:11,ar:1},B{n:"#unIData",bits:11,ar:1},B{n:"#unBData",bits:11,ar:1},B{n:"#constrData",bits:11,ar:2},
 B{n:"#mapData",bits:11,ar:1},B{n:"#listData",bits:11,ar:1},B{n:"#iData",bits:11,ar:1},B{n:"#bData",bits:11,ar:1},
 B{n:"#mkPairData",bits:11,ar:2},B{n:"#equalsData",bits:11,ar:2},B{n:"#serialiseData",bits:11,ar:1},B{n:"#lengthOfByteString",bits:11,ar:1},
 B{n:"#equalsInteger",bits:11,ar:2},B{n:"#lessThanInteger",bits:11,ar:2},B{n:"#subtractInteger",bits:11,ar:2},B{n:"#unValueData",bits:11,ar:1},
 B{n:"F",bits:12,ar:2}, // something in hand that wants two values
 B{n:"o",bits:12,ar:2}, // the shops' record opener, a variable in their programs
];
const KEEP_CLOSURES: bool = false;
#[derive(Clone)] struct Item { v: (Id, Id), c: u32, how: Rc<str> }
struct W { vals: Vec<V>, map: HashMap<V, Id>, memo: HashMap<Vec<(Id, Id)>, (u32, Rc<Vec<Item>>)>, useo: bool, usef: bool, goal: Box<dyn Fn(&[V], (Id, Id)) -> bool>, maxint: i64, envs: usize, found: HashMap<String, u32>, lets: bool, prune: bool, low2: u32, o: (Id, Id), hm2: HashMap<Id, u32>, m: (Id, Id, Id, Id), hm: HashMap<Id, u32>, base: HashMap<Id, u32> }
impl W {
  fn i(&mut self, v: V) -> Id { if let Some(&x) = self.map.get(&v) { return x } let n = self.vals.len() as Id; if n > 20_000_000 { println!("  gave up: 20 million values"); std::process::exit(3) } self.vals.push(v.clone()); self.map.insert(v, n); n }
  fn isdata(&self, a: Id) -> bool { matches!(self.vals[a as usize], DC(..)|DM(_)|DL(_)|DI(_)|DB(_)) }
  // can `a` be argument number k of builtin b? (a wrong type fails once the builtin has all its arguments)
  fn ok(&self, b: usize, k: usize, a: Id) -> bool { let v = &self.vals[a as usize]; match BS[b].n {
    "#headList"|"#tailList"|"#nullList" | "#listToArray" => matches!(v, List(..)),
    "#dropList" => if k == 0 { matches!(v, Int(_)) } else { matches!(v, List(..)) },
    "#mkCons" => k == 0 || matches!(v, List(..)),
    "#chooseList" => k > 0 || matches!(v, List(..)), "#ifThenElse" => k > 0 || matches!(v, Bool(_)), "#chooseUnit" => k > 0 || *v == Unit,
    "#chooseData" => k > 0 || self.isdata(a), "#fstPair"|"#sndPair" => matches!(v, Pair(..)),
    "#indexArray" => if k == 0 { matches!(v, Arr(_)) } else { matches!(v, Int(_)) }, "#lengthOfArray" => matches!(v, Arr(_)),
    "#unConstrData" => matches!(v, DC(..)), "#unMapData" => matches!(v, DM(_)), "#unListData" => matches!(v, DL(_)), "#unIData" => matches!(v, DI(_)), "#unBData" => matches!(v, DB(_)),
    "#constrData" => if k == 0 { matches!(v, Int(_)) } else { matches!(v, List(0, _)) }, "#mapData" => matches!(v, List(1, _)), "#listData" => matches!(v, List(0, _)),
    "#iData" | "#equalsInteger" | "#lessThanInteger" | "#subtractInteger" => matches!(v, Int(_)), "#bData" | "#lengthOfByteString" => matches!(v, Bytes(_)),
    "#mkPairData"|"#equalsData"|"#serialiseData" => self.isdata(a), "#unValueData" => matches!(v, DM(_)),
    "F" => a == self.m.0 || a == self.m.1 || a == self.m.2 || a == self.m.3 || a == self.o.0 || a == self.o.1, "o" => k == 0 || matches!(v, DC(..)), _ => false } }
  fn app(&mut self, f: Id, a: Id) -> Id {
    let (b, mut args) = match &self.vals[f as usize] { P(b, x) => (*b as usize, x.clone()), _ => return BAD };
    if a == BAD || !self.ok(b, args.len(), a) { return BAD }
    args.push(a);
    if args.len() < BS[b].ar { return self.i(P(b as u8, args)) }
    let g = |w: &W, k: usize| w.vals[args[k] as usize].clone();
    let r = match (BS[b].n, g(self, 0)) {
      ("#headList", List(_, l)) => return l.first().copied().unwrap_or(BAD),
      ("#tailList", List(t, l)) => if l.is_empty() { Bad } else { List(t, l[1..].to_vec()) },
      ("#nullList", List(_, l)) => Bool(l.is_empty()),
      ("#listToArray", List(_, l)) => Arr(l),
      ("#dropList", Int(n)) => if let List(t, l) = g(self, 1) { List(t, l[(n.max(0) as usize).min(l.len())..].to_vec()) } else { Bad },
      ("#mkCons", h) => if let List(t, l) = g(self, 1) { let good = if t == 0 { self.isdata(args[0]) } else { matches!(h, Pair(..)) }; if good { let mut m = vec![args[0]]; m.extend(l); List(t, m) } else { Bad } } else { Bad },
      ("#chooseList", List(_, l)) => return if l.is_empty() { args[1] } else { args[2] },
      ("#ifThenElse", Bool(x)) => return if x { args[1] } else { args[2] }, ("#chooseUnit", _) => return args[1],
      ("#chooseData", d) => return args[match d { DC(..) => 1, DM(_) => 2, DL(_) => 3, DI(_) => 4, _ => 5 }],
      ("#fstPair", Pair(a, _)) => return a, ("#sndPair", Pair(_, b)) => return b,
      ("#indexArray", Arr(l)) => if let Int(n) = g(self, 1) { return if n >= 0 { l.get(n as usize).copied().unwrap_or(BAD) } else { BAD } } else { Bad },
      ("#lengthOfArray", Arr(l)) => Int(l.len() as i64),
      ("#unConstrData", DC(t, f)) => { let t = self.i(Int(t)); Pair(t, f) }
      ("#unMapData", DM(l)) | ("#unListData", DL(l)) => return l, ("#unIData", DI(n)) => Int(n), ("#unBData", DB(b)) => Bytes(b),
      ("#constrData", Int(t)) => DC(t, args[1]), ("#mapData", _) => DM(args[0]), ("#listData", _) => DL(args[0]), ("#iData", Int(n)) => DI(n), ("#bData", Bytes(b)) => DB(b),
      ("#mkPairData", _) => Pair(args[0], args[1]), ("#equalsData", _) => Bool(args[0] == args[1]),
      ("#serialiseData", _) => Opaque("cbor", vec![args[0]]), ("#lengthOfByteString", Bytes(b)) => Int(b.len() as i64),
      ("#equalsInteger", Int(a)) => if let Int(b) = g(self, 1) { Bool(a == b) } else { Bad }, ("#lessThanInteger", Int(a)) => if let Int(b) = g(self, 1) { Bool(a < b) } else { Bad },
      ("#subtractInteger", Int(a)) => if let Int(b) = g(self, 1) { Int(a - b) } else { Bad },
      ("#unValueData", DM(l)) => { let k = self.vals[l as usize].clone(); if let List(_, l) = k { if l.iter().all(|p| if let Pair(k, _) = self.vals[*p as usize] { matches!(self.vals[k as usize], DB(_)) } else { false }) { Opaque("value", vec![args[0]]) } else { Bad } } else { Bad } }
      ("o", _) => { let (t, f) = if let DC(t, f) = g(self, 1) { (t, f) } else { return BAD }; let l = if let List(_, l) = self.vals[f as usize].clone() { l } else { return BAD };
        let l = l[(t.max(0) as usize).min(l.len())..].to_vec(); if l.is_empty() { return BAD } let x = self.app(args[0], l[0]); let r = self.i(List(0, l[1..].to_vec())); return self.app(x, r) }
      ("F", _) => Opaque("F", args),
      _ => Bad };
    if r == Bad { BAD } else { self.i(r) } }
  fn app2(&mut self, f: (Id, Id), a: (Id, Id)) -> (Id, Id) { (self.app(f.0, a.0), if f == (f.0, f.0) && a.0 == a.1 { self.app(f.0, a.0) } else { self.app(f.1, a.1) }) }
  // what a one-branch case hands over, in one context
  fn parts(&mut self, s: Id) -> Option<(Id, Id)> { match self.vals[s as usize].clone() { Pair(a, b) => Some((a, b)), List(t, l) if !l.is_empty() => { let r = self.i(List(t, l[1..].to_vec())); Some((l[0], r)) } _ => None } }
  fn fun(&self, v: (Id, Id)) -> bool { matches!(self.vals[v.0 as usize], P(..)) || matches!(self.vals[v.1 as usize], P(..)) }
  fn all(&mut self, env: &[((Id, Id), String)], bound: u32, top: bool) -> Rc<Vec<Item>> {
    let mut key: Vec<_> = env.iter().map(|e| e.0).collect(); key.sort(); key.dedup();
    if let Some((b, r)) = self.memo.get(&key) { if *b >= bound { return r.clone() } }
    self.envs += 1;
    let low = { let mut x = 9999; for e in env { if e.0 .0 != e.0 .1 { x = x.min(self.h(e.0 .0)).min(self.h(e.0 .1)) } } if x == 9999 { if self.prune { let z = Rc::new(vec![]); if bound > 45 { self.memo.insert(key, (bound, z.clone())); return z } } 0 } else { x } };
    let mylow2 = if self.usef { let mut x = 9999; for e in env { x = x.min(self.h2(e.0 .0)) } x.min(5000) } else { 0 }; self.low2 = mylow2;
    let n = bound as usize + 1; let mut q: Vec<Vec<Item>> = vec![vec![]; n]; let mut best: HashMap<(Id, Id), u32> = HashMap::new();
    macro_rules! push { ($v:expr, $c:expr, $h:expr) => {{ let (v, c) = ($v, $c); if c <= bound && v != (BAD, BAD) { let e = best.entry(v).or_insert(u32::MAX); if c < *e { *e = c; let h: String = $h; q[c as usize].push(Item { v, c, how: h.into() }); } } }} }
    for (v, h) in env { push!(*v, 12, h.clone()) }
    for k in 0..BS.len() { if BS[k].n == "o" && !self.useo || BS[k].n == "F" && !self.usef { continue } let v = self.i(P(k as u8, vec![])); push!((v, v), BS[k].bits, BS[k].n.into()) }
    for k in 0..=self.maxint { let v = self.i(Int(k)); push!((v, v), 18, k.to_string()) }
    for (v, c, h) in [(Unit, 10, "unit"), (Bool(true), 11, "true"), (Bool(false), 11, "false"), (List(0, vec![]), 21, "nil"), (Bytes(vec![]), 19, "$")] { let v = self.i(v); push!((v, v), c, h.into()) }
    let mut done: Vec<Item> = vec![]; let mut funs: Vec<Item> = vec![];
    for c in 0..n as u32 { let mut j = 0; while j < q[c as usize].len() { let it = q[c as usize][j].clone(); j += 1; self.low2 = mylow2; let over = self.cap(it.v, c, &it.how, bound, low); if over && !(top && it.v.0 != it.v.1) { continue } if best[&it.v] != c || done.iter().rev().take_while(|d| d.c == c).any(|d| d.v == it.v) { continue }
      if top && (self.goal)(&self.vals, it.v) { let d = format!("{}", self.sh(it.v)); let extra = c as i64 - *self.base.get(&it.v.0).unwrap_or(&0) as i64; if !self.found.contains_key(&d) { self.found.insert(d.clone(), c); if self.base.is_empty() || extra <= 110 { println!("  {c} bits  +{extra}  {}   =>  {d}", it.how); } } }
      if over { continue }
      let isf = self.fun(it.v); done.push(it.clone()); if isf { funs.push(it.clone()) }
      // applications: it as argument, it as function
      for k in 0..funs.len() { let f = funs[k].clone(); let cc = 4 + f.c + c; if cc > bound { break } let v = self.app2(f.v, it.v); if v != (BAD, BAD) { push!(v, cc, format!("[{} {}]", f.how, it.how)) } }
      if isf { for k in 0..done.len() { let a = done[k].clone(); let cc = 4 + a.c + c; if cc > bound { break } let v = self.app2(it.v, a.v); if v != (BAD, BAD) { push!(v, cc, format!("[{} {}]", it.how, a.how)) } } }
      // case on a list or a pair, one branch that's a value already, with or without a \ _
      let p = (self.parts(it.v.0), self.parts(it.v.1)); let (hd, tl) = { let g = |x: Option<(Id, Id)>| x.unwrap_or((BAD, BAD)); let (a, b) = (g(p.0), g(p.1)); ((a.0, b.0), (a.1, b.1)) };
      if hd != (BAD, BAD) {
        for k in 0..funs.len() { let f = funs[k].clone(); let cc = 6 + c + f.c; if cc > bound { break } let v = self.app2(f.v, hd); let v2 = self.app2(v, tl); push!(v2, cc, format!("(case {} {})", it.how, f.how)); let v = self.app2(f.v, tl); push!(v, cc + 4, format!("(case {} (\\ _ {}))", it.how, f.how)) }
        // lambdas: names for the head, the tail, or both
        for m in 1..4u32 { let lam = if m == 1 { 4 } else { 8 }; if c + 6 + lam + 12 > bound { continue }
          let mut e = env.to_vec(); let d = env.len(); if m & 1 == 1 { e.push((hd, format!("h{d}"))) } if m & 2 == 2 { e.push((tl, format!("r{d}"))) }
          let sub = self.all(&e, bound - c - 6 - lam, false);
          for s in sub.iter() { let cc = c + 6 + lam + s.c; let used = s.how.contains(&format!("h{d}")) || s.how.contains(&format!("r{d}")); if !used { continue }
            if m == 1 { let v = self.app2(s.v, tl); push!(v, cc, format!("(case {} (\\ h{d} {}))", it.how, s.how)) } else { push!(s.v, cc, format!("(case {} (\\ {} {} {}))", it.how, if m & 1 == 1 { format!("h{d}") } else { "_".into() }, if m & 2 == 2 { format!("r{d}") } else { "_".into() }, s.how)) } } } }
      if isf { for k in 0..done.len() { let s = done[k].clone(); if s.c + 6 + c > bound { break } let p = (self.parts(s.v.0), self.parts(s.v.1)); let g = |x: Option<(Id, Id)>| x.unwrap_or((BAD, BAD)); let (a, b) = (g(p.0), g(p.1)); let (hd, tl) = ((a.0, b.0), (a.1, b.1)); if hd == (BAD, BAD) { continue }
        let v = self.app2(it.v, hd); let v2 = self.app2(v, tl); push!(v2, s.c + 6 + c, format!("(case {} {})", s.how, it.how)); let v = self.app2(it.v, tl); push!(v, s.c + 10 + c, format!("(case {} (\\ _ {}))", s.how, it.how)) } }
      // a name for a value used twice
      if self.lets && c > 20 && c + 8 + 12 + 12 <= bound { let d = env.len(); let mut e = env.to_vec(); e.push((it.v, format!("x{d}"))); let sub = self.all(&e, bound - c - 8, false);
        for s in sub.iter() { if s.how.matches(&format!("x{d}")).count() > 1 { push!(s.v, c + 8 + s.c, format!("[(\\ x{d} {}) {}]", s.how, it.how)) } } }
    } }
    let r = Rc::new(done); if top { println!("  {} values up to {bound} bits, {} environments, {} interned", r.len(), self.envs, self.vals.len()) } self.memo.insert(key, (bound, r.clone())); r }
  // least bits still needed after a value that holds the redeemers before a program can tell one from two (admissible, loose)
  fn h(&mut self, a: Id) -> u32 { let e = if self.usef { 0 } else { 19 }; if a == self.m.0 || a == self.m.1 { return e } if a == self.m.2 || a == self.m.3 { return e + 15 } if let Some(&x) = self.hm.get(&a) { return x }
    let r = match self.vals[a as usize].clone() { List(_, l) => { let mut b = 9999; for (k, x) in l.iter().enumerate() { let y = self.h(*x); if y < 9999 { b = b.min(y + 6 + (10 * k as u32).min(37)) } } b }
      Pair(x, y) => self.h(x).min(self.h(y)), P(_, l) | Arr(l) | Opaque(_, l) => l.iter().map(|x| self.h(*x)).min().unwrap_or(9999), DC(_, x) | DM(x) | DL(x) => self.h(x), _ => 9999 };
    self.hm.insert(a, r); r }
  // the same for the outputs (field 2): bits still needed from a value that holds them
  fn h2(&mut self, a: Id) -> u32 { if a == self.o.0 { return 0 } if a == self.o.1 { return 0 } if let Some(&x) = self.hm2.get(&a) { return x }
    let r = match self.vals[a as usize].clone() { List(_, l) => { let mut b = 9999; for (k, x) in l.iter().enumerate() { let y = self.h2(*x); if y < 9999 { b = b.min(y + 6 + (10 * k as u32).min(37)) } } b }
      Pair(x, y) => self.h2(x).min(self.h2(y)), P(_, l) | Arr(l) | Opaque(_, l) => l.iter().map(|x| self.h2(*x)).min().unwrap_or(9999), DC(_, x) | DM(x) | DL(x) => self.h2(x), _ => 9999 };
    self.hm2.insert(a, r); r }
  fn hasf(&self, a: Id) -> bool { match &self.vals[a as usize] { P(b, l) => BS[*b as usize].n == "F" || l.iter().any(|x| self.hasf(*x)), Opaque("F", _) => true, _ => false } }
  fn cap2(&mut self, v: (Id, Id), c: u32, closed: bool, bound: u32, low: u32, low2: u32) -> bool {
    let a = if v.0 == BAD { v.1 } else { v.0 }; let f = self.hasf(a); let o = self.h2(a);
    if v.0 != v.1 { let x = self.h(v.0).min(self.h(v.1)); let x = if x == 9999 { return true } else { x }; let e = if o < 9999 { o } else { 12 + low2 }; return c + if f { x.min(9999) + if o < 9999 { 0 } else { 4 + 12 + low2 } } else { x + 18 + e } > bound }
    if closed { return c > 45 } if o == 9999 { return true } c + if f { 4 + 12 + low } else { o + 18 + 12 + low } > bound }
  fn cap(&mut self, v: (Id, Id), c: u32, how: &str, bound: u32, low: u32) -> bool { if !self.prune { return false }
    if !self.usef && v.0 != v.1 { let x = self.h(v.0).min(self.h(v.1)); let x = if x == 9999 { 0 } else { x }; return c + x > bound }
    let closed = !how.split(|c: char| !c.is_alphanumeric() && c != '#').any(|w| !w.is_empty() && !w.starts_with('#') && !w.chars().all(|c| c.is_ascii_digit()) && !matches!(w, "case" | "true" | "false" | "unit" | "nil" | "_" | "F" | "o"));
    if self.usef { let l2 = self.low2; return self.cap2(v, c, closed, bound, low, l2) }
    if closed { c > 45 } else { c + low + 12 + 4 > bound } }
  fn sh(&self, v: (Id, Id)) -> String { if v.0 == v.1 { self.s(v.0, 0) } else { format!("{} | {}", self.s(v.0, 0), self.s(v.1, 0)) } }
  fn s(&self, a: Id, d: u32) -> String { if d > 3 { return "..".into() } let l = |x: &Vec<Id>| x.iter().take(4).map(|y| self.s(*y, d + 1)).collect::<Vec<_>>().join(" ") + if x.len() > 4 { " .." } else { "" }; match &self.vals[a as usize] { Bad => "FAIL".into(), Int(n) => n.to_string(), Bool(b) => b.to_string(), Unit => "()".into(), Bytes(b) => format!("bytes{b:?}"), Opaque(n, x) => format!("{n}({})", l(x)),
    DC(t, f) => format!("Constr{t} {}", self.s(*f, d + 1)), DM(f) => format!("Map{}", self.s(*f, d + 1)), DL(f) => format!("List{}", self.s(*f, d + 1)), DI(n) => format!("I{n}"), DB(b) => format!("B{b:?}"), List(_, x) => format!("[{}]", l(x)), Pair(a, b) => format!("({}, {})", self.s(*a, d + 1), self.s(*b, d + 1)), Arr(x) => format!("arr[{}]", l(x)), P(b, x) => format!("<{} {}>", BS[*b as usize].n, l(x)) } }
}
fn main() {
  let a: Vec<String> = std::env::args().collect(); let bound: u32 = a[2].parse().unwrap(); let names: Vec<&str> = a[3..].iter().map(|s| s.as_str()).collect(); let _ = KEEP_CLOSURES;
  let mut w = W { vals: vec![], map: HashMap::new(), memo: HashMap::new(), useo: names.contains(&"o"), usef: a[1] == "both", goal: Box::new(|_, _| false), maxint: 15, envs: 0, found: HashMap::new(), lets: names.contains(&"let"), prune: false, low2: 0, o: (0, 0), hm2: HashMap::new(), m: (0, 0, 0, 0), hm: HashMap::new(), base: HashMap::new() };
  w.i(Bad); let b = |w: &mut W, n: u8| w.i(DB(vec![n])); let i = |w: &mut W, n: i64| w.i(DI(n)); let l = |w: &mut W, x: Vec<Id>| w.i(List(0, x)); let p = |w: &mut W, x: Vec<Id>| w.i(List(1, x));
  let c = |w: &mut W, t: i64, x: Vec<Id>| { let f = w.i(List(0, x)); w.i(DC(t, f)) };
  let own = { let x = b(&mut w, 1); let y = i(&mut w, 100); c(&mut w, 0, vec![x, y]) }; let own2 = { let x = b(&mut w, 2); let y = i(&mut w, 101); c(&mut w, 0, vec![x, y]) };
  let (p1, p2) = (c(&mut w, 1, vec![own]), c(&mut w, 1, vec![own2])); let (r1, r2) = (i(&mut w, 110), i(&mut w, 111));
  let (e1, e2) = (w.i(Pair(p1, r1)), w.i(Pair(p2, r2))); let (m1, m2) = (p(&mut w, vec![e1]), p(&mut w, vec![e1, e2])); let (d1, d2) = (w.i(DM(m1)), w.i(DM(m2)));
  let addr = { let x = b(&mut w, 3); c(&mut w, 0, vec![x]) }; let value = { let x = b(&mut w, 4); let y = i(&mut w, 104); let z = w.i(Pair(x, y)); let z = p(&mut w, vec![z]); w.i(DM(z)) };
  let (dat, scr) = (c(&mut w, 0, vec![]), c(&mut w, 1, vec![])); let out = c(&mut w, 0, vec![addr, value, dat, scr]);
  let e = l(&mut w, vec![]); let el = w.i(DL(e)); let pe = p(&mut w, vec![]); let em = w.i(DM(pe));
  let outs1 = l(&mut w, vec![out]); let outs = w.i(DL(outs1)); let fee = i(&mut w, 105); let mint = { let x = b(&mut w, 6); let y = i(&mut w, 106); let z = w.i(Pair(x, y)); let z = p(&mut w, vec![z]); w.i(DM(z)) };
  let val = { let x = c(&mut w, 0, vec![]); c(&mut w, 0, vec![x, p1]) }; let sig = { let x = b(&mut w, 8); let x = l(&mut w, vec![x]); w.i(DL(x)) }; let id = b(&mut w, 9); let non = c(&mut w, 1, vec![]);
  let mk = |w: &mut W, m: Id| w.i(List(0, vec![el, outs, fee, mint, el, em, val, sig, m, em, id, em, el, non, non]));
  let t = (mk(&mut w, d1), mk(&mut w, d2)); let v = l(&mut w, vec![value, dat, scr]); let (ns, info) = (c(&mut w, 0, vec![addr]), c(&mut w, 1, vec![own, dat])); let q = l(&mut w, vec![ns, info]); let _ = r2;
  let mut env = vec![]; for n in &names { match *n { "t" => env.push((t, "t".to_string())), "f" => { let g = |w: &mut W, a: Id| { let mut l = vec![el]; if let List(_, x) = w.vals[a as usize].clone() { l.extend(x) } w.i(List(0, l)) }; let g0 = g(&mut w, t.0); let g1 = g(&mut w, t.1); env.push(((g0, g1), "f".to_string())) } "v" => env.push(((v, v), "v".into())), "q" => env.push(((q, q), "q".into())), "e" => env.push(((e, e), "e".into())), "x" => { let x = w.i(Opaque("X", vec![])); env.push(((x, x), "x".into())) } _ => {} } }
  let isd = |vals: &[V], a: Id| matches!(vals[a as usize], DC(..)|DM(_)|DL(_)|DI(_)|DB(_));
  let plain = move |vals: &[V], a: Id| -> u32 { match &vals[a as usize] { Bad => 0, Int(n) => 1000 + *n as u32, Bool(b) => 10 + *b as u32, Unit => 12, List(_, l) => 20 + l.is_empty() as u32, Bytes(_) => 13, Opaque(..) => 14, Pair(..) => 15, Arr(_) => 16, P(..) => 17, _ => 18 } };
  let mut base: HashMap<Id, u32> = HashMap::new();
  if a[1] == "both" { w.prune = true; w.m = (m1, m2, d1, d2); w.o = (outs, outs1); }
  if a[1] == "save" { let e1: Vec<_> = env.iter().map(|((x, _), n)| ((*x, *x), n.clone())).collect(); let lb: u32 = 66; let r = w.all(&e1, lb, false); for i in r.iter() { base.insert(i.v.0, i.c); } println!("  {} values for one redeemer up to {lb} bits", base.len()); w.memo.clear(); w.prune = true; w.m = (m1, m2, d1, d2); w.base = base.clone(); }
  w.goal = match a[1].as_str() {
    "map" => Box::new(move |_, x| x == (m1, m2) || x == (d1, d2)),           // the redeemers as a list, or as Data
    "differ" => Box::new(move |vals, x| plain(vals, x.0) != plain(vals, x.1)), // anything a program could act on
    "value" => Box::new(move |vals, x| x.0 == value && !isd(vals, x.1)),     // the output's value, only with one redeemer
    "save" => { let base = base.clone(); Box::new(move |vals, x| x.0 != BAD && x.0 != x.1 && plain(vals, x.0) != plain(vals, x.1) && base.contains_key(&x.0)) }
    "both" => { let mut g = vec![]; for (x, y) in [(outs, (m1, m2)), (outs1, (m1, m2))] { for z in [0, 1] { let q = |w: &mut W, m: Id| { let v = if z == 0 { vec![x, m] } else { vec![m, x] }; w.i(Opaque("F", v)) }; let a = q(&mut w, y.0); let b = q(&mut w, y.1); g.push((a, b)) } } Box::new(move |_, x| g.contains(&x)) }
    "outs" => Box::new(move |_, x| x == (outs, outs)),
    _ => panic!("map, differ, value or outs") };
  w.all(&env, bound, true);
}
