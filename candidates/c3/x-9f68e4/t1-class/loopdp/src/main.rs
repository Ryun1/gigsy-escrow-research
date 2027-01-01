//! loopdp: whole programs from nothing for a contract with one search loop. Extends ../floor-copy (which has no loop). See ../memo.md.
//! loopdp owner|time-lock --beat X [--cap 5] [--miss MEM,CPU] [--show 5] [--loose L] [--nopick] [--helper I] [--bodies LEN]
//! State: (names in scope, facts still to prove, in the loop's body or not). On the scored runs each round of the loop runs once (a hit in round 1), so price is
//! a sum over nodes; the miss branch costs bits only, and what a miss runs is kept as two more numbers when --miss sets a limit.
//! An expression may prove facts itself: `(case v (\ a SPINE f))`, where v's second part waits for f, a builtin, while SPINE uses a (tests, even the whole loop).
use std::{collections::{HashMap, BinaryHeap, BTreeMap}, rc::Rc, cmp::Reverse};
type Id = u32;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
enum Val { C(u8, Vec<Id>), DB(u8), DI(u8), DS, SL, DKS, KL, By(u8), Num(u8), Atom(u16), L(Vec<Id>), P(u8, Id), I(i32), K(u16, bool), Leaf(u8) }
use Val::*;
#[derive(Debug)]
enum Tm { Var(Id), Lam(Id, T), App(T, T), Case(T, Vec<T>), Bi(u8), Int(i32), Unit, Err }
type T = Rc<Tm>;
#[derive(Clone, Copy, PartialEq, Debug, Default)] struct C3 { b: u32, m: u32, c: u32 }
impl C3 { fn run(self) -> f64 { self.m as f64 * 0.0577 + self.c as f64 * 0.0000721 } fn s(self) -> f64 { 5.5 * self.b as f64 + self.run() } }
impl std::ops::Add for C3 { type Output = C3; fn add(self, o: C3) -> C3 { C3 { b: self.b + o.b, m: self.m + o.m, c: self.c + o.c } } }
const fn n(b: u32, steps: u32) -> C3 { C3 { b, m: 100 * steps, c: 16000 * steps } }
const fn x(m: u32, c: u32) -> C3 { C3 { b: 0, m, c } }
const HD: u8 = 0; const TL: u8 = 1; const DROP: u8 = 2; const UNC: u8 = 3; const UNB: u8 = 4; const UNI: u8 = 5; const UNL: u8 = 6; const SND: u8 = 7; const EQD: u8 = 8; const EQB: u8 = 9; const LTI: u8 = 10; const LEI: u8 = 11; const ITE: u8 = 12;
const NAME: [&str; 13] = ["headList", "tailList", "dropList", "unConstrData", "unBData", "unIData", "unListData", "sndPair", "equalsData", "equalsByteString", "lessThanInteger", "lessThanEqualsInteger", "ifThenElse"];
const FO: [u32; 13] = [1, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1];
const UNA: [u8; 7] = [HD, TL, UNC, UNB, UNI, UNL, SND];
fn nd(b: u8) -> C3 { n(11 + 4 * FO[b as usize], 1 + FO[b as usize]) }
// facts to prove: the owner signed, the time is right; INL: we're in the loop's body. From 32 up: "this child was used", for the bound's small problems
// two-of-three: KEYF, SGF: the closed list of keys / of signers is still to be handed to the loop core (../core), which runs those two expressions VK/3 and VS/3 times on average
const KEYF: u16 = 8; const SGF: u16 = 16;
const SIG: u16 = 1; const TIME: u16 = 2; const INL: u16 = 4;
const OWN: u16 = 1; const SIGS: u16 = 2; const START: u16 = 4; const OPENS: u16 = 8; const ELEM: u16 = 16;
const LEI_C: C3 = x(1, 43837); const LTI_C: C3 = x(1, 45290); const EQD_C: C3 = x(1, 1116380); const EQB_C: C3 = x(1, 29055); const ITE_C: C3 = x(1, 76049);
const KNOT: C3 = n(107, 10); const MISS: C3 = n(0, 8); // form B or C, without the list, the test and what a hit does
const M: C3 = n(12, 1);
fn leaves(need: u16) -> u16 { (need & !31) | if need & SIG != 0 { OWN | if need & INL != 0 { ELEM } else { SIGS } } else { 0 } | if need & TIME != 0 { START | OPENS } else { 0 } | if need & KEYF != 0 { OWN } else { 0 } | if need & SGF != 0 { SIGS } else { 0 } }
fn bi(b: u8) -> T { Rc::new(Tm::Bi(b)) } fn ap(f: T, x: T) -> T { Rc::new(Tm::App(f, x)) } fn lam(i: Id, b: T) -> T { Rc::new(Tm::Lam(i, b)) } fn var(i: Id) -> T { Rc::new(Tm::Var(i)) } fn cas(s: &T, b: T) -> T { Rc::new(Tm::Case(s.clone(), vec![b])) }
const S_: Id = 7001; const R_: Id = 7002; const G_: Id = 7003; const H_: Id = 7004; const HP: Id = 7005; const X_: Id = 8000;
/// where several values come from at once: `(case t F)` or `[o F t]`, or the program itself being `[o F]`; then more `[o ..]` round F (`nest`), each opening the first value (or naming that one and opening the second), with the rest waiting
#[derive(Clone)] struct Src { c: C3, t: Option<T>, open: bool, nest: Vec<Option<Id>>, args: Vec<Id>, names: Vec<Id>, pre: u16 }
impl Src { fn term(&self, mut f: T) -> T { let o = |f: T| ap(var(O_), f); for x in self.nest.iter().rev() { f = o(f); if let Some(i) = x { f = lam(*i, f) } } match (&self.t, self.open) { (Some(t), false) => cas(t, f), (Some(t), true) => ap(o(f), t.clone()), _ => o(f) } } }
const O_: Id = 7006; const K_: Id = 7007;
#[derive(Clone)] enum Sp { Src(Src), Let(T, Id), Test(T, bool), Loop(T, Id), Sig(T), Give(T, u8), Nop }
struct Ln { sp: Sp, up: Option<Rc<Ln>> }
type Spine = Option<Rc<Ln>>;
fn close(mut s: Spine, end: T) -> T { let mut t = end; while let Some(l) = s { t = match &l.sp { Sp::Nop => t, Sp::Give(e, k) => ap(lam(9000 + *k as Id, t), e.clone()), Sp::Src(q) => q.term(q.args.iter().rev().fold(t, |t, &a| lam(a, t))), Sp::Let(e, v) => ap(lam(*v, t), e.clone()), Sp::Test(e, true) => Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Err), t])), Sp::Test(e, false) => cas(e, t),
    Sp::Sig(e) => Rc::new(Tm::Case(e.clone(), vec![cas(&var(R_), ap(var(S_), var(S_))), t])), Sp::Loop(l, e) => ap(lam(G_, cas(l, ap(var(G_), var(G_)))), lam(S_, lam(*e, lam(R_, t)))) }; s = l.up.clone() } t }
