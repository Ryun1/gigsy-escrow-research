//! loopdp2: loopdp with --left (a leftover [] joins the two tests) and --pair (the pick on a record's tag and fields), by p1-amount.
//! loopdp for the shop and the swap: whole programs from nothing. Made by ../build.py from ../../synth/loopdp; see ../memo.md.
//! loopdp shop|swap --beat X [--cap 6] [--show 5] [--loose L] [--bodies LEN] [--openers LEN] [--cross] [--two] [--part I/N]
//! All costs are sums over the two scored transactions; run() halves them. A miss in the shop's second one happens at whichever test on an output comes first,
//! so everything a round does up to the end of that test runs 3 times in all, the rest twice (swap: no miss, all twice).
//! The two tests on an output are one bool, `(case T1 false T2)`, and a miss is `[(case r s) s]`; the loop is `[(\ g [(case L g) g]) F]`, F getting element, rest, itself.
use std::{collections::{HashMap, BinaryHeap, BTreeMap}, rc::Rc, cmp::Reverse};
type Id = u32;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
enum Val { C(u8, Vec<Id>), DA(u8), DB(u8), DI, DS, SL, DM, SM, DV, XU, By(u8), Num, Coin, Atom(u16), L(Vec<Id>), P(u8, Id), I(i32), K(u32, bool), Leaf(u8) }
// DA: an address (0 the datum's, 1 the output's). DB, By: policy, name. DI, Num: the amount asked. DS, SL: the outputs. DM, SM: the redeemers. DV, XU: the output's value. Coin: how much it pays
use Val::*;
#[derive(Debug)]
enum Tm { Var(Id), Lam(Id, T), App(T, T), Case(T, Vec<T>), Bi(u8), Int(i32), Unit, Err, Emp, Fal }
type T = Rc<Tm>;
#[derive(Clone, Copy, PartialEq, Debug, Default)] struct C3 { b: u32, m: u32, c: u32 }
impl C3 { fn run(self) -> f64 { (self.m as f64 * 0.0577 + self.c as f64 * 0.0000721) / 2.0 } fn rate(self, k: u32) -> C3 { C3 { b: self.b, m: self.m / 2 * k, c: self.c / 2 * k } } fn s(self) -> f64 { 5.5 * self.b as f64 + self.run() } }
impl std::ops::Add for C3 { type Output = C3; fn add(self, o: C3) -> C3 { C3 { b: self.b + o.b, m: self.m + o.m, c: self.c + o.c } } }
const fn n(b: u32, steps: u32) -> C3 { C3 { b, m: 200 * steps, c: 32000 * steps } }
const fn x(m: u32, c: u32) -> C3 { C3 { b: 0, m: 2 * m, c: 2 * c } }
const HD: u8 = 0; const TL: u8 = 1; const DROP: u8 = 2; const UNC: u8 = 3; const UNB: u8 = 4; const UNI: u8 = 5; const UNL: u8 = 6; const SND: u8 = 7; const EQD: u8 = 8; const EQB: u8 = 9; const LTI: u8 = 10; const LEI: u8 = 11; const ITE: u8 = 12; const UNM: u8 = 13; const UNV: u8 = 14; const LEQ: u8 = 11; const COIN: u8 = 15; const CHL: u8 = 16;
const NAME: [&str; 17] = ["headList", "tailList", "dropList", "unConstrData", "unBData", "unIData", "unListData", "sndPair", "equalsData", "equalsByteString", "lessThanInteger", "lessThanEqualsInteger", "ifThenElse", "unMapData", "unValueData", "lookupCoin", "chooseList"];
const FO: [u32; 17] = [1, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 2];
const UNA: [u8; 9] = [HD, TL, UNC, UNB, UNI, UNL, SND, UNM, UNV];
fn nd(b: u8) -> C3 { n(11 + 4 * FO[b as usize], 1 + FO[b as usize]) }
// facts to prove: an output has the address, it pays enough, one redeemer. INL: in the loop, no test on the output done; IN2: one of the two done, inside the bool
const ADDR: u32 = 1; const PAY: u32 = 2; const ONE: u32 = 4; const INL: u32 = 8; const IN2: u32 = 16; const LOOP: u32 = ADDR | PAY; const INN: u32 = INL | IN2;
// what a value contains
const A0: u32 = 1; const A1: u32 = 2; const PR: u32 = 4; const PN: u32 = 8; const OUTS: u32 = 16; const REDS: u32 = 1 << 20; const XV: u32 = 1 << 21;
const LEQ_C: C3 = x(1, 43837); const EQD_C: C3 = x(1, 1880192); const CHL_C: C3 = x(32, 132994); // two addresses with a stake key: 36 words
const M: C3 = n(12, 1);
fn leaves(need: u32) -> u32 { (need & !31) | if need & ADDR != 0 { A0 | if need & INN != 0 { A1 } else { OUTS } } else { 0 } | if need & PAY != 0 { PR | PN | if need & INN != 0 { XV } else { OUTS } } else { 0 } | if need & ONE != 0 { REDS } else { 0 } }
fn bi(b: u8) -> T { Rc::new(Tm::Bi(b)) } fn ap(f: T, x: T) -> T { Rc::new(Tm::App(f, x)) } fn lam(i: Id, b: T) -> T { Rc::new(Tm::Lam(i, b)) } fn var(i: Id) -> T { Rc::new(Tm::Var(i)) } fn cas(s: &T, b: T) -> T { Rc::new(Tm::Case(s.clone(), vec![b])) }
const S_: Id = 7001; const R_: Id = 7002; const G_: Id = 7003; const H_: Id = 7004; const HP: Id = 7005; const X_: Id = 8000;
/// where several values come from at once: `(case t F)` or `[o F t]`, or the program itself being `[o F]`; then more `[o ..]` round F (`nest`), each opening the first value (or naming that one and opening the second), with the rest waiting
#[derive(Clone)] struct Src { c: C3, t: Option<T>, open: bool, nest: Vec<Option<Id>>, args: Vec<Id>, names: Vec<Id>, pre: u32 }
impl Src { fn term(&self, mut f: T) -> T { let o = |f: T| ap(var(O_), f); for x in self.nest.iter().rev() { f = o(f); if let Some(i) = x { f = lam(*i, f) } } match (&self.t, self.open) { (Some(t), false) => cas(t, f), (Some(t), true) => ap(o(f), t.clone()), (None, true) => o(f), _ => f } } }
const O_: Id = 7006; const K_: Id = 7007;
#[derive(Clone)] enum Sp { Src(Src), Let(T, Id), Test(T, bool), Loop(T, Src, bool), One(T, bool), Lef(T, bool, Id), Two(T), Nop }
struct Ln { sp: Sp, up: Option<Rc<Ln>> }
type Spine = Option<Rc<Ln>>;
fn close(mut s: Spine, end: T) -> T { let mut t = end; let mut hit = None; while let Some(l) = s { t = match &l.sp { Sp::Nop => t, Sp::Src(q) => q.term(q.args.iter().rev().fold(t, |t, &a| lam(a, t))), Sp::Let(e, v) => ap(lam(*v, t), e.clone()), Sp::Test(e, true) => Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Err), t])), Sp::Test(e, false) => cas(e, t),
    // the second test ends the bool: what a hit does goes outside it
    Sp::Two(e) => { hit = Some(t); e.clone() } Sp::One(e, true) => Rc::new(Tm::Case(Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Fal), t])), vec![ap(var(S_), var(S_)), lam(X_, hit.take().unwrap())])),
    Sp::One(e, false) => Rc::new(Tm::Case(Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Fal), t])), vec![ap(cas(&var(R_), var(S_)), var(S_)), hit.take().unwrap()])),
    Sp::Lef(e, fa, nil) => { let j = Rc::new(Tm::Case(e.clone(), vec![var(*nil), t])); let h = hit.take().unwrap(); Rc::new(Tm::Case(j, if *fa { vec![lam(X_, h), ap(var(S_), var(S_))] } else { vec![h, ap(cas(&var(R_), var(S_)), var(S_))] })) }
    Sp::Loop(l, q, true) => ap(lam(S_, ap(ap(var(S_), var(S_)), l.clone())), lam(S_, lam(G_, cas(&var(G_), q.term(q.args[..q.args.len() - 1].iter().rev().fold(t, |t, &a| lam(a, t))))))),
    Sp::Loop(l, q, false) => ap(lam(G_, ap(cas(l, var(G_)), var(G_))), q.term(q.args.iter().rev().fold(t, |t, &a| lam(a, t)))) }; s = l.up.clone() } t }