#[derive(Clone)] struct Ent { c: C3, t: T }
type Key = (Id, u16);
type Res = BTreeMap<Key, Vec<Ent>>;
/// A function used more than once: a chain of openings from one list, pair or record. `seg`: the chain cut at each record it enters, for the bound:
/// a call's price is shared equally between the records it opens, so that no record is charged more than the whole.
#[derive(Clone, Debug)] struct Help { t: T, st: Vec<St>, run: C3, seg: Vec<Vec<St>> }
#[derive(Clone, Copy, Debug, PartialEq)] enum St { U(u8), CD, CU(u8), DK(i32), CK(i32) } // [#b _], (case _ #dropList), (case _ (\ _ #b)), [#dropList k _], (case _ (\ _ [#dropList k]))
use St::*;
fn sbits(s: St) -> C3 { match s { U(b) => n(4, 1) + nd(b), CD => n(6, 1) + nd(DROP), CU(b) => n(10, 2) + nd(b), DK(_) => n(26, 3) + nd(DROP), CK(_) => n(32, 4) + nd(DROP) } } // with the number: 18 bits, a step
fn scost(s: St) -> C3 { match s { CD => x(4, 116711), DK(k) | CK(k) => x(4, 116711 + 1957 * k as u32), U(b) | CU(b) => match b { HD => x(32, 83150), TL => x(32, 81663), UNC => x(32, 24588), UNB => x(32, 20142), UNI => x(32, 20744), UNL => x(32, 25933), _ => x(32, 141992) } } }
fn sterm(s: St, t: T) -> T { let dk = |k: i32| ap(bi(DROP), Rc::new(Tm::Int(k))); match s { U(b) => ap(bi(b), t), CD => cas(&t, bi(DROP)), CU(b) => cas(&t, lam(X_, bi(b))), DK(k) => ap(dk(k), t), CK(k) => cas(&t, lam(X_, dk(k))) } }
impl Help {
    fn new(st: &[St]) -> Help { let t = st.iter().fold(var(HP), |t, &s| sterm(s, t)); let run = st.iter().fold(n(0, 1), |c, &s| c + C3 { b: 0, ..sbits(s) } + scost(s)); let mut seg: Vec<Vec<St>> = vec![vec![]]; for &s in st { if matches!(s, U(UNC | UNB | UNI | UNL)) { seg.push(vec![]) } seg.last_mut().unwrap().push(s) } Help { t, st: st.to_vec(), run, seg } }
    /// what defining it costs: application, two lambdas, body
    fn def(&self) -> C3 { n(8 + 4 + 12 + self.st.iter().map(|&s| sbits(s).b).sum::<u32>(), 3) }
    /// the same chain as an opener, `(\ k x (case CHAIN k))`: what defining it costs, and a call without the first `app` for x: `[o F]` put where x arrives by itself
    fn odef(&self) -> C3 { n(46 + self.st.iter().map(|&s| sbits(s).b).sum::<u32>(), 3) }
    fn oshare(&self) -> C3 { let k = self.seg.iter().filter(|s| !s.is_empty()).count() as u32; let c = n(16, 5) + self.run; C3 { b: c.b / k, m: c.m / k, c: c.c / k } }
    fn oterm(&self) -> T { lam(K_, lam(HP, Rc::new(Tm::Case(self.t.clone(), vec![var(K_)])))) }
    fn share(&self, c: C3) -> C3 { let k = self.seg.iter().filter(|s| !s.is_empty()).count() as u32; let c = c + self.run; C3 { b: c.b / k, m: c.m / k, c: c.c / k } }
}
/// chains of up to `len` openings that fit together
fn chains(len: usize) -> Vec<Vec<St>> { // kinds: 0 anything, 1 Data, 2 pair, 3 list, 4 pair or list, 5 done
    let mut o = vec![]; let mut lv: Vec<(Vec<St>, u8)> = vec![(vec![], 0)];
    for _ in 0..len { let mut nx = vec![]; for (c, k) in &lv { let k = *k; let mut q = |s: St, r: u8| { let mut c = c.clone(); c.push(s); nx.push((c, r)) };
        if k < 2 { q(U(UNC), 2); q(U(UNB), 5); q(U(UNI), 5); q(U(UNL), 5) } if k == 0 || k == 2 { q(U(SND), 3); q(CD, 3) } if k == 0 || k == 3 { q(U(HD), 1); q(U(TL), 3); for i in 1..9 { q(DK(i), 3) } } if k == 0 || k == 2 || k == 3 { q(CU(HD), 1); q(CU(TL), 3); for i in 1..9 { q(CK(i), 3) } } }
        o.extend(nx.iter().map(|x| x.0.clone())); lv = nx } o
}
struct W { v: Vec<Val>, ix: HashMap<Val, Id>, lv: Vec<u16>, memo: HashMap<(Vec<Id>, u16, bool), (f64, Rc<Res>)>, dis: HashMap<(Vec<Id>, u16, bool), (f64, Rc<Vec<(C3, Spine)>>)>, cap: usize, mini: bool, pick: bool, timed: bool, hole: Id, miss: Option<(u32, u32)>, elem: Id, root: Id,
    hh: HashMap<(Vec<Id>, u16), f64>, small: HashMap<(u8, usize, Vec<usize>, Vec<u8>, bool), f64>, loose: f64, help: Vec<Help>, op: Option<Help>, hc: HashMap<(usize, Id), Option<(Id, C3)>>, debug: bool, mul: [u32; 2], labels: usize, solves: usize, t0: std::time::Instant }
impl W {
    fn new(cap: usize) -> W { W { v: vec![], ix: HashMap::new(), lv: vec![], memo: HashMap::new(), dis: HashMap::new(), cap, mini: false, pick: true, timed: false, hole: Id::MAX, miss: None, elem: Id::MAX, root: Id::MAX, hh: HashMap::new(), small: HashMap::new(), loose: 0.0, help: vec![], op: None, hc: HashMap::new(), debug: false, mul: [3, 3], labels: 0, solves: 0, t0: std::time::Instant::now() } }
    fn id(&mut self, v: Val) -> Id { if let Some(&i) = self.ix.get(&v) { return i } let l = match &v { C(_, f) | L(f) => f.iter().map(|&i| self.lv[i as usize]).fold(0, |a, b| a | b), P(_, l) => self.lv[*l as usize], DB(k) | By(k) => if *k == 0 { OWN } else { ELEM }, DI(k) | Num(k) => if *k == 0 { START } else { OPENS }, DS | SL => SIGS, DKS | KL => OWN, Leaf(k) => 32 << k, _ => 0 };
        let i = self.v.len() as Id; self.v.push(v.clone()); self.ix.insert(v, i); self.lv.push(l); i }
    fn va(&self, i: Id) -> &Val { &self.v[i as usize] }
    fn un(&mut self, b: u8, a: Id) -> Option<(Id, C3)> {
        let v = self.va(a).clone(); Some(match (b, v) { (HD, L(l)) if !l.is_empty() => (l[0], x(32, 83150)), (TL, L(l)) if !l.is_empty() => (self.id(L(l[1..].to_vec())), x(32, 81663)), (UNC, C(t, f)) if !self.mini || a == self.hole => { let l = self.id(L(f)); (self.id(P(t, l)), x(32, 24588)) }
            (UNB, DB(k)) => (self.id(By(k)), x(32, 20142)), (UNI, DI(k)) => (self.id(Num(k)), x(32, 20744)), (UNL, DS) => (self.id(SL), x(32, 25933)), (UNL, DKS) => (self.id(KL), x(32, 25933)), (SND, P(_, l)) => (l, x(32, 141992)), _ => return None }) }
    fn drop(&mut self, k: i32, a: Id) -> Option<(Id, C3)> { let L(l) = self.va(a).clone() else { return None }; if k as usize >= l.len() { return None } Some((self.id(L(l[k as usize..].to_vec())), x(4, 116711 + 1957 * k as u32))) }
    fn parts(&mut self, i: Id) -> Option<(Id, Id)> { match self.va(i).clone() { P(t, l) => Some((self.id(I(t as i32)), l)), L(l) if !l.is_empty() => Some((l[0], self.id(L(l[1..].to_vec())))), _ => None } }
    /// helper i on one argument
    fn hp(&mut self, i: usize, a: Id) -> Option<(Id, C3)> { if self.mini { return None } let k = (i, a); if let Some(r) = self.hc.get(&k) { return *r } let t = self.help[i].t.clone(); let r = self.ev(&t, a); self.hc.insert(k, r); r }
    fn ev(&mut self, t: &T, a: Id) -> Option<(Id, C3)> { let s1 = n(0, 1); let z = |c: C3| C3 { b: 0, ..c };
        Some(match &**t { Tm::Var(_) => (a, s1), Tm::App(f, y) => match &**f { Tm::Bi(b) => { let (v, c) = self.ev(y, a)?; let (o, d) = self.un(*b, v)?; (o, c + d + s1 + z(nd(*b))) }
                Tm::App(g, k) => { let (Tm::Bi(DROP), Tm::Int(k)) = (&**g, &**k) else { return None }; let (v, c) = self.ev(y, a)?; let (o, d) = self.drop(*k, v)?; (o, c + d + n(0, 3) + z(nd(DROP))) } _ => return None },
            Tm::Case(y, br) => { let (v, c) = self.ev(y, a)?; match &*br[0] { Tm::Bi(DROP) => { let P(k, l) = self.va(v).clone() else { return None }; let (o, d) = self.drop(k as i32, l)?; (o, c + d + s1 + z(nd(DROP))) }
                Tm::Lam(_, f) => { let (_, l) = self.parts(v)?; match &**f { Tm::Bi(b) => { let (o, d) = self.un(*b, l)?; (o, c + d + n(0, 2) + z(nd(*b))) } Tm::App(g, k) => { let (Tm::Bi(DROP), Tm::Int(k)) = (&**g, &**k) else { return None }; let (o, d) = self.drop(*k, l)?; (o, c + d + n(0, 4) + z(nd(DROP))) } _ => return None } } _ => return None } }
            _ => return None }) }
    fn rel(&self, i: Id, need: u16) -> bool { if let I(k) = self.va(i) { return *k > 0 && leaves(need) != 0 } self.lv[i as usize] & leaves(need) != 0 }
    fn with(&self, g: &[Id], add: &[Id], need: u16) -> Vec<Id> { let mut o: Vec<Id> = g.iter().chain(add).copied().filter(|&i| i == self.hole || self.rel(i, need)).collect(); o.sort(); o.dedup(); o }
    /// everything that hands over several values at once, starting from v
    fn srcs(&mut self, v: Id, e: C3, t: &T, need: u16) -> Vec<Src> {
        let mut o = vec![]; if let Some((a, b)) = self.parts(v) { o.push(Src { c: e + n(6, 1), t: Some(t.clone()), open: false, nest: vec![], args: vec![a, b], names: vec![], pre: 0 }) } let Some(h) = self.op.clone() else { return o };
        if let Some((ar, c)) = self.ochain(&h, v) { o.push(Src { c: e + c + if self.mini { n(0, 0) } else { n(4, 1) }, t: Some(t.clone()), open: true, nest: vec![], args: ar, names: vec![], pre: 0 }) }
        self.deeper(o, &h, need)
    }
    /// `[o F]` given v: what F gets, and what it all costs. In a record's own small problem only the part of the chain that lies in the record
    fn ochain(&mut self, h: &Help, v: Id) -> Option<(Vec<Id>, C3)> {
        let (r, c) = if self.mini { let sg = h.seg.last().unwrap().clone(); if (h.seg.iter().filter(|s| !s.is_empty()).count() > 1 || matches!(sg[0], U(UNC))) != (v == self.hole) { return None } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); (self.ev(&t, v)?.0, h.oshare()) } else { let (r, c) = self.ev(&h.t, v)?; (r, c + n(16, 5)) };
        let (a, b) = self.parts(r)?; Some((vec![a, b], c)) }
    /// for the bound: a chain through several records, and what its part in this one leads to
    fn ocross(&mut self, h: &Help, v: Id) -> Option<Id> { let last = h.seg.len() - 1; for (i, sg) in h.seg.iter().enumerate() { if i == last || sg.is_empty() || (i > 0) != (v == self.hole) { continue } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); if let Some((o, _)) = self.ev(&t, v) { if matches!(self.va(o), Leaf(_)) { return Some(o) } } } None }
    fn deeper(&mut self, mut o: Vec<Src>, h: &Help, need: u16) -> Vec<Src> { let mut i = 0; while i < o.len() { let q = o[i].clone(); i += 1; if q.nest.len() == 3 || q.args.is_empty() { continue }
            // in a record's own small problem the field that's opened next counts as used, and the rest of the arguments still arrive
            if self.mini { if q.pre != 0 { continue } if let Leaf(k) = self.va(q.args[0]) { let bit = 32 << *k; if need & bit != 0 { o.push(Src { pre: bit, args: q.args[1..].to_vec(), ..q.clone() }) } }
                if q.args.len() > 1 { if let Some(l) = self.ocross(h, q.args[1]) { if let Leaf(k) = self.va(l) { let bit = 32 << *k; if need & bit != 0 { let mut ar = q.args.clone(); ar.remove(1); o.push(Src { c: q.c + h.oshare(), pre: bit, args: ar, ..q.clone() }) } } } if let Some((ar, c)) = self.ochain(h, q.args[1]) { let mut names = q.names.clone(); names.push(q.args[0]); let mut nest = q.nest.clone(); nest.push(Some(q.args[0])); let mut ar = ar; ar.extend(&q.args[2..]); o.push(Src { c: q.c + c + n(4, 1), nest, args: ar, names, ..q.clone() }) } } continue }
            for skip in 0..2 { if skip < q.args.len() { if let Some((mut ar, c)) = self.ochain(h, q.args[skip]) { ar.extend(&q.args[skip + 1..]); let mut nest = q.nest.clone(); let mut names = q.names.clone(); if skip == 1 { names.push(q.args[0]); nest.push(Some(q.args[0])) } else { nest.push(None) } o.push(Src { c: q.c + c + n(4 * skip as u32, skip as u32), nest, args: ar, names, ..q.clone() }) } } } } o }
    fn ends(&mut self, b: Id, ints: &[(i32, C3, T)]) -> Vec<(C3, Id, T)> { let mut end = vec![]; for k in UNA { if let Some((o, c)) = self.un(k, b) { end.push((nd(k) + c, o, bi(k))) } } for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, b) { end.push((M + c, o, var(H_ + 100 * i as Id))) } } for (k, kc, kt) in ints { if let Some((o, c)) = self.drop(*k, b) { end.push((n(4, 1) + nd(DROP) + *kc + c, o, ap(bi(DROP), kt.clone()))) } } end }
    // ---- the bound ----
    /// The least that must still be spent from these names to prove `need`, as 5.5 x bits + run. Nodes are charged to the record they open; each record's own least is a small search of its own.
    fn h(&mut self, g: &[Id], need: u16) -> f64 {
        if self.mini { return (need >> 5).count_ones() as f64 * M.s() } if need & 31 == 0 { return 0.0 } let k = (g.to_vec(), need); if let Some(&r) = self.hh.get(&k) { return r }
        let conv = |w: &W, b: u8, k: u32| -> f64 { let a = (n(15, 2) + x(32, k)).s(); w.help.iter().fold(a, |a, h| if h.st.last() == Some(&U(b)) { a.min(h.share(M).s()) } else { a }) }; let has = |w: &W, v: Val| w.ix.get(&v).map_or(false, |i| g.contains(i)); let mut fixed = 0.0; let mut use_: Vec<Id> = vec![]; let m = M.s();
        if need & SIG != 0 { if need & INL == 0 { fixed += KNOT.s(); if has(self, SL) { fixed += m } else { fixed += conv(self, UNL, 25933); let d = self.id(DS); use_.push(d) } }
            fixed += (n(19, 3) + M).s(); let ub = conv(self, UNB, 20142); let xb = if has(self, By(1)) { 0.0 } else { ub }; if has(self, By(0)) { fixed += m + (EQB_C.s() + xb).min(EQD_C.s()) } else { fixed += EQD_C.s().min(EQB_C.s() + ub + xb); let d = self.id(DB(0)); use_.push(d) } }
        if need & TIME != 0 { fixed += (n(25, 4) + LEI_C).s(); for k in 0..2 { if has(self, Num(k)) { fixed += m } else { fixed += conv(self, UNI, 20744); let d = self.id(DI(k)); use_.push(d) } } }
        for (f, l, d) in [(KEYF, KL, DKS), (SGF, SL, DS)] { if need & f != 0 { if has(self, l) { fixed += m } else { fixed += conv(self, UNL, 25933); let d = self.id(d); use_.push(d) } } }
        let r = (fixed + self.open(g, use_)).max(0.0) - self.loose; self.hh.insert(k, r); r
    }
    /// records whose child is wanted: each is opened, deepest first
    fn open(&mut self, g: &[Id], want: Vec<Id>) -> f64 {
        let mut c = 0.0; let mut w = vec![]; for i in want { if g.contains(&i) { c += M.s() } else { w.push(i) } } w.sort(); w.dedup(); if w.is_empty() || w == [self.root] { return c + if w.is_empty() { 0.0 } else { 1e6 } }
        // the deepest record: one that contains no other record with a wanted child
        let recs: Vec<Id> = (0..self.v.len() as Id).filter(|&r| matches!(self.va(r), C(..)) && if let C(_, f) = self.va(r) { f.iter().any(|x| w.contains(x)) } else { false }).collect();
        let r = *recs.iter().find(|&&r| !recs.iter().any(|&q| q != r && self.inside(q, r))).unwrap(); let C(tag, f) = self.va(r).clone() else { unreachable!() };
        let u: Vec<usize> = (0..f.len()).filter(|&i| w.contains(&f[i])).collect(); let rest: Vec<Id> = w.iter().copied().filter(|x| !f.contains(x)).collect();
        let mut s: Vec<u8> = vec![]; for &i in g { match self.va(i) { P(t, l) if *t == tag && *self.va(*l) == L(f.clone()) => s.push(100), L(l) if !l.is_empty() && f.ends_with(l) => s.push((f.len() - l.len()) as u8), I(k) => s.push(200 + *k as u8), _ => {} } } s.sort();
        let mut best = 1e6f64; if s.iter().any(|&x| x < 200) { let a = self.rec(tag, f.len(), &u, &s, false); if a < 1e5 { best = a + self.open(g, rest.clone()) } }
        let a = self.rec(tag, f.len(), &u, &s, true); if a < best { let mut rest = rest; rest.push(r); best = best.min(a + self.open(g, rest)) } c + best
    }
    fn inside(&self, a: Id, b: Id) -> bool { if a == b { return true } if let C(_, f) = self.va(b) { f.iter().any(|&x| self.inside(a, x)) } else { false } }
    /// one record alone: the least to get one use of each wanted field, from these parts of it (and the record itself, whose mention is free)
    fn rec(&mut self, tag: u8, len: usize, u: &[usize], s: &[u8], hole: bool) -> f64 {
        let k = (tag, len, u.to_vec(), s.to_vec(), hole); if let Some(&r) = self.small.get(&k) { return r }
        let mut w = W::new(5); w.mini = true; w.timed = self.timed && self.pick; w.help = self.help.clone(); w.op = self.op.clone(); let f: Vec<Id> = (0..len).map(|i| if let Some(j) = u.iter().position(|&x| x == i) { w.id(Leaf(j as u8)) } else { w.id(Atom(i as u16)) }).collect();
        let r = w.id(C(tag, f.clone())); let l = w.id(L(f.clone())); let mut g: Vec<Id> = s.iter().map(|&c| match c { 100 => w.id(P(tag, l)), 200.. => w.id(I(c as i32 - 200)), c => w.id(L(f[c as usize..].to_vec())) }).collect(); if hole { w.hole = r; g.push(r) } g.sort();
        let need = (0..u.len()).fold(0u16, |a, i| a | 32 << i); let mut bud = 200.0; let mut r = 1e6; while bud < 3000.0 { if let Some(x) = w.search(&g, need, bud, false).first() { r = x.0.s(); break } bud *= 1.3; } self.small.insert(k, r); r
    }
    // ---- expressions ----
    /// Every value an expression over these names can have, with the facts its evaluation proves. Entries that can't lead to anything within `bud` are left out.
    fn solve(&mut self, g: &[Id], need: u16, bud: f64) -> Rc<Res> {
        let tri = self.miss.is_some() && need & INL != 0; let key = (g.to_vec(), need, tri); if let Some((b, r)) = self.memo.get(&key) { if *b >= bud - 1e-6 { return r.clone() } } self.solves += 1;
        let av = if need & (KEYF | SGF) != 0 { 0 } else if need & INL != 0 { need & !(SIG | INL) } else { need }; /* both lists have to be in the core's own scope, so no argument may hold one of them alone */ let mut r: Res = BTreeMap::new(); let mut nx: Vec<Key> = vec![]; let mut hv: HashMap<Key, f64> = HashMap::new(); let mini = self.mini;
        macro_rules! put { ($o:expr, $f:expr, $c:expr, $t:expr) => {{ let (o, f, c): (Id, u16, C3) = ($o, $f, $c); let hh = match hv.get(&(o, f)) { Some(&z) => z, None => { let z = self.hfree(g, o, need & !f); hv.insert((o, f), z); z } };
            if c.s() + hh <= bud { let e = r.entry((o, f)).or_default(); if !e.iter().any(|y| dom(y.c, c, tri, mini)) { e.retain(|y| !dom(c, y.c, tri, mini)); e.push(Ent { c, t: $t }); if !nx.contains(&(o, f)) { nx.push((o, f)) } } } }} }
        for &i in g { let c = if i == self.hole { C3::default() } else { M }; put!(i, 0, c, var(i)) }
        while !nx.is_empty() {
            let (v, f) = nx.remove(0); let es = r[&(v, f)].clone();
            for b in UNA { if let Some((o, c)) = self.un(b, v) { for e in &es { put!(o, f, e.c + n(4, 1) + nd(b) + c, ap(bi(b), e.t.clone())) } } }
            for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, v) { for e in &es { put!(o, f, e.c + n(16, 2) + c, ap(var(H_ + 100 * i as Id), e.t.clone())) } } }
            let ints: Vec<(i32, C3, T)> = (1..9).map(|i| (i, n(18, 1), Rc::new(Tm::Int(i)))).chain(g.iter().filter_map(|&i| if let I(k) = self.va(i) { Some((*k, M, var(i))) } else { None })).collect();
            for (k, kc, kt) in &ints { if let Some((o, c)) = self.drop(*k, v) { for e in &es { put!(o, f, e.c + n(8, 2) + nd(DROP) + *kc + c, ap(ap(bi(DROP), kt.clone()), e.t.clone())) } } }
            if let P(k, l) = self.va(v).clone() { if let Some((o, c)) = self.drop(k as i32, l) { for e in &es { put!(o, f, e.c + n(6, 1) + nd(DROP) + c, cas(&e.t, bi(DROP))) } } }
            // SOURCE (\ a .. SPINE end): the last value waits for `end`, a function, while the spine proves something with the others (or nothing)
            for e in &es { for q in self.srcs(v, e.c, &e.t, av & !f) { let (named, last) = (&q.args[..q.args.len() - 1], q.args[q.args.len() - 1]); let end = self.ends(last, &ints); if end.is_empty() { continue } let lc = n(4 * named.len() as u32, named.len() as u32); let f = f | q.pre; let left = av & !f;
                for (c, o, t) in &end { put!(*o, f, q.c + lc + *c, q.term(named.iter().rev().fold(t.clone(), |t, _| lam(X_, t)))) }
                let mut sub = left; while sub != 0 { let all: Vec<Id> = named.iter().chain(&q.names).copied().collect(); if all.iter().any(|&a| !matches!(self.va(a), I(_)) && self.rel(a, sub)) {
                    let hmin = end.iter().map(|(c, o, _)| c.s() + self.hfree(g, *o, need & !f & !sub)).fold(1e9, f64::min); let b2 = bud - q.c.s() - lc.s() - hmin; let ga = self.with(g, &all, sub);
                    if b2 > 0.0 && ga.len() <= self.cap { let d = self.search(&ga, sub, b2, tri); for (dc, sp) in d.iter() { for (c, o, t) in &end { put!(*o, f | sub, q.c + lc + *dc + *c, q.term(named.iter().rev().fold(close(sp.clone(), t.clone()), |t, &a| lam(a, t)))) } } } }
                    sub = (sub - 1) & left } } }
            if let Some((a, b)) = self.parts(v) {
                if mini && self.timed { for e in &es { put!(a, f, e.c + n(19, 3) + ITE_C, var(a)); put!(b, f, e.c + n(19, 3) + ITE_C, var(b)) } }
            }
            if mini { if let Some(h) = self.op.clone() { if let Some(o) = self.ocross(&h, v) { for e in &es { put!(o, f, if v == self.hole { h.oshare() } else { e.c + n(4, 1) + h.oshare() }, var(o)) } } }
                for h in self.help.clone() { // a call that goes through this record: its first part starts at something of ours, a later part at the record
                let hole = v == self.hole; for (i, sg) in h.seg.iter().enumerate() { if sg.is_empty() || (i > 0) != hole { continue } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t));
                    if let Some((o, _)) = self.ev(&t, v) { let c = h.share(if hole { M } else { n(16, 2) }); for e in &es { put!(o, f, if hole { c } else { e.c + c }, var(o)) } }
                    if !hole { if let Some((_, b)) = self.parts(v) { if let Some((o, _)) = self.ev(&t, b) { let c = h.share(M); for e in &es { put!(o, f, e.c + n(10, 2) + c, var(o)) } } } } } }
                continue }
            // comparisons, and a list or pair that a test picks from
            let ks: Vec<Key> = r.keys().copied().collect();
            for (w, h) in ks { if f & h != 0 || !r.contains_key(&(w, h)) { continue } for (p, q, fp, fq) in [(v, w, f, h), (w, v, h, f)] { let fk = f | h;
                let o = match (self.va(p), self.va(q)) { (DB(1), DB(0)) => Some((EQD, SIG, true, EQD_C)), (By(1), By(0)) => Some((EQB, SIG, true, EQB_C)), (Num(0), Num(1)) if av & TIME & !fk != 0 => Some((LTI, TIME, false, LTI_C)), (Num(1), Num(0)) if av & TIME & !fk != 0 => Some((LEI, TIME, true, LEI_C)), _ => None };
                if let Some((b, fact, good, c)) = o { let k = self.id(K(fact, good)); let (ps, qs) = (r[&(p, fp)].clone(), r[&(q, fq)].clone()); for y in &ps { for z in &qs { put!(k, fk, y.c + z.c + n(8, 2) + nd(b) + c, ap(ap(bi(b), y.t.clone()), z.t.clone())) } } }
                if self.pick { if let K(TIME, good) = self.va(p).clone() { if fk & TIME == 0 { if let Some((a, b)) = self.parts(q) { let (ps, qs) = (r[&(p, fp)].clone(), r[&(q, fq)].clone()); for y in &ps { for z in &qs { put!(if good { a } else { b }, fk | TIME, y.c + z.c + n(10, 2) + nd(ITE) + ITE_C, cas(&z.t, ap(bi(ITE), y.t.clone()))) } } } } } }
            } }
        }
        let r = Rc::new(r); self.memo.insert(key, (bud, r.clone())); r
    }
    /// the bound with one value in hand, that will be used once at least
    fn hfree(&mut self, g: &[Id], v: Id, need: u16) -> f64 { if self.mini { if need == 0 || !self.rel(v, need) { return 1e9 } let k = (need >> 5).count_ones() as f64; return (if let Leaf(_) = self.va(v) { k - 1.0 } else { k }) * M.s() } match self.va(v) { K(SIG, _) => return self.h(&self.with(g, &[], need & !(SIG | INL)), need & !(SIG | INL)), K(k, _) => { let k = *k; return n(6, 1).s() + self.h(&self.with(g, &[], need & !k), need & !k) } _ => {} } if need == 0 || !self.rel(v, need) { return 1e9 } let g2 = self.with(g, &[v], need); let z = self.h(&g2, need); if g.contains(&v) { z - M.s() } else { z - M.s() } }
    // ---- bindings, tests and the loop ----
    /// All the cheapest ways (bits against run) to prove `need` from these names, as a spine with a hole at the end; cheapest price first.
    fn search(&mut self, g0: &[Id], need0: u16, bud: f64, tri: bool) -> Rc<Vec<(C3, Spine)>> {
        let key = (g0.to_vec(), need0, tri); if let Some((b, r)) = self.dis.get(&key) { if *b >= bud - 1e-6 { return r.clone() } }
        struct Lb { g: Vec<Id>, need: u16, c: C3, l: C3, sp: Spine, dead: bool } // l: spent since the loop was entered
        let mini = self.mini; let mut lb = vec![Lb { g: g0.to_vec(), need: need0, c: C3::default(), l: C3::default(), sp: None, dead: false }]; let mut at: HashMap<(Vec<Id>, u16), Vec<usize>> = HashMap::new(); at.insert((g0.to_vec(), need0), vec![0]);
        let mut hp = BinaryHeap::new(); let z = |f: f64| Reverse((f * 1e4) as i64); hp.push((z(self.h(g0, need0)), 0usize)); let mut out: Vec<(C3, Spine)> = vec![]; let lim = self.miss;
        if let (false, true, Some(o)) = (mini, g0 == [self.root], self.op.clone()) { if let Some((ar, c)) = self.ochain(&o, self.root) { let q = Src { c: C3 { b: c.b - 4, m: c.m - 100, c: c.c - 16000 }, t: None, open: true, nest: vec![], args: ar, names: vec![], pre: 0 }; // the program is `[o F]`: no `\\ c`
            for q in self.deeper(vec![q], &o, need0) { let k = q.args.len() as u32; let c = q.c + n(4 * k, k); let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&[], &all, need0); let hh = self.h(&gb, need0); if gb.len() > self.cap || c.s() + hh > bud { continue } at.entry((gb.clone(), need0)).or_default().push(lb.len()); hp.push((z(c.s() + hh), lb.len())); lb.push(Lb { g: gb, need: need0, c, l: C3::default(), sp: Some(Rc::new(Ln { sp: Sp::Src(q), up: None })), dead: false }) } } }
        while let Some((_, i)) = hp.pop() {
            if lb[i].dead { continue } self.labels += 1; let (g, need, c, l, sp) = (lb[i].g.clone(), lb[i].need, lb[i].c, lb[i].l, lb[i].sp.clone()); if self.labels % 20000 == 0 && !mini { eprintln!("  {} labels, {} solves, {:.0}s", self.labels, self.solves, self.t0.elapsed().as_secs_f64()) }
            if need == 0 { if !out.iter().any(|y| dom(y.0, c, tri, mini)) { out.push((c, sp)) } if mini { break } continue }
            let ex = self.solve(&g, need, bud - c.s()); let inl = need & INL != 0; if self.debug && !mini { println!("label need {need} cost {:?} s {:.1} h {:.1} names {:?}; values {:?}", c, c.s(), self.h(&g, need), g.iter().map(|&i| self.va(i).clone()).collect::<Vec<_>>(), ex.keys().map(|k| self.va(k.0).clone()).collect::<Vec<_>>()) }
            for (&(v, f), es) in ex.iter() { let left = need & !f; let val = self.va(v).clone();
                for e in es { let mut to: Vec<(Vec<Id>, u16, C3, Sp)> = vec![];
                    match val { K(SIG, _) if inl => { let q = l + e.c + MISS; if lim.map_or(true, |(m, u)| q.m <= m && q.c <= u) { let nd = left & !(SIG | INL); to.push((self.with(&g, &[], nd), nd, C3::default(), Sp::Sig(e.t.clone()))) } }
                        K(TIME, good) if left & TIME != 0 => { let nd = left & !TIME; to.push((self.with(&g, &[], nd), nd, n(if good { 11 } else { 6 }, 1), Sp::Test(e.t.clone(), good))) }
                        Leaf(k) if left & (32 << k) != 0 => { let nd = left & !(32 << k); to.push((self.with(&g, &[], nd), nd, C3::default(), Sp::Nop)) }
                        KL if left & KEYF != 0 => { let nd = left & !KEYF; to.push((self.with(&g, &[], nd), nd, extra(e.c, self.mul[0]), Sp::Give(e.t.clone(), 0))) }
                        SL if left & SGF != 0 => { let nd = left & !SGF; to.push((self.with(&g, &[], nd), nd, extra(e.c, self.mul[1]), Sp::Give(e.t.clone(), 1))) }
                        SL if left & SIG != 0 && !inl => { let nd = left | INL; let el = self.elem; to.push((self.with(&g, &[el], nd), nd, KNOT, Sp::Loop(e.t.clone(), el))) } _ => {} }
                    let test = matches!(val, K(..)); if !test { for q in self.srcs(v, C3::default(), &e.t, left) { let nd = left & !q.pre; let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&g, &all, nd); let k = q.args.len() as u32; if q.pre != 0 || gb.iter().any(|i| !g.contains(i)) { to.push((gb, nd, q.c + n(4 * k, k), Sp::Src(q))) } } }
                    if !test && !g.contains(&v) && self.rel(v, left) { to.push((self.with(&g, &[v], left), left, n(8, 2), Sp::Let(e.t.clone(), v))) }
                    for (gb, nd, k, s) in to { if gb.len() > self.cap { continue } let cc = c + e.c + k; let hh = self.h(&gb, nd); if cc.s() + hh > bud { continue } let ll = if nd & INL == 0 || !inl { C3::default() } else { l + e.c + k };
                        let r = at.entry((gb.clone(), nd)).or_default(); if r.iter().any(|&j| dom(lb[j].c, cc, tri, mini) && (lim.is_none() || lb[j].l.m <= ll.m && lb[j].l.c <= ll.c)) { continue }
                        r.retain(|&j| { let kill = dom(cc, lb[j].c, tri, mini) && (lim.is_none() || ll.m <= lb[j].l.m && ll.c <= lb[j].l.c); if kill { lb[j].dead = true } !kill });
                        r.push(lb.len()); hp.push((z(cc.s() + hh), lb.len())); lb.push(Lb { g: gb, need: nd, c: cc, l: ll, sp: Some(Rc::new(Ln { sp: s, up: sp.clone() })), dead: false }) }
                } }
        }
        out.sort_by(|a, b| a.0.s().total_cmp(&b.0.s())); let r = Rc::new(out); self.dis.insert(key, (bud, r.clone())); r
    }
}
/// the whole program from its spine and what's defined first
fn whole(w: &W, ctx: Id, sp: &Spine) -> T { let mut first = sp.clone(); while let Some(l) = &first { if l.up.is_none() { break } first = l.up.clone() } let t = close(sp.clone(), Rc::new(Tm::Unit)); let bare = matches!(&first, Some(l) if matches!(&l.sp, Sp::Src(q) if q.t.is_none()));
    let mut t = if bare { t } else { lam(ctx, t) }; for (i, h) in w.help.iter().enumerate() { t = ap(lam(H_ + 100 * i as Id, t), lam(HP, h.t.clone())) } if let Some(h) = &w.op { t = ap(lam(O_, t), h.oterm()) } t }