#[derive(Clone)] struct Ent { c: C3, t: T }
type Key = (Id, u32);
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
        if k < 2 { q(U(UNC), 2); q(U(UNB), 5); q(U(UNI), 5); q(U(UNL), 5) } if k == 0 || k == 2 { q(U(SND), 3); q(CD, 3) } if k == 0 || k == 3 { q(U(HD), 1); q(U(TL), 3); for i in 1..10 { q(DK(i), 3) } } if k == 0 || k == 2 || k == 3 { q(CU(HD), 1); q(CU(TL), 3); for i in 1..10 { q(CK(i), 3) } } }
        o.extend(nx.iter().map(|x| x.0.clone())); lv = nx } o
}
struct W { v: Vec<Val>, ix: HashMap<Val, Id>, lv: Vec<u32>, memo: HashMap<(Vec<Id>, u32, bool), (f64, Rc<Res>)>, dis: HashMap<(Vec<Id>, u32, bool), (f64, Rc<Vec<(C3, Spine)>>)>, cap: usize, mini: bool, swap: bool, forma: bool, left: bool, pair: bool, hole: Id, elem: Id, rs: (Id, Id), root: Id, unit: f64, tries: u32,
    hh: HashMap<(Vec<Id>, u32), f64>, small: HashMap<(u8, usize, Vec<usize>, Vec<u8>, bool, u32), f64>, sub: u32, loose: f64, help: Vec<Help>, op: Option<Help>, hc: HashMap<(usize, Id), Option<(Id, C3)>>, debug: bool, labels: usize, solves: usize, t0: std::time::Instant }