/// what an expression costs more when it runs mul/3 times (the rest of a third is dropped: at most 1 mem, 1 cpu)
fn extra(c: C3, mul: u32) -> C3 { C3 { b: 0, m: c.m * (mul - 3) / 3, c: c.c * (mul - 3) / 3 } }
fn dom(a: C3, b: C3, tri: bool, mini: bool) -> bool { if mini { a.s() <= b.s() + 1e-7 } else if tri { a.b <= b.b && a.m <= b.m && a.c <= b.c } else { a.b <= b.b && a.run() <= b.run() + 1e-7 } }
fn show(t: &T) -> String { match &**t { Tm::Var(i) => format!("x{i}"), Tm::Lam(i, b) => format!("(\\ x{i} {})", show(b)), Tm::App(f, x) => format!("[{} {}]", show(f), show(x)), Tm::Case(s, b) => format!("(case {}{})", show(s), b.iter().map(|x| " ".to_string() + &show(x)).collect::<String>()), Tm::Bi(b) => format!("#{}", NAME[*b as usize]), Tm::Int(i) => i.to_string(), Tm::Unit => "unit".into(), Tm::Err => "error".into() } }
fn price(c: C3) -> f64 { 44.0 * (((c.b + 1) as f64 / 8.0).ceil() + 2.0) + c.run() }
fn context(w: &mut W, timed: bool) -> Id {
    // the context: Constr 0 [tx, redeemer, Constr 1 [reference, Constr 0 [datum]]]
    let mut k = 0u16; let mut at = |w: &mut W| { k += 1; w.id(Atom(k)) }; let mut tx: Vec<Id> = (0..16).map(|_| at(w)).collect(); tx[8] = w.id(DS); let own = w.id(DB(0)); w.elem = w.id(DB(1));
    let datum = if timed { let s = w.id(DI(0)); let bound = w.id(C(1, vec![s])); let q = at(w); let low = w.id(C(0, vec![bound, q])); let q = at(w); tx[7] = w.id(C(0, vec![low, q])); let o = w.id(DI(1)); w.id(C(0, vec![own, o])) } else { own };
    let t = w.id(C(0, tx)); let red = at(w); let re = at(w); let some = w.id(C(0, vec![datum])); let info = w.id(C(1, vec![re, some])); let ctx = w.id(C(0, vec![t, red, info])); w.root = ctx; ctx
}
/// the openings of two-of-three: Constr 0 [tx, redeemer, Constr 1 [reference, Constr 0 [keys]]]
fn context2(w: &mut W) -> Id { let mut k = 0u16; let mut at = |w: &mut W| { k += 1; w.id(Atom(k)) }; let mut tx: Vec<Id> = (0..16).map(|_| at(w)).collect(); tx[8] = w.id(DS); let keys = w.id(DKS);
    let t = w.id(C(0, tx)); let red = at(w); let re = at(w); let some = w.id(C(0, vec![keys])); let info = w.id(C(1, vec![re, some])); let ctx = w.id(C(0, vec![t, red, info])); w.root = ctx; ctx }