impl W {
    fn new(cap: usize) -> W { W { v: vec![], ix: HashMap::new(), lv: vec![], memo: HashMap::new(), dis: HashMap::new(), cap, mini: false, swap: false, forma: false, left: false, pair: false, hole: Id::MAX, elem: Id::MAX, rs: (Id::MAX, Id::MAX), root: Id::MAX, unit: M.s(), tries: 2, hh: HashMap::new(), small: HashMap::new(), sub: 0, loose: 0.0, help: vec![], op: None, hc: HashMap::new(), debug: false, labels: 0, solves: 0, t0: std::time::Instant::now() } }
    fn id(&mut self, v: Val) -> Id { if let Some(&i) = self.ix.get(&v) { return i } let l = match &v { C(_, f) | L(f) => f.iter().map(|&i| self.lv[i as usize]).fold(0, |a, b| a | b), P(_, l) => self.lv[*l as usize], DA(k) => if *k == 0 { A0 } else { A1 }, DB(_) | By(_) => PN, DI | Num => PR, DS | SL => OUTS, DM | SM => REDS, DV | XU | Coin => XV, Leaf(k) => 32 << k, _ => 0 };
        let i = self.v.len() as Id; self.v.push(v.clone()); self.ix.insert(v, i); self.lv.push(l); i }
    fn va(&self, i: Id) -> &Val { &self.v[i as usize] }
    fn un(&mut self, b: u8, a: Id) -> Option<(Id, C3)> {
        let v = self.va(a).clone(); Some(match (b, v) { (HD, L(l)) if !l.is_empty() => (l[0], x(32, 83150)), (TL, L(l)) if !l.is_empty() => (self.id(L(l[1..].to_vec())), x(32, 81663)), (UNC, C(t, f)) if !self.mini || a == self.hole => { let l = self.id(L(f)); (self.id(P(t, l)), x(32, 24588)) }
            (UNB, DB(k)) => (self.id(By(k)), x(32, 20142)), (UNI, DI) => (self.id(Num), x(32, 20744)), (UNM, DM) => (self.id(SM), x(32, 24623)), (UNV, DV) => (self.id(XU), if self.swap { C3 { b: 0, m: 244, c: 2112776 } } else { x(56, 480690) }), (UNL, DS) => (self.id(SL), x(32, 25933)), (SND, P(_, l)) => (l, x(32, 141992)), _ => return None }) }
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
    fn rel(&self, i: Id, need: u32) -> bool { if i == self.rs.0 || i == self.rs.1 { return false } if let I(k) = self.va(i) { return *k > 0 && leaves(need) != 0 } self.lv[i as usize] & leaves(need) != 0 }
    fn with(&self, g: &[Id], add: &[Id], need: u32) -> Vec<Id> { let mut o: Vec<Id> = g.iter().chain(add).copied().filter(|&i| i == self.hole || self.rel(i, need)).collect(); o.sort(); o.dedup(); o }
    /// everything that hands over several values at once, starting from v
    fn srcs(&mut self, v: Id, e: C3, t: &T, need: u32) -> Vec<Src> {
        let mut o = vec![]; if let Some((a, b)) = self.parts(v) { o.push(Src { c: e + n(6, 1), t: Some(t.clone()), open: false, nest: vec![], args: vec![a, b], names: vec![], pre: 0 }) } let Some(h) = self.op.clone() else { return o };
        if let Some((ar, c)) = self.ochain(&h, v) { o.push(Src { c: e + c + if self.mini { n(0, 0) } else { n(4, 1) }, t: Some(t.clone()), open: true, nest: vec![], args: ar, names: vec![], pre: 0 }) }
        self.deeper(o, &h, need)
    }
    /// `[o F]` given v: what F gets, and what it all costs. In a record's own small problem only the part of the chain that lies in the record
    fn ochain(&mut self, h: &Help, v: Id) -> Option<(Vec<Id>, C3)> {
        let (r, c) = if self.mini { let sg = h.seg.last().unwrap().clone(); if (h.seg.iter().filter(|s| !s.is_empty()).count() > 1 || matches!(sg[0], U(UNC))) != (v == self.hole) { return None } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); (self.ev(&t, v)?.0, h.oshare()) } else { let (r, c) = self.ev(&h.t, v)?; (r, c + n(16, 5)) };
        let (a, b) = self.parts(r)?; Some((vec![a, b], c)) }
    /// for the bound: a chain through several records, and what its part in this one leads to
    fn ocross(&mut self, h: &Help, v: Id) -> Option<Id> { let last = h.seg.len() - 1; for (i, sg) in h.seg.iter().enumerate() { if i == last || sg.is_empty() || (i > 0) != (v == self.hole) { continue } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); if let Some((o, _)) = self.ev(&t, v) { if let Leaf(k) = self.va(o) { if self.sub >> *k & 1 == 1 { return Some(o) } } } } None }
    fn deeper(&mut self, mut o: Vec<Src>, h: &Help, need: u32) -> Vec<Src> { let mut i = 0; while i < o.len() { let q = o[i].clone(); i += 1; if q.nest.len() == 3 || q.args.is_empty() { continue }
            // in a record's own small problem the field that's opened next counts as used, and the rest of the arguments still arrive
            if self.mini { if q.pre != 0 { continue } if let Leaf(k) = self.va(q.args[0]) { let bit = 32 << *k; if need & bit != 0 && self.sub >> *k & 1 == 1 { o.push(Src { pre: bit, args: q.args[1..].to_vec(), ..q.clone() }) } }
                if q.args.len() > 1 { if let Some(l) = self.ocross(h, q.args[1]) { if let Leaf(k) = self.va(l) { let bit = 32 << *k; if need & bit != 0 { let mut ar = q.args.clone(); ar.remove(1); o.push(Src { c: q.c + h.oshare(), pre: bit, args: ar, ..q.clone() }) } } } if let Some((ar, c)) = self.ochain(h, q.args[1]) { let mut names = q.names.clone(); names.push(q.args[0]); let mut nest = q.nest.clone(); nest.push(Some(q.args[0])); let mut ar = ar; ar.extend(&q.args[2..]); o.push(Src { c: q.c + c + n(4, 1), nest, args: ar, names, ..q.clone() }) } } continue }
            for skip in 0..2 { if skip < q.args.len() { if let Some((mut ar, c)) = self.ochain(h, q.args[skip]) { ar.extend(&q.args[skip + 1..]); let mut nest = q.nest.clone(); let mut names = q.names.clone(); if skip == 1 { names.push(q.args[0]); nest.push(Some(q.args[0])) } else { nest.push(None) } o.push(Src { c: q.c + c + n(4 * skip as u32, skip as u32), nest, args: ar, names, ..q.clone() }) } } } } o }
    fn ends(&mut self, b: Id, ints: &[(i32, C3, T)]) -> Vec<(C3, Id, T)> { let mut end = vec![]; for k in UNA { if let Some((o, c)) = self.un(k, b) { end.push((nd(k) + c, o, bi(k))) } } for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, b) { end.push((M + c, o, var(H_ + 100 * i as Id))) } } for (k, kc, kt) in ints { if let Some((o, c)) = self.drop(*k, b) { end.push((n(4, 1) + nd(DROP) + *kc + c, o, ap(bi(DROP), kt.clone()))) } } end }
    // ---- the bound ----
    /// The least that must still be spent from these names to prove `need`, as 5.5 x bits + run. Nodes are charged to the record they open; each record's own least is a small search of its own.
    fn h(&mut self, g: &[Id], need: u32) -> f64 {
        if self.mini { return (need >> 5).count_ones() as f64 * self.unit } if need & 31 == 0 { return 0.0 } let k = (g.to_vec(), need); if let Some(&r) = self.hh.get(&k) { return r }
        let conv = |w: &W, b: u8, k: u32| -> f64 { let a = (n(15, 2) + x(32, k)).s(); w.help.iter().fold(a, |a, h| if h.st.last() == Some(&U(b)) { a.min(h.share(M).s()) } else { a }) }; let has = |w: &W, v: Val| w.ix.get(&v).map_or(false, |i| g.contains(i));
        let mut fixed = 0.0; let mut want: Vec<Id> = vec![]; let m = M.s(); let inl = need & INN != 0;
        let eq = n(19, 3) + EQD_C; let look = if self.swap { n(23, 4) + x(1, 248283) } else { n(66, 6) + x(1, 238839) }; let unv = n(15, 2) + if self.swap { C3 { b: 0, m: 244, c: 2112776 } } else { x(56, 480690) };
        if need & LOOP != 0 && !inl { let t = self.tries; fixed += (n(103, 1) + n(0, 6) + n(0, 2) + n(0, 1).rate(t) + n(0, 6).rate(t - 2)).s(); if has(self, SL) { fixed += m } else { fixed += conv(self, UNL, 25933); let d = self.id(DS); want.push(d) } fixed += self.rec(0, 4, &[0, 1], &[], true, 0) }
        if need & LOOP != 0 && need & IN2 == 0 { let t = self.tries; fixed += (n(18, 0) + n(0, 1).rate(t)).s() + eq.run().min(unv.run() + look.run()) * (t - 2) as f64 / 2.0 }
        if need & ADDR != 0 { fixed += eq.s(); let d = self.id(DA(0)); want.push(d); if inl { let d = self.id(DA(1)); want.push(d) } }
        if need & PAY != 0 { fixed += (n(19, 3) + LEQ_C).s(); if has(self, Num) { fixed += m } else { fixed += conv(self, UNI, 20744); let d = self.id(DI); want.push(d) }
            if has(self, Coin) { fixed += m } else { fixed += look.s(); if has(self, XU) { fixed += m } else { fixed += unv.s(); if inl { let d = self.id(DV); want.push(d) } } if self.swap { for k in 0..2 { if has(self, By(k)) { fixed += m } else { fixed += conv(self, UNB, 20142); let d = self.id(DB(k)); want.push(d) } } } } }
        // one redeemer: a pick in place of the head that would have been taken there (from what an opener hands on, or from a list), which the record's own problem already pays for
        if need & ONE != 0 { fixed += if self.op.is_some() { (n(9, 2) + CHL_C).s() } else { (n(16, 3) + CHL_C).s() - x(32, 83150).s() }; if has(self, SM) { fixed += m } else { fixed += conv(self, UNM, 24623); let d = self.id(DM); want.push(d) } }
        let use_ = want;
        let r = (fixed + self.open(g, use_)).max(0.0) - self.loose; self.hh.insert(k, r); r
    }
    /// records whose child is wanted: each is opened, deepest first
    fn open(&mut self, g: &[Id], want: Vec<Id>) -> f64 {
        let mut c = 0.0; let mut w = vec![]; for i in want { if g.contains(&i) { c += M.s() } else { w.push(i) } } w.sort(); w.dedup(); if w.is_empty() || w.contains(&self.root) && w.len() == 1 || w.contains(&self.elem) { return c + if w.is_empty() { 0.0 } else { 1e6 } }
        // the deepest record: one that contains no other record with a wanted child
        let recs: Vec<Id> = (0..self.v.len() as Id).filter(|&r| matches!(self.va(r), C(..)) && if let C(_, f) = self.va(r) { f.iter().any(|x| w.contains(x)) } else { false }).collect();
        if recs.is_empty() { return 1e6 } let r = *recs.iter().find(|&&r| !recs.iter().any(|&q| q != r && self.inside(q, r))).unwrap(); let C(tag, f) = self.va(r).clone() else { unreachable!() };
        let u: Vec<usize> = (0..f.len()).filter(|&i| w.contains(&f[i])).collect(); let rest: Vec<Id> = w.iter().copied().filter(|x| !f.contains(x)).collect();
        let mut s: Vec<u8> = vec![]; for &i in g { match self.va(i) { P(t, l) if *t == tag && *self.va(*l) == L(f.clone()) => s.push(100), L(l) if !l.is_empty() && f.ends_with(l) => s.push((f.len() - l.len()) as u8), I(k) => s.push(200 + *k as u8), _ => {} } } s.sort();
        let sub = u.iter().enumerate().fold(0u32, |a, (j, &i)| if matches!(self.va(f[i]), C(..)) { a | 1 << j } else { a }); let mut best = 1e6f64; if s.iter().any(|&x| x < 200) { let a = self.rec(tag, f.len(), &u, &s, false, sub); if a < 1e5 { best = a + self.open(g, rest.clone()) } }
        let a = self.rec(tag, f.len(), &u, &s, true, sub); if a < best { let mut rest = rest; rest.push(r); best = best.min(a + self.open(g, rest)) } c + best
    }
    fn inside(&self, a: Id, b: Id) -> bool { if a == b { return true } if let C(_, f) = self.va(b) { f.iter().any(|&x| self.inside(a, x)) } else { false } }
    /// one record alone: the least to get one use of each wanted field, from these parts of it (and the record itself, whose mention is free)
    fn rec(&mut self, tag: u8, len: usize, u: &[usize], s: &[u8], hole: bool, sub: u32) -> f64 {
        let k = (tag, len, u.to_vec(), s.to_vec(), hole, sub); if let Some(&r) = self.small.get(&k) { return r }
        let mut w = W::new(5); w.mini = true; w.swap = self.swap; w.sub = sub; w.help = self.help.clone(); w.op = self.op.clone();
        // the least one use of a field can cost: a name, or, when something swallows it, `case` on what holds it or that call's share
        if w.op.is_some() || w.help.iter().any(|h| h.seg.iter().filter(|s| !s.is_empty()).count() > 1) { w.unit = n(6, 1).s(); if let Some(o) = &w.op { w.unit = w.unit.min(o.oshare().s()) } for h in &w.help { w.unit = w.unit.min(h.share(M).s()) } } let f: Vec<Id> = (0..len).map(|i| if let Some(j) = u.iter().position(|&x| x == i) { w.id(Leaf(j as u8)) } else { w.id(Atom(i as u16)) }).collect();
        let r = w.id(C(tag, f.clone())); let l = w.id(L(f.clone())); let mut g: Vec<Id> = s.iter().map(|&c| match c { 100 => w.id(P(tag, l)), 200.. => w.id(I(c as i32 - 200)), c => w.id(L(f[c as usize..].to_vec())) }).collect(); if hole { w.hole = r; g.push(r) } g.sort();
        let need = (0..u.len()).fold(0u32, |a, i| a | 32 << i); let mut bud = 200.0; let mut r = 1e6; while bud < 3000.0 { if let Some(x) = w.search(&g, need, bud, false).first() { r = x.0.s(); break } bud *= 1.3; } self.small.insert(k, r); r
    }
    // ---- expressions ----
    /// Every value an expression over these names can have, with the facts its evaluation proves. Entries that can't lead to anything within `bud` are left out.
    fn solve(&mut self, g: &[Id], need: u32, bud: f64) -> Rc<Res> {
        let tri = false; let key = (g.to_vec(), need, tri); if let Some((b, r)) = self.memo.get(&key) { if *b >= bud - 1e-6 { return r.clone() } } self.solves += 1;
        let av = if need & INN != 0 { need & ONE } else { need }; let mut r: Res = BTreeMap::new(); let mut nx: Vec<Key> = vec![]; let mut hv: HashMap<Key, f64> = HashMap::new(); let mini = self.mini;
        macro_rules! put { ($o:expr, $f:expr, $c:expr, $t:expr) => {{ let (o, f, c): (Id, u32, C3) = ($o, $f, $c); let hh = match hv.get(&(o, f)) { Some(&z) => z, None => { let z = self.hfree(g, o, need & !f); hv.insert((o, f), z); z } };
            if c.s() + hh <= bud { let e = r.entry((o, f)).or_default(); if !e.iter().any(|y| dom(y.c, c, tri, mini)) { e.retain(|y| !dom(c, y.c, tri, mini)); e.push(Ent { c, t: $t }); if !nx.contains(&(o, f)) { nx.push((o, f)) } } } }} }
        for &i in g { let c = if i == self.hole { C3::default() } else { M }; put!(i, 0, c, var(i)) }
        while !nx.is_empty() {
            let (v, f) = nx.remove(0); let sm = self.va(v) == &SM; if sm { for k in r.keys() { if *k != (v, f) && !nx.contains(k) && matches!(self.va(k.0), L(_) | P(..) | C(..)) { nx.push(*k) } } } let es = r[&(v, f)].clone();
            for b in UNA { if let Some((o, c)) = self.un(b, v) { for e in &es { put!(o, f, e.c + n(4, 1) + nd(b) + c, ap(bi(b), e.t.clone())) } } }
            for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, v) { for e in &es { put!(o, f, e.c + n(16, 2) + c, ap(var(H_ + 100 * i as Id), e.t.clone())) } } }
            let ints: Vec<(i32, C3, T)> = (1..10).map(|i| (i, n(18, 1), Rc::new(Tm::Int(i)))).chain(g.iter().filter_map(|&i| if let I(k) = self.va(i) { Some((*k, M, var(i))) } else { None })).collect();
            for (k, kc, kt) in &ints { if let Some((o, c)) = self.drop(*k, v) { for e in &es { put!(o, f, e.c + n(8, 2) + nd(DROP) + *kc + c, ap(ap(bi(DROP), kt.clone()), e.t.clone())) } } }
            if let P(k, l) = self.va(v).clone() { if let Some((o, c)) = self.drop(k as i32, l) { for e in &es { put!(o, f, e.c + n(6, 1) + nd(DROP) + c, cas(&e.t, bi(DROP))) } } }
            // SOURCE (\ a .. SPINE end): the last value waits for `end`, a function, while the spine proves something with the others (or nothing)
            for e in &es { for q in self.srcs(v, e.c, &e.t, av & !f) {
                // the pick: the first of two values if there's one redeemer, otherwise the second, a list
                if !mini && av & ONE & !f != 0 && q.args.len() == 2 && (self.pair || !matches!(self.va(q.args[0]), I(_))) { let maps: Vec<(u32, Vec<Ent>)> = r.iter().filter(|(k, _)| k.1 & (f | ONE) == 0 && self.va(k.0) == &SM).map(|(k, z)| (k.1, z.clone())).collect(); for (h, z) in maps { for z in z { put!(q.args[0], f | h | ONE, q.c + z.c + n(10, 2) + nd(CHL) + CHL_C, q.term(cas(&z.t, lam(X_, bi(CHL))))) } } }
                let (named, last) = (&q.args[..q.args.len() - 1], q.args[q.args.len() - 1]); let end = self.ends(last, &ints); if end.is_empty() { continue } let lc = n(4 * named.len() as u32, named.len() as u32); let f = f | q.pre; let left = av & !f;
                for (c, o, t) in &end { put!(*o, f, q.c + lc + *c, q.term(named.iter().rev().fold(t.clone(), |t, _| lam(X_, t)))) }
                let mut sub = left; while sub != 0 { let all: Vec<Id> = named.iter().chain(&q.names).copied().collect(); if (sub & LOOP == 0 || sub & LOOP == LOOP) && all.iter().any(|&a| !matches!(self.va(a), I(_)) && self.rel(a, sub)) {
                    let hmin = end.iter().map(|(c, o, _)| c.s() + self.hfree(g, *o, need & !f & !sub)).fold(1e9, f64::min); let b2 = bud - q.c.s() - lc.s() - hmin; let ga = self.with(g, &all, sub);
                    if b2 > 0.0 && ga.len() <= self.cap { let d = self.search(&ga, sub, b2, tri); for (dc, sp) in d.iter() { for (c, o, t) in &end { put!(*o, f | sub, q.c + lc + *dc + *c, q.term(named.iter().rev().fold(close(sp.clone(), t.clone()), |t, &a| lam(a, t)))) } } } }
                    sub = (sub - 1) & left } } }
            if mini { if let Some(h) = self.op.clone() { if let Some(o) = self.ocross(&h, v) { for e in &es { put!(o, f, if v == self.hole { h.oshare() } else { e.c + n(4, 1) + h.oshare() }, var(o)) } } }
                for h in self.help.clone() { // a call that goes through this record: its first part starts at something of ours, a later part at the record
                let hole = v == self.hole; for (i, sg) in h.seg.iter().enumerate() { if sg.is_empty() || (i > 0) != hole { continue } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t));
                    if let Some((o, _)) = self.ev(&t, v) { if let (Leaf(k), Some(nx)) = (self.va(o), h.seg.get(i + 1)) { if (nx[0] == U(UNC)) != (self.sub >> *k & 1 == 1) { continue } } let c = h.share(if hole { M } else { n(16, 2) }); for e in &es { put!(o, f, if hole { c } else { e.c + c }, var(o)) } }
                    if !hole { if let Some((_, b)) = self.parts(v) { if let Some((o, _)) = self.ev(&t, b) { if let (Leaf(k), Some(nx)) = (self.va(o), h.seg.get(i + 1)) { if (nx[0] == U(UNC)) != (self.sub >> *k & 1 == 1) { continue } } let c = h.share(M); for e in &es { put!(o, f, e.c + n(10, 2) + c, var(o)) } } } } } }
                continue }
            // the redeemers after the first: none is good
            if av & ONE & !f != 0 && self.va(v) == &SM { let k = self.id(K(ONE, true)); for e in &es { put!(k, f, e.c + n(4, 1) + nd(TL) + x(32, 81663), ap(bi(TL), e.t.clone())) } }
            if self.va(v) == &XU && !self.swap { let k = self.id(Coin); for e in &es { put!(k, f, e.c + n(55, 5) + nd(COIN) + x(1, 238839), ap(ap(ap(bi(COIN), Rc::new(Tm::Emp)), Rc::new(Tm::Emp)), e.t.clone())) } }
            let ks: Vec<Key> = r.keys().copied().collect();
            if self.swap && matches!(self.va(v), XU | By(_)) { let of = |w: &W, z: Val| -> Vec<Key> { ks.iter().copied().filter(|k| w.va(k.0) == &z).collect() }; let (us, ps, ns) = (of(self, XU), of(self, By(0)), of(self, By(1))); let k = self.id(Coin);
                for u in &us { for p in &ps { for q in &ns { if u.1 & p.1 | u.1 & q.1 | p.1 & q.1 != 0 || ![*u, *p, *q].contains(&(v, f)) { continue } let (a, b, c) = (r[u].clone(), r[p].clone(), r[q].clone()); for a in &a { for b in &b { for c in &c { put!(k, u.1 | p.1 | q.1, a.c + b.c + c.c + n(12, 3) + nd(COIN) + x(1, 248283), ap(ap(ap(bi(COIN), b.t.clone()), c.t.clone()), a.t.clone())) } } } } } } }
            for (w, h) in ks { if f & h != 0 || !r.contains_key(&(w, h)) || need & INN == 0 { continue } for (p, q, fp, fq) in [(v, w, f, h), (w, v, h, f)] {
                let o = match (self.va(p), self.va(q)) { (DA(1), DA(0)) if need & ADDR != 0 => Some((EQD, ADDR, EQD_C)), (Coin, Num) if self.left && need & PAY != 0 => Some((LTI, PAY, x(1, 45290))), (Num, Coin) if !self.left && need & PAY != 0 => Some((LEQ, PAY, LEQ_C)), _ => None };
                if let Some((b, fact, c)) = o { let k = self.id(K(fact, true)); let (ps, qs) = (r[&(p, fp)].clone(), r[&(q, fq)].clone()); for y in &ps { for z in &qs { put!(k, f | h, y.c + z.c + n(8, 2) + nd(b) + c, ap(ap(bi(b), y.t.clone()), z.t.clone())) } } } } }
        }
        let r = Rc::new(r); self.memo.insert(key, (bud, r.clone())); r
    }
    /// the bound with one value in hand, that will be used once at least
    fn hfree(&mut self, g: &[Id], v: Id, need: u32) -> f64 { if self.mini { if need == 0 || !self.rel(v, need) { return 1e9 } let k = (need >> 5).count_ones() as f64; return (if let Leaf(_) = self.va(v) { k - 1.0 } else { k }) * self.unit } match self.va(v) { K(ONE, _) => return n(11, 1).s() + self.h(&self.with(g, &[], need & !ONE), need & !ONE), K(k, _) => { let nd = after(need, *k); return if need & INL != 0 { n(18, 1).s() } else { 0.0 } + self.h(&if nd & INN != 0 { self.with(g, &[], nd) } else { g.to_vec() }, nd).min(if nd & INN == 0 && nd != 0 { 0.0 } else { 1e9 }) } _ => {} } if need == 0 || !self.rel(v, need) { return 1e9 } let g2 = self.with(g, &[v], need); let z = self.h(&g2, need); if g.contains(&v) { z - M.s() } else { z - M.s() } }
    // ---- bindings, tests and the loop ----
    /// All the cheapest ways (bits against run) to prove `need` from these names, as a spine with a hole at the end; cheapest price first.
    fn search(&mut self, g0: &[Id], need0: u32, bud: f64, tri: bool) -> Rc<Vec<(C3, Spine)>> {
        let key = (g0.to_vec(), need0, tri); if let Some((b, r)) = self.dis.get(&key) { if *b >= bud - 1e-6 { return r.clone() } }
        struct Lb { g: Vec<Id>, need: u32, out: Vec<Id>, c: C3, sp: Spine, dead: bool } // out: the names a hit still sees, once the bool has begun
        let mini = self.mini; let mut lb = vec![Lb { g: g0.to_vec(), need: need0, out: vec![], c: C3::default(), sp: None, dead: false }]; let mut at: HashMap<(Vec<Id>, u32, Vec<Id>), Vec<usize>> = HashMap::new(); at.insert((g0.to_vec(), need0, vec![]), vec![0]);
        let mut hp = BinaryHeap::new(); let z = |f: f64| Reverse((f * 1e4) as i64); hp.push((z(self.h(g0, need0)), 0usize)); let mut out: Vec<(C3, Spine)> = vec![];
        if let (false, true, Some(o)) = (mini, g0 == [self.root], self.op.clone()) { if let Some((ar, c)) = self.ochain(&o, self.root) { let q = Src { c: C3 { b: c.b - 4, m: c.m - 200, c: c.c - 32000 }, t: None, open: true, nest: vec![], args: ar, names: vec![], pre: 0 }; // the program is `[o F]`: no `\\ c`
            for q in self.deeper(vec![q], &o, need0) { let k = q.args.len() as u32; let c = q.c + n(4 * k, k); let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&[], &all, need0); let hh = self.h(&gb, need0); if gb.len() > self.cap || c.s() + hh > bud { continue } at.entry((gb.clone(), need0, vec![])).or_default().push(lb.len()); hp.push((z(c.s() + hh), lb.len())); lb.push(Lb { g: gb, need: need0, out: vec![], c, sp: Some(Rc::new(Ln { sp: Sp::Src(q), up: None })), dead: false }) } } }
        while let Some((_, i)) = hp.pop() {
            if lb[i].dead { continue } self.labels += 1; let (g, need, c, sp, outer) = (lb[i].g.clone(), lb[i].need, lb[i].c, lb[i].sp.clone(), lb[i].out.clone()); if self.labels % 20000 == 0 && !mini { eprintln!("  {} labels, {} solves, {:.0}s", self.labels, self.solves, self.t0.elapsed().as_secs_f64()) }
            if need == 0 { if !out.iter().any(|y| dom(y.0, c, tri, mini)) { out.push((c, sp)) } if mini { break } continue }
            let ex = self.solve(&g, need, bud - c.s()); let inl = need & INL != 0; let rt = if inl { self.tries } else { 2 }; let t = self.tries; if self.debug && !mini { println!("label need {need} cost {:?} s {:.1} h {:.1} names {:?}; values {:?}", c, c.s(), self.h(&g, need), g.iter().map(|&i| self.va(i).clone()).collect::<Vec<_>>(), ex.keys().map(|k| self.va(k.0).clone()).collect::<Vec<_>>()) }
            for (&(v, f), es) in ex.iter() { let left = need & !f; let val = self.va(v).clone();
                for e in es { let mut to: Vec<(Vec<Id>, u32, C3, Sp, Vec<Id>)> = vec![]; let ec = e.c.rate(rt);
                    match val { K(ONE, _) if left & ONE != 0 => { let nd = left & !ONE; to.push((self.with(&g, &[], nd), nd, n(11, 1).rate(rt), Sp::Test(e.t.clone(), true), if nd & IN2 != 0 { vec![] } else { outer.clone() })) }
                        K(k, _) if k != ONE && need & INN != 0 => { let nd = after(left, k); if inl { let o = if nd & ONE != 0 { self.with(&g, &[], ONE) } else { vec![] }; if self.left { if k == ADDR { let nil = self.id(L(vec![])); to.push((self.with(&g, &[], nd), nd, n(19, 1).rate(t), Sp::Lef(e.t.clone(), self.forma, nil), o)) } } else { to.push((self.with(&g, &[], nd), nd, n(18, 1).rate(t), Sp::One(e.t.clone(), self.forma), o)) } } else { to.push((if nd & ONE != 0 { outer.clone() } else { vec![] }, nd, C3::default(), Sp::Two(e.t.clone()), vec![])) } }
                        Leaf(k) if left & (32 << k) != 0 => { let nd = left & !(32 << k); to.push((self.with(&g, &[], nd), nd, C3::default(), Sp::Nop, vec![])) }
                        SL if left & LOOP == LOOP && need & INN == 0 => { let nd = left | INL; let (r, s) = self.rs; let fa = self.forma; let q = Src { c: C3::default(), t: None, open: false, nest: vec![], args: if fa { vec![self.elem, r] } else { vec![self.elem, r, s] }, names: vec![], pre: 0 }; let qs = if let Some(o) = self.op.clone() { self.deeper(vec![q], &o, nd) } else { vec![q] };
                            for q in qs { let lead = q.nest.iter().take_while(|x| x.is_none()).count() as u32; let k = q.args.len() as u32; let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); if fa { if *q.args.last().unwrap() != r { continue } let round = q.c + n(4 * (k - 1), k - 1) + n(0, 4); let mut q = q; let e2 = e.t.clone(); let l = q.args.len(); q.args[l - 1] = R_;
                                    to.push((self.with(&g, &all, nd), nd, n(105, 8) + round.rate(t) + n(0, 4).rate(t - 2), Sp::Loop(e2, q, true), vec![])); continue }
                                if !all.contains(&r) || !all.contains(&s) { continue }
                                // made once: the openers' arguments in front and the first lambda. Every round: the rest
                                let once = n(0, 3 * lead + 1); let round = q.c + n(4 * k, k); let round = C3 { b: round.b, m: round.m - once.m, c: round.c - once.c };
                                to.push((self.with(&g, &all, nd), nd, n(95, 6) + once + round.rate(t) + n(0, 1).rate(t) + n(0, 6).rate(t - 2), { let mut q = q; for a in q.args.iter_mut() { if *a == r { *a = R_ } else if *a == s { *a = S_ } } Sp::Loop(e.t.clone(), q, false) }, vec![])) } }
                        _ => {} }
                    let test = matches!(val, K(..)); if !test { for q in self.srcs(v, C3::default(), &e.t, left) { let nd = left & !q.pre; let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&g, &all, nd); let k = q.args.len() as u32; if q.pre != 0 || gb.iter().any(|i| !g.contains(i)) { to.push((gb, nd, (q.c + n(4 * k, k)).rate(rt), Sp::Src(q), outer.clone())) } } }
                    if !test && !g.contains(&v) && self.rel(v, left) { to.push((self.with(&g, &[v], left), left, n(8, 2).rate(rt), Sp::Let(e.t.clone(), v), outer.clone())) }
                    for (gb, nd, k, s, ou) in to { if gb.len() > self.cap { continue } let cc = c + ec + k; let hh = self.h(&gb, nd); if cc.s() + hh > bud { continue }
                        let ou = if nd & ONE != 0 { ou } else { vec![] }; let r = at.entry((gb.clone(), nd, ou.clone())).or_default(); if r.iter().any(|&j| dom(lb[j].c, cc, tri, mini)) { continue }
                        r.retain(|&j| { let kill = dom(cc, lb[j].c, tri, mini); if kill { lb[j].dead = true } !kill });
                        r.push(lb.len()); hp.push((z(cc.s() + hh), lb.len())); lb.push(Lb { g: gb, need: nd, out: ou, c: cc, sp: Some(Rc::new(Ln { sp: s, up: sp.clone() })), dead: false }) }
                } }
        }
        out.sort_by(|a, b| a.0.s().total_cmp(&b.0.s())); let r = Rc::new(out); self.dis.insert(key, (bud, r.clone())); r
    }
}
/// the whole program from its spine and what's defined first
fn whole(w: &W, ctx: Id, sp: &Spine) -> T { let mut first = sp.clone(); while let Some(l) = &first { if l.up.is_none() { break } first = l.up.clone() } let t = close(sp.clone(), Rc::new(Tm::Unit)); let bare = matches!(&first, Some(l) if matches!(&l.sp, Sp::Src(q) if q.t.is_none()));
    let mut t = if bare { t } else { lam(ctx, t) }; for (i, h) in w.help.iter().enumerate() { t = ap(lam(H_ + 100 * i as Id, t), lam(HP, h.t.clone())) } if let Some(h) = &w.op { t = ap(lam(O_, t), h.oterm()) } t }