/// two-of-three --vk K --vs S --under L: every cheapest way to have both lists where the core wants them, up to 5.5 x bits + run = L. Lines `P bits mem cpu price-of-this-part program`
fn two(a: &[String]) { let val = |k: &str, d: f64| a.iter().position(|x| x == k).map_or(d, |i| a[i + 1].parse().unwrap()); let (cap, len, op, under) = (val("--cap", 5.0) as usize, val("--bodies", 0.0) as usize, val("--openers", 0.0) as usize, val("--under", 3000.0));
    let useful = |c: &Vec<St>, op: bool| -> bool { let mut w = W::new(cap); let ctx = context2(&mut w); let mut seen = vec![ctx]; let mut i = 0; while i < seen.len() { let v = seen[i]; i += 1; let mut add = vec![]; for b in UNA { if let Some((o, _)) = w.un(b, v) { add.push(o) } } if let C(_, f) = w.va(v).clone() { add.extend(f) } for o in add { if w.lv[o as usize] != 0 && !seen.contains(&o) { seen.push(o) } } }
        let h = Help::new(c); seen.iter().filter(|&&v| w.ev(&h.t, v).map_or(false, |(o, _)| w.lv[o as usize] != 0 && (!op || w.parts(o).is_some()))).count() > 1 };
    let vs: Vec<Vec<Vec<St>>> = if len == 0 { vec![vec![]] } else { chains(len).into_iter().filter(|c| useful(c, false)).map(|c| vec![c]).collect() };
    let os: Vec<Option<Vec<St>>> = if op == 0 { vec![None] } else { chains(op).into_iter().filter(|c| !matches!(c.last(), Some(U(UNB | UNI | UNL | HD) | CU(HD))) && useful(c, true)).map(Some).collect() };
    let mut all: Vec<(C3, String)> = vec![]; let mut n_ = 0; for st in &vs { for ot in &os { n_ += 1; let mut w = W::new(cap); w.mul = [val("--vk", 3.0) as u32, val("--vs", 3.0) as u32]; w.loose = val("--loose", 0.0); let ctx = context2(&mut w); let mut base = n(28, 3) + x(100, 100);
        for c in st { let h = Help::new(c); base = base + h.def(); w.help.push(h) } if let Some(c) = ot { let h = Help::new(c); base = base + h.odef(); w.op = Some(h) }
        for (c, s) in w.search(&[ctx], KEYF | SGF, under - base.s(), false).iter() { let c = *c + base; if all.iter().any(|y| dom(y.0, c, false, false)) { continue } all.retain(|y| !dom(c, y.0, false, false)); all.push((c, show(&whole(&w, ctx, s)))) } } }
    all.sort_by_key(|x| x.0.b); println!("{n_} sets of helpers"); for (c, s) in all { println!("P {} {} {} {:.2} {}", c.b, c.m, c.c, c.s(), s) } }
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect(); if a[0] == "two-of-three" { return two(&a) } let val = |k: &str| a.iter().position(|x| x == k).map(|i| a[i + 1].clone()); let get = |k: &str, d: f64| val(k).map_or(d, |x| x.parse().unwrap()); let has = |k: &str| a.iter().any(|x| x == k);
    let beat = get("--beat", 0.0); let timed = a[0] == "time-lock"; let cap = get("--cap", 5.0) as usize; let set = |w: &mut W| { w.timed = timed; w.pick = !has("--nopick"); w.loose = get("--loose", 0.0); w.debug = has("--debug"); w.miss = val("--miss").map(|x| { let (m, c) = x.split_once(',').unwrap(); (m.parse().unwrap(), c.parse().unwrap()) }) };
    if let Some(len) = val("--bodies") { // every chain up to this long as a helper, that works on two values at least; --part I/N does one part
        let (part, of) = val("--part").map_or((0, 1), |x| { let (a, b) = x.split_once('/').unwrap(); (a.parse().unwrap(), b.parse().unwrap()) }); let mut top: Vec<(f64, u32, String, String)> = vec![]; let (mut made, mut tried) = (0usize, 0usize); let need = if timed { SIG | TIME } else { SIG }; let mut beat = beat; let t0 = std::time::Instant::now();
        let len: usize = len.parse().unwrap(); let useful = |c: &Vec<St>, op: bool| -> bool { let mut w = W::new(cap); let ctx = context(&mut w, timed); let mut seen = vec![ctx]; let mut i = 0; while i < seen.len() { let v = seen[i]; i += 1; let mut add = vec![]; for b in UNA { if let Some((o, _)) = w.un(b, v) { add.push(o) } } if let C(_, f) = w.va(v).clone() { add.extend(f) } for o in add { if w.lv[o as usize] != 0 && !seen.contains(&o) { seen.push(o) } } }
            let h = Help::new(c); seen.iter().filter(|&&v| w.ev(&h.t, v).map_or(false, |(o, _)| w.lv[o as usize] != 0 && (!op || w.parts(o).is_some()))).count() > 1 };
        let one: Vec<Vec<St>> = if len == 0 { vec![] } else { chains(len).into_iter().filter(|c| useful(c, false)).collect() }; let vs: Vec<Vec<Vec<St>>> = if len == 0 { vec![vec![]] } else if has("--two") { (0..one.len()).flat_map(|i| (0..i).map(move |j| (i, j))).map(|(i, j)| vec![one[i].clone(), one[j].clone()]).collect() } else { one.into_iter().map(|c| vec![c]).collect() };
        // openers: one record's own chain, from unConstrData to something `case` can hand on
        let os: Vec<Option<Vec<St>>> = if let Some(k) = val("--openers") { chains(k.parse().unwrap()).into_iter().filter(|c| (has("--cross") || c[0] == U(UNC) && !c[1..].contains(&U(UNC))) && !matches!(c.last(), Some(U(UNB | UNI | UNL | HD) | CU(HD))) && useful(c, true)).map(Some).collect() } else { vec![None] };
        for st in vs { made += 1; if made % of != part { continue } for ot in &os { let mut w = W::new(cap); set(&mut w); let ctx = context(&mut w, timed);
            let mut base = n(28 + 10, 3 + 1) + x(100, 100); for c in &st { let h = Help::new(c); base = base + h.def(); w.help.push(h) } if let Some(c) = ot { let h = Help::new(c); base = base + h.odef(); w.op = Some(h) }
            tried += 1; let bud = beat - 93.5 - base.s(); let r = w.search(&[ctx], need, bud, false);
            for (c, s) in r.iter() { let p = price(*c + base); if p <= beat { top.push((p, c.b + base.b, format!("{:?} {:?}", w.help.iter().map(|h| &h.st).collect::<Vec<_>>(), w.op.as_ref().map(|h| &h.st)), show(&whole(&w, ctx, s)))) } } if has("--tight") { if let Some(b) = top.iter().map(|x| x.0).reduce(f64::min) { beat = beat.min(b) } } } }
        top.sort_by(|a, b| a.0.total_cmp(&b.0)); println!("{made} sets of value helpers, {tried} sets with openers tried in this part, {:.1}s", t0.elapsed().as_secs_f64()); if top.is_empty() { println!("NOTHING at or under {beat} with these helpers") } for (p, b, h, s) in top.iter().take(get("--show", 5.0) as usize) { println!("{p:.2} {b} bits, helper {h}: {s}") } return
    }
    let mut w = W::new(cap); set(&mut w); let ctx = context(&mut w, timed);
    let need = if timed { SIG | TIME } else { SIG }; let base = n(28 + 10, 3 + 1) + x(100, 100); let bud = beat - 88.0 - 5.5 - base.s(); // price is at least 44 x (bits + 1) / 8 + 88 + run
    let h0 = w.h(&[ctx], need); println!("bound for the whole program: {:.2} (looking under {beat})", h0 + 93.5 + base.s()); let r = w.search(&[ctx], need, bud, false);
    println!("{} labels, {} scopes solved, {} values, {:.1}s", w.labels, w.memo.len(), w.v.len(), w.t0.elapsed().as_secs_f64()); let mut o: Vec<(f64, C3, Spine)> = r.iter().map(|(c, s)| (price(*c + base), *c + base, s.clone())).filter(|x| x.0 <= beat).collect(); o.sort_by(|a, b| a.0.total_cmp(&b.0));
    if o.is_empty() { println!("NOTHING at or under {beat} ({} dearer ones only)", r.len()); for (c, s) in r.iter().take(2) { println!("   dearer: {:.2} {:?} {}", price(*c + base), *c + base, show(&whole(&w, ctx, s))) } } for (p, c, s) in o.iter().take(get("--show", 5.0) as usize) { println!("{p:.2} {} bits, run {:.2}, {} mem, {} cpu: {}", c.b, c.run(), c.m, c.c, show(&whole(&w, ctx, s))) }
}