/// what's left once this test on the output is done
fn after(need: u32, k: u32) -> u32 { if need & INL != 0 { need & !(k | INL) | IN2 } else { need & !(k | IN2) } }
fn dom(a: C3, b: C3, tri: bool, mini: bool) -> bool { if mini { a.s() <= b.s() + 1e-7 } else if tri { a.b <= b.b && a.m <= b.m && a.c <= b.c } else { a.b <= b.b && a.run() <= b.run() + 1e-7 } }
fn show(t: &T) -> String { match &**t { Tm::Var(i) => format!("x{i}"), Tm::Lam(i, b) => format!("(\\ x{i} {})", show(b)), Tm::App(f, x) => format!("[{} {}]", show(f), show(x)), Tm::Case(s, b) => format!("(case {}{})", show(s), b.iter().map(|x| " ".to_string() + &show(x)).collect::<String>()), Tm::Bi(b) => format!("#{}", NAME[*b as usize]), Tm::Int(i) => i.to_string(), Tm::Unit => "unit".into(), Tm::Err => "error".into(), Tm::Emp => "$".into(), Tm::Fal => "false".into() } }
/// the exact size: an empty string starts on a whole byte, so it needs the position
fn at_bit(t: &T, at: u32) -> u32 { match &**t { Tm::Var(_) => at + 12, Tm::Lam(_, b) => at_bit(b, at + 4), Tm::App(f, x) => at_bit(x, at_bit(f, at + 4)), Tm::Case(s, b) => b.iter().fold(at_bit(s, at + 4), |a, x| at_bit(x, a + 1)) + 1, Tm::Bi(b) => at + nd(*b).b, Tm::Int(_) => at + 18, Tm::Unit => at + 10, Tm::Fal => at + 11, Tm::Err => at + 4, Tm::Emp => ((at + 10) / 8 + 1) * 8 + 8 } }
/// price with the size as it is, before rounding up
fn real(t: &T, c: C3) -> (u32, f64) { let b = at_bit(t, 24); (b, price(C3 { b, ..c })) }
fn price(c: C3) -> f64 { 44.0 * (((c.b + 1) as f64 / 8.0).ceil() + 2.0) + c.run() }
fn context(w: &mut W, swap: bool) -> Id {
    // the context: Constr 0 [tx, redeemer, Constr 1 [reference, Constr 0 [datum]]]
    w.swap = swap; w.tries = if swap { 2 } else { 3 }; let mut k = 0u16; let mut at = |w: &mut W| { k += 1; w.id(Atom(k)) }; let mut tx: Vec<Id> = (0..16).map(|_| at(w)).collect(); tx[2] = w.id(DS); tx[9] = w.id(DM);
    let mut d = vec![w.id(DA(0))]; if swap { d.push(w.id(DB(0))); d.push(w.id(DB(1))) } d.push(w.id(DI)); let datum = w.id(C(0, d)); let a = w.id(DA(1)); let v = w.id(DV); let q = at(w); let q2 = at(w); w.elem = w.id(C(0, vec![a, v, q, q2])); w.rs = (at(w), at(w));
    let t = w.id(C(0, tx)); let red = at(w); let re = at(w); let some = w.id(C(0, vec![datum])); let info = w.id(C(1, vec![re, some])); let ctx = w.id(C(0, vec![t, red, info])); w.root = ctx; ctx
}
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect(); let val = |k: &str| a.iter().position(|x| x == k).map(|i| a[i + 1].clone()); let get = |k: &str, d: f64| val(k).map_or(d, |x| x.parse().unwrap()); let has = |k: &str| a.iter().any(|x| x == k);
    let beat = get("--beat", 0.0); let timed = match a[0].as_str() { "swap" => true, "shop" => false, _ => panic!("shop or swap") }; let cap = get("--cap", 6.0) as usize; let set = |w: &mut W| { w.loose = get("--loose", 0.0); w.debug = has("--debug"); w.forma = has("--forma"); w.left = has("--left"); w.pair = has("--pair") };
    if let Some(len) = val("--bodies") { // every chain up to this long as a helper, that works on two values at least; --part I/N does one part
        let (part, of) = val("--part").map_or((0, 1), |x| { let (a, b) = x.split_once('/').unwrap(); (a.parse().unwrap(), b.parse().unwrap()) }); let mut top: Vec<(f64, u32, String, String)> = vec![]; let (mut made, mut tried, mut combo) = (0usize, 0usize, 0usize); let need = LOOP | ONE; let mut beat = beat; let t0 = std::time::Instant::now();
        let len: usize = len.parse().unwrap(); let useful = |c: &Vec<St>, op: bool| -> bool { let mut w = W::new(cap); let ctx = context(&mut w, timed); let mut seen = vec![ctx]; let mut i = 0; while i < seen.len() { let v = seen[i]; i += 1; let mut add = vec![]; for b in UNA { if let Some((o, _)) = w.un(b, v) { add.push(o) } } if let C(_, f) = w.va(v).clone() { add.extend(f) } for o in add { if w.lv[o as usize] != 0 && !seen.contains(&o) { seen.push(o) } } }
            let h = Help::new(c); seen.iter().filter(|&&v| w.ev(&h.t, v).map_or(false, |(o, _)| w.lv[o as usize] != 0 && (!op || w.parts(o).is_some()))).count() > 1 };
        let one: Vec<Vec<St>> = if len == 0 { vec![] } else { chains(len).into_iter().filter(|c| useful(c, false)).collect() }; let vs: Vec<Vec<Vec<St>>> = if len == 0 { vec![vec![]] } else if has("--two") { (0..one.len()).flat_map(|i| (0..i).map(move |j| (i, j))).map(|(i, j)| vec![one[i].clone(), one[j].clone()]).collect() } else { one.into_iter().map(|c| vec![c]).collect() };
        // openers: one record's own chain, from unConstrData to something `case` can hand on
        let os: Vec<Option<Vec<St>>> = if let Some(k) = val("--openers") { chains(k.parse().unwrap()).into_iter().filter(|c| (has("--cross") || c[0] == U(UNC) && !c[1..].contains(&U(UNC))) && !matches!(c.last(), Some(U(UNB | UNI | UNL | HD) | CU(HD))) && useful(c, true)).map(Some).collect() } else { vec![None] };
        for st in vs { made += 1; for ot in &os { combo += 1; if combo % of != part { continue } let mut w = W::new(cap); set(&mut w); let ctx = context(&mut w, timed);
            let mut base = n(28 + 10, 3 + 1) + x(100, 100); for c in &st { let h = Help::new(c); base = base + h.def(); w.help.push(h) } if let Some(c) = ot { let h = Help::new(c); base = base + h.odef(); w.op = Some(h) }
            tried += 1; if has("--bounds") { let h = w.h(&[ctx], LOOP | ONE); println!("{:.1} {:?} {:?}", h + 93.5 + base.s(), st, ot); continue } let bud = beat - 93.5 - base.s(); let r = w.search(&[ctx], need, bud, false);
            for (c, s) in r.iter() { if price(*c + base) <= beat { let (b, p) = real(&whole(&w, ctx, s), *c + base); top.push((p, b, format!("{:?} {:?}", w.help.iter().map(|h| &h.st).collect::<Vec<_>>(), w.op.as_ref().map(|h| &h.st)), show(&whole(&w, ctx, s)))) } } if has("--tight") { if let Some(b) = top.iter().map(|x| x.0).reduce(f64::min) { beat = beat.min(b) } } } }
        top.sort_by(|a, b| a.0.total_cmp(&b.0)); println!("{made} sets of value helpers, {tried} sets with openers tried in this part, {:.1}s", t0.elapsed().as_secs_f64()); if top.is_empty() { println!("NOTHING at or under {beat} with these helpers") } for (p, b, h, s) in top.iter().take(get("--show", 5.0) as usize) { println!("{p:.2} {b} bits, helper {h}: {s}"); if *p > beat + 0.005 { println!("   (only with better padding)") } } return
    }
    let mut w = W::new(cap); set(&mut w); let ctx = context(&mut w, timed);
    let need = LOOP | ONE; let base = n(28 + 10, 3 + 1) + x(100, 100); let bud = beat - 88.0 - 5.5 - base.s(); // price is at least 44 x (bits + 1) / 8 + 88 + run
    let h0 = w.h(&[ctx], need); println!("bound for the whole program: {:.2} (looking under {beat})", h0 + 93.5 + base.s()); let r = w.search(&[ctx], need, bud, false);
    println!("{} labels, {} scopes solved, {} values, {:.1}s", w.labels, w.memo.len(), w.v.len(), w.t0.elapsed().as_secs_f64()); let mut o: Vec<(f64, C3, Spine)> = r.iter().map(|(c, s)| (price(*c + base), *c + base, s.clone())).filter(|x| x.0 <= beat).collect(); o.sort_by(|a, b| a.0.total_cmp(&b.0));
    if o.is_empty() { println!("NOTHING at or under {beat} ({} dearer ones only)", r.len()); for (c, s) in r.iter().take(2) { println!("   dearer: {:.2} {:?} {}", price(*c + base), *c + base, show(&whole(&w, ctx, s))) } } for (p, c, s) in o.iter().take(get("--show", 5.0) as usize) { let (b, p) = real(&whole(&w, ctx, s), *c); println!("{p:.2} {b} bits ({} with the best padding), run {:.2}, {} mem, {} cpu: {}", c.b, c.run(), c.m / 2, c.c / 2, show(&whole(&w, ctx, s))) }
}
