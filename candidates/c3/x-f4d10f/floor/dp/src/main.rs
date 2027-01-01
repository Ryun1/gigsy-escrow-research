//! floor: the cheapest whole program of a small contract, by dynamic programming over (names in scope, value) instead of over terms.
//! See ../memo.md for the argument. In a "straight" program no term is evaluated twice on the accepting run, so its price is a sum over its
//! nodes, and two terms with the same value in the same scope are interchangeable: only the cheapest (bits, run) pairs are kept.
//! floor secret|warm-up [--goal price|run] [--beat X] [--max BITS] [--least BYTES] [--cap 2] [--build 0] [--tag] [--tx] [--cheaplet] [--nolet] [--show 5] [--fn [--len 4]]
//!   --goal: price is 44 a byte plus running (never less than --least bytes); run is the least to run whatever the size. --beat drops everything over X.
//!   --cap: values that may have a name besides the context. --build: constructors that may be nested. --tag: it must also check that it's a spend.
//!   --cheaplet: a let's application is free, which bounds lets of several values at once through `constr`. --tx: the transaction's fields can be opened.
//!   --fn: with one function that's used more than once, trying every pipeline of up to --len steps as its body.
use std::{collections::HashMap, rc::Rc};
type Id = u32;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
pub enum Val { C(u8, Vec<Id>), DL(Vec<Id>), DB(Id), DI(Id), Atom(u8), L(Vec<Id>), P(Id, Id), I(i32, u8), Bo(bool), K(u8), U, By(u8), Bi(u8, Vec<Id>), Fun(u32) }
use Val::*;
// I(n, s): s says where the number comes from: 0 a constant or an ordinary tag, 1 the purpose's tag, 2 the redeemer, 3 the datum
// By: 0 the word, 1 the datum, 2 the word's hash, 9 anything else. K(facts): a test that's true when it should open, or false with 16 added
#[derive(Debug)]
pub enum Tm { Var(Id), Lam(Id, T), App(T, T), Case(T, Vec<T>), Bi(u8), Int(i32), Unit, Nil, Err }
type T = Rc<Tm>;
#[derive(Clone)] pub struct Ent { bits: u32, run: f64, t: T }
const STEP: f64 = 100.0 * 0.0577 + 16000.0 * 0.0000721;
const HD: u8 = 0; const TL: u8 = 1; const DROP: u8 = 2; const CONS: u8 = 3; const UNC: u8 = 4; const UNB: u8 = 5; const UNI: u8 = 6; const UNL: u8 = 7; const EQD: u8 = 8; const EQB: u8 = 9; const EQI: u8 = 10; const SHA: u8 = 11;
const BDATA: u8 = 12; const IDATA: u8 = 13; const LDATA: u8 = 14; const CDATA: u8 = 15; const NULL: u8 = 16; const FST: u8 = 17; const SND: u8 = 18; const LTB: u8 = 19; const LEB: u8 = 20; const LTI: u8 = 21; const LEI: u8 = 22;
const NB: u8 = 23;
const NAME: [&str; 23] = ["headList", "tailList", "dropList", "mkCons", "unConstrData", "unBData", "unIData", "unListData", "equalsData", "equalsByteString", "equalsInteger", "sha2_256", "bData", "iData", "listData", "constrData", "nullList", "fstPair", "sndPair", "lessThanByteString", "lessThanEqualsByteString", "lessThanInteger", "lessThanEqualsInteger"];
const FO: [u32; 23] = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 0, 0, 0, 0];
const AR: [u8; 23] = [1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 2, 1, 1, 1, 1, 2, 1, 1, 1, 2, 2, 2, 2];
const L_: u8 = 1; const G_: u8 = 2; const TAG: u8 = 4; // facts established: not less, not greater, it's a spend
fn pr(cpu: f64, mem: f64) -> f64 { cpu * 0.0000721 + mem * 0.0577 }
fn nd(b: u8) -> (u32, f64) { (11 + 4 * FO[b as usize], STEP * (1 + FO[b as usize]) as f64) }
fn bi(b: u8) -> T { Rc::new(Tm::Bi(b)) }
fn ap(f: T, x: T) -> T { Rc::new(Tm::App(f, x)) }
fn lam(i: Id, b: T) -> T { Rc::new(Tm::Lam(i, b)) }
fn var(i: Id) -> T { Rc::new(Tm::Var(i)) }
fn case(s: &T, b: T) -> T { Rc::new(Tm::Case(s.clone(), vec![b])) }
pub struct Fnn { ar: u8, bits: u32, t: T, params: Vec<Id>, res: HashMap<Vec<Id>, Option<(Id, f64)>> }
type Key = (Id, u8);
type Res = HashMap<Key, Vec<Ent>>;
#[derive(Clone, Copy, PartialEq)] enum Goal { Price, Run }
pub struct W { v: Vec<Val>, ix: HashMap<Val, Id>, w: Vec<u8>, build: u8, cap: usize, memo: HashMap<Vec<Id>, Rc<Res>>, num: bool, tx: bool, words: f64, fns: Vec<Fnn>, need: u8, lets: bool, seen: HashMap<(u8, Id, Id), Option<(Id, f64)>>, goal: Goal, cut: f64, max: u32, letrun: f64, least: f64, deep: bool, spent: usize }
struct Q { r: Res, nx: Vec<Key>, goal: Goal, cut: f64, max: u32, spent: f64, base: (u32, f64), least: f64 }
impl Q { fn put(&mut self, k: Key, bits: u32, run: f64, t: impl FnOnce() -> T) {
    let (b, u) = (bits + self.base.0, run + self.spent + self.base.1); if if self.goal == Goal::Run { u > self.cut } else { b > self.max || 44.0 * (((b + 1) as f64 / 8.0).ceil() + 2.0).max(self.least) + u > self.cut } { return } let c = self.r.entry(k).or_default(); let g = self.goal == Goal::Run;
    if c.iter().any(|x| x.run <= run + 1e-7 && (x.bits <= bits || g && x.run < run - 1e-7)) { return } c.retain(|x| !(run <= x.run + 1e-7 && (bits <= x.bits || g)));
    c.push(Ent { bits, run, t: t() }); if !self.nx.contains(&k) { self.nx.push(k) } } }
impl W {
    fn new(num: bool) -> W { W { v: vec![], ix: HashMap::new(), w: vec![], build: 0, cap: 2, memo: HashMap::new(), num, tx: false, words: 1.5, fns: vec![], need: L_ | G_, lets: true, seen: HashMap::new(), goal: Goal::Price, cut: 1e9, max: 9999, letrun: STEP, least: 0.0, deep: true, spent: 0 } }
    fn id(&mut self, x: Val, w: u8) -> Id { if let Some(&i) = self.ix.get(&x) { return i } let i = self.v.len() as Id; self.v.push(x.clone()); self.ix.insert(x, i); self.w.push(w); i }
    fn int(&mut self, i: i32, s: u8) -> Id { self.id(I(i, s), 0) }
    /// the context of a spend: Constr 0 [tx, redeemer, Constr 1 [ref, Constr 0 [datum]]]
    fn ctx(&mut self) -> Id {
        let tx = if self.tx { let f: Vec<Id> = (10..26).map(|i| self.id(Atom(i), 0)).collect(); self.id(C(0, f), 0) } else { self.id(Atom(0), 0) }; let rf = self.id(Atom(1), 0);
        let (r, d) = if self.num { let a = self.int(1000, 2); let b = self.int(1000, 3); (self.id(DI(a), 0), self.id(DI(b), 0)) } else { let a = self.id(By(0), 0); let b = self.id(By(1), 0); (self.id(DB(a), 0), self.id(DB(b), 0)) };
        let o = self.id(C(0, vec![d]), 0); let i = self.id(C(1, vec![rf, o]), 0); self.id(C(0, vec![tx, r, i]), 0)
    }
    /// acc: equal on the accepting run (the word's hash is the datum, or the redeemer's number is). Otherwise: equal whatever the datum is
    fn eq(&self, a: Id, b: Id, acc: bool) -> bool {
        if a == b { return true } let s = |x: &Vec<Id>, y: &Vec<Id>| x.len() == y.len() && x.iter().zip(y).all(|(&p, &q)| self.eq(p, q, acc));
        match (&self.v[a as usize], &self.v[b as usize]) { (C(t, x), C(u, y)) => t == u && s(x, y), (DL(x), DL(y)) => s(x, y), (DB(x), DB(y)) | (DI(x), DI(y)) => self.eq(*x, *y, acc),
            (I(x, p), I(y, q)) => if *p > 1 || *q > 1 { acc && x == y } else { x == y }, (By(x), By(y)) => acc && x + y == 3 && *x > 0 && *y > 0, _ => false }
    }
    fn size(&self, a: Id) -> f64 { match &self.v[a as usize] { C(_, x) | DL(x) => 4.0 + x.iter().map(|&y| self.size(y)).sum::<f64>(), DB(b) => 4.0 + self.bs(*b), DI(_) => 5.0, Atom(_) => 5.0, _ => 0.0 } }
    fn bs(&self, a: Id) -> f64 { if self.v[a as usize] == By(0) { self.words } else { 4.0 } }
    fn test(&mut self, a: Id, b: Id) -> Id { let (x, y) = (self.eq(a, b, true), self.eq(a, b, false)); let r = if y { Bo(true) } else if x { K(L_ | G_) } else { Bo(false) }; self.id(r, 0) }
    /// a builtin with all its arguments: its value and what running it costs
    fn call(&mut self, b: u8, a: &[Id]) -> Option<(Id, f64)> {
        let k = (b, a[0], if a.len() > 1 { a[1] } else { Id::MAX }); if let Some(r) = self.seen.get(&k) { return *r } let r = self.call_(b, a).filter(|x| !matches!(self.v[x.0 as usize], Bo(_))); self.seen.insert(k, r); r
    }
    fn call_(&mut self, b: u8, a: &[Id]) -> Option<(Id, f64)> {
        let x = self.v[a[0] as usize].clone(); let y = if a.len() > 1 { self.v[a[1] as usize].clone() } else { U }; let old = a.iter().map(|&i| self.w[i as usize]).sum::<u8>(); let wt = old + 1; let bld = wt <= self.build; let data = |v: &Val| matches!(v, C(..) | DL(_) | DB(_) | DI(_) | Atom(_));
        Some(match (b, x, y) {
            (HD, L(l), _) if !l.is_empty() => (l[0], pr(83150., 32.)), (TL, L(l), _) if !l.is_empty() => (self.id(L(l[1..].to_vec()), old), pr(81663., 32.)),
            (DROP, I(n, s), L(l)) if s < 2 => (self.id(L(l[(n.max(0) as usize).min(l.len())..].to_vec()), old), pr(116711. + 1957. * n.abs() as f64, 4.)),
            (CONS, p, L(mut l)) if bld && data(&p) => { l.insert(0, a[0]); (self.id(L(l), wt), pr(72362., 32.)) }
            (UNC, C(t, f), _) => { let t = self.int(t as i32, (t == 1) as u8); let f = self.id(L(f), old); (self.id(P(t, f), old), pr(24588., 32.)) }
            (UNB, DB(i), _) => (i, pr(20142., 32.)), (UNI, DI(i), _) => (i, pr(20744., 32.)), (UNL, DL(l), _) => (self.id(L(l), old), pr(25933., 32.)),
            (EQD, p, q) if data(&p) && data(&q) => (self.test(a[0], a[1]), pr(898148. + 27279. * self.size(a[0]).min(self.size(a[1])), 1.)),
            (EQB, By(_), By(_)) => { let (p, q) = (self.bs(a[0]), self.bs(a[1])); (self.test(a[0], a[1]), pr(if p == q { 28755. + 75. * p } else { 30623. }, 1.)) }
            (EQI, I(..), I(..)) => (self.test(a[0], a[1]), pr(52333., 1.)),
            (SHA, By(k), _) => { let r = if k == 0 { 2 } else { 9 }; (self.id(By(r), 0), pr(270652. + 22588. * self.bs(a[0]), 4.)) }
            (BDATA, By(_), _) if bld => (self.id(DB(a[0]), wt), pr(11183., 32.)), (IDATA, I(..), _) if bld => (self.id(DI(a[0]), wt), pr(15299., 32.)), (LDATA, L(l), _) if bld => (self.id(DL(l), wt), pr(33852., 32.)),
            (CDATA, I(t, s), L(l)) if bld && s < 2 && t >= 0 => (self.id(C(t as u8, l), wt), pr(22151., 32.)), (NULL, L(l), _) => (self.id(Bo(l.is_empty()), 0), pr(74433., 32.)),
            (FST, P(t, _), _) => (t, pr(141895., 32.)), (SND, P(_, l), _) => (l, pr(141992., 32.)),
            // on the accepting run the two are equal: "<" is false and "<=" is true, and each rules out one side only
            (LTB, By(p), By(q)) if p + q == 3 && p > 0 && q > 0 => (self.id(K(16 | if p == 2 { L_ } else { G_ }), 0), pr(28999. + 74. * 4., 1.)), (LEB, By(p), By(q)) if p + q == 3 && p > 0 && q > 0 => (self.id(K(if p == 2 { G_ } else { L_ }), 0), pr(28999. + 74. * 4., 1.)),
            (LTI, I(m, p), I(n, q)) => { let r = if p + q == 5 { K(16 | if p == 2 { L_ } else { G_ }) } else if p > 1 || q > 1 { return None } else { Bo(m < n) }; (self.id(r, 0), pr(45290., 1.)) }
            (LEI, I(m, p), I(n, q)) => { let r = if p + q == 5 { K(if p == 2 { G_ } else { L_ }) } else if p > 1 || q > 1 { return None } else { Bo(m <= n) }; (self.id(r, 0), pr(43837., 1.)) }
            _ => return None })
    }
    /// values nothing can be gained by naming: opaque ones, and ones that are used once at most
    fn dull(&self, i: Id) -> bool { matches!(self.v[i as usize], Atom(_) | U | Bo(_) | K(_)) || self.v[i as usize] == L(vec![]) && self.build == 0 }
    fn facts(&self, b: u8, a: &[Id]) -> u8 { if self.need & TAG != 0 && b == DROP && self.v[a[0] as usize] == I(1, 1) { TAG } else { 0 } }
    /// function g applied to exactly these arguments
    fn callf(&mut self, g: u32, a: &[Id]) -> Option<(Id, f64)> {
        if let Some(r) = self.fns[g as usize].res.get(a) { return *r } let (t, p) = (self.fns[g as usize].t.clone(), self.fns[g as usize].params.clone());
        let e: Vec<(Id, Id)> = p.into_iter().zip(a.iter().copied()).collect(); let r = self.ev(&t, &e); self.fns[g as usize].res.insert(a.to_vec(), r); r
    }
    /// evaluates a pipeline body
    fn ev(&mut self, t: &T, e: &[(Id, Id)]) -> Option<(Id, f64)> {
        Some(match &**t { Tm::Var(i) => (e.iter().rev().find(|x| x.0 == *i)?.1, STEP), Tm::Int(i) => (self.int(*i, 0), STEP),
            Tm::App(f, x) => match &**f { Tm::Bi(b) if AR[*b as usize] == 1 => { let (x, c) = self.ev(x, e)?; let (v, k) = self.call(*b, &[x])?; (v, c + k + STEP + nd(*b).1) }
                Tm::App(g, y) => { let Tm::Bi(b) = &**g else { return None }; let (y, c) = self.ev(y, e)?; let (x, d) = self.ev(x, e)?; let (v, k) = self.call(*b, &[y, x])?; (v, c + d + k + 2.0 * STEP + nd(*b).1) } _ => return None },
            Tm::Case(s, b) => { let (s, c) = self.ev(s, e)?; let (p, q) = self.parts(s)?;
                match &*b[0] { Tm::Bi(f) => { let (v, k) = self.call(*f, &[p, q])?; (v, c + STEP + k + nd(*f).1) }
                    Tm::Lam(_, z) => { let Tm::Bi(f) = &**z else { return None }; let (v, k) = self.call(*f, &[q])?; (v, c + k + 2.0 * STEP + nd(*f).1) } _ => return None } } _ => return None })
    }
    fn parts(&mut self, i: Id) -> Option<(Id, Id)> { match self.v[i as usize].clone() { P(a, b) => Some((a, b)), L(l) if !l.is_empty() => { let t = self.id(L(l[1..].to_vec()), self.w[i as usize]); Some((l[0], t)) } _ => None } }
    fn with(&self, g: &[Id], a: Id) -> Vec<Id> { let mut n = g.to_vec(); if !self.dull(a) && !g.contains(&a) { n.push(a); n.sort() } n }
    /// every value an expression over these names can have, each with its cheapest terms. An expression names nothing: bindings and tests all sit
    /// on the spine, because C[(case l (\ a b e))] and (case l (\ a b C[e])) have the same nodes, and so do C[(case k error e)] and (case k error C[e]).
    fn solve(&mut self, g: &[Id], spent: f64) -> Rc<Res> {
        if let Some(r) = self.memo.get(g) { return r.clone() } let mut q = Q { r: HashMap::new(), nx: vec![], goal: self.goal, max: self.max, cut: self.cut, spent, base: (28, 0.0), least: self.least }; let need = self.need;
        for &x in g { q.put((x, 0), 12, STEP, || var(x)) }
        let n = self.id(L(vec![]), 0); q.put((n, 0), 21, STEP, || Rc::new(Tm::Nil));
        for i in 0..3 { let k = self.int(i, 0); q.put((k, 0), 18, STEP, || Rc::new(Tm::Int(i))) }
        while !q.nx.is_empty() {
            let mut new = std::mem::take(&mut q.nx); new.sort(); let mut all: Vec<Key> = q.r.keys().copied().collect(); all.sort();
            for &(v, f) in &new {
                let l = if need & TAG != 0 { (10, 2.0 * STEP) } else { self.left(g, Some(v), need) }; q.base = (28 + l.0, l.1); let (cut, max, goal, sp, bs, le) = (q.cut, q.max, q.goal, q.spent, q.base, q.least);
                q.r.get_mut(&(v, f)).unwrap().retain(|e| { let (b, u) = (e.bits + bs.0, e.run + sp + bs.1); if goal == Goal::Run { u <= cut } else { b <= max && 44.0 * (((b + 1) as f64 / 8.0).ceil() + 2.0).max(le) + u <= cut } }); q.base = (28, 0.0);
                let es = q.r[&(v, f)].clone(); if es.is_empty() { continue }
                // [#b v]
                for b in 0..NB { if AR[b as usize] == 1 { if let Some((o, c)) = self.call(b, &[v]) { let (nb, nr) = nd(b); for e in &es { q.put((o, f), e.bits + 4 + nb, e.run + STEP + nr + c, || ap(bi(b), e.t.clone())) } } } }
                // [g v], with g a name for #dropList with its number, or for a function
                for &h in g { let hit = match self.v[h as usize].clone() { Bi(b, mut p) => { p.push(v); let fk = self.facts(b, &p); self.call(b, &p).map(|x| (x, fk)) } Fun(k) if self.fns[k as usize].ar == 1 => self.callf(k, &[v]).map(|x| (x, 0)), _ => None };
                    if let Some(((o, c), fk)) = hit { for e in &es { q.put((o, f | fk), e.bits + 16, e.run + 2.0 * STEP + c, || ap(var(h), e.t.clone())) } } }
                // [#dropList n], as a value of its own
                if matches!(self.v[v as usize], I(_, 0 | 1)) { let k = self.id(Bi(DROP, vec![v]), 0); let (nb, nr) = nd(DROP); let fk = self.facts(DROP, &[v]); for e in &es { q.put((k, f | fk), e.bits + 4 + nb, e.run + STEP + nr, || ap(bi(DROP), e.t.clone())) } }
                for &(w, h) in &all { for (x, y, fx, fy) in [(v, w, f, h), (w, v, h, f)] {
                    // [#b x y]
                    for b in 0..NB { if AR[b as usize] == 2 { if let Some((o, c)) = self.call(b, &[x, y]) { let (nb, nr) = nd(b); let fk = f | h | self.facts(b, &[x, y]); let (xs, ys) = (q.r[&(x, fx)].clone(), q.r[&(y, fy)].clone());
                        for p in &xs { for z in &ys { q.put((o, fk), p.bits + z.bits + 8 + nb, p.run + z.run + 2.0 * STEP + nr + c, || ap(ap(bi(b), p.t.clone()), z.t.clone())) } } } } }
                    // (case x (\ _ [#k y]))
                    if let Some((a, b)) = self.parts(x) { for k in 0..NB { if AR[k as usize] == 2 { if let Some((o, c)) = self.call(k, &[y, b]) { let (nb, nr) = nd(k); let fk = f | h | self.facts(k, &[y, b]); let (xs, ys) = (q.r[&(x, fx)].clone(), q.r[&(y, fy)].clone());
                        for p in &xs { for z in &ys { q.put((o, fk), p.bits + z.bits + 14 + nb, p.run + z.run + 3.0 * STEP + nr + c, || case(&p.t, lam(8000 + a, ap(bi(k), z.t.clone())))) } } } } } }
                } }
                // (case v F) for a pair or a list, F a builtin or a name for a function, perhaps after dropping the first part
                if let Some((a, b)) = self.parts(v) {
                    let mut out: Vec<(Key, u32, f64, T)> = vec![];
                    for k in 0..NB { let (nb, nr) = nd(k); if AR[k as usize] == 2 { if let Some((o, c)) = self.call(k, &[a, b]) { out.push(((o, self.facts(k, &[a, b])), nb, nr + c, bi(k))) } } else if let Some((o, c)) = self.call(k, &[b]) { out.push(((o, 0), 4 + nb, STEP + nr + c, lam(8000, bi(k)))) } }
                    // (case v (\ a [#k u])) with u made from a: only a list can come second, so k builds or drops
                    if self.build > 0 && !self.dull(a) && !g.contains(&a) && self.deep { let ga = self.with(g, a); self.deep = false; let z = self.solve(&ga, spent); self.deep = true; for (&(u, fu), xs) in z.iter() { for k in [DROP, CONS, CDATA] { if let Some((o, c)) = self.call(k, &[u, b]) { let (nb, nr) = nd(k); let fk = fu | self.facts(k, &[u, b]); for x in xs { out.push(((o, fk), 8 + nb + x.bits, 2.0 * STEP + nr + c + x.run, lam(a, ap(bi(k), x.t.clone())))) } } } } self.memo.remove(&ga); }
                    for &h in g { match self.v[h as usize].clone() {
                        Bi(k, mut p) => { p.push(b); if let Some((o, c)) = self.call(k, &p) { out.push(((o, self.facts(k, &p)), 16, 2.0 * STEP + c, lam(8000, var(h)))) } }
                        Fun(k) => if self.fns[k as usize].ar == 2 { if let Some((o, c)) = self.callf(k, &[a, b]) { out.push(((o, 0), 12, STEP + c, var(h))) } } else if let Some((o, c)) = self.callf(k, &[b]) { out.push(((o, 0), 16, 2.0 * STEP + c, lam(8000, var(h)))) }, _ => {} } }
                    for ((o, fo), bits, run, t) in out { for e in &es { q.put((o, f | fo), e.bits + 6 + bits, e.run + STEP + run, || case(&e.t, t.clone())) } }
                }
            }
        }
        let r = Rc::new(q.r); self.memo.insert(g.to_vec(), r.clone()); r
    }
    /// how far a value is from the datum: 0 it, 1 in Data, 2 a list or pair with that, 3 the option, 4 a list or pair with that, 5 the purpose, 6, 7 the context
    fn far(&self, i: Id) -> usize { match &self.v[i as usize] { By(1) | I(_, 3) => 0, DB(b) | DI(b) if matches!(self.v[*b as usize], By(1) | I(_, 3)) => 1, C(_, x) | DL(x) => x.iter().map(|&y| self.far(y)).min().map_or(99, |m| if m < 99 { m + 2 } else { 99 }), L(x) => x.iter().map(|&y| self.far(y)).min().map_or(99, |m| if m < 99 { m + 1 } else { 99 }), P(_, l) => self.far(*l), _ => 99 } }
    /// the least that must still be spent, with these names (and perhaps one value in hand) and these facts to find: (bits, run)
    fn left(&self, g: &[Id], v: Option<Id>, need: u8) -> (u32, f64) {
        if need & (L_ | G_) == 0 { return if need == 0 { (10, STEP) } else { (32, 3.0 * STEP) } } let all = || g.iter().copied().chain(v); let has = |f: &dyn Fn(&Val) -> bool| all().any(|i| f(&self.v[i as usize])); let fun = !self.fns.is_empty();
        // `case`, unit, the comparison, and a mention of both sides (one may be in hand)
        let (mut b, mut r) = (10 + 6 + 19 + 24, 7.0 * STEP + pr(28999., 1.)); if v.is_some() { b -= 12; r -= STEP } if let Some(i) = v { if let K(_) = self.v[i as usize] { return (16, 2.0 * STEP) } }
        let open = (15, 2.0 * STEP + pr(24588., 32.)); let out = (14, 3.0 * STEP); let add = |x: (u32, f64), shared: bool, b: &mut u32, r: &mut f64| { if !(shared && fun) { *b += x.0 } *r += x.1 };
        let data = |k: u8| -> bool { all().any(|i| match self.v[i as usize] { DB(b) | DI(b) => match self.v[b as usize] { By(x) => x == k, I(_, x) => x == 2 + k, _ => false }, _ => false }) };
        if !self.num && !has(&|x| *x == By(2)) { add((15, 2.0 * STEP + pr(270652. + 22588. * self.words, 4.)), false, &mut b, &mut r); if !has(&|x| *x == By(0)) { add((15, 2.0 * STEP + pr(20142., 32.)), true, &mut b, &mut r); if !data(0) { add(out, true, &mut b, &mut r) } } }
        if self.num && !data(0) && !has(&|x| matches!(x, I(_, 2))) { add(out, true, &mut b, &mut r) }
        let far = all().map(|i| self.far(i)).min().unwrap_or(99).min(7); // with constructors the comparison can be made on the option or above, but then only by equalsData, which runs dearer than equalsByteString (at least 8 words)
        let mut low = 0.0; for l in 1..=far { let x = match l { 1 => if self.num { (0, 0.0) } else { (15, 2.0 * STEP + pr(11183., 32.)) }, 3 | 5 | 7 => open, _ => out }; if self.build > 0 && l < 5 { low += x.1 } else { add(x, true, &mut b, &mut r) } }
        r += low.min(if self.num { 0.0 } else { pr(898148. + 27279. * 8. - 28999., 0.) });
        (b, r)
    }
    /// whole programs that open, cheapest first: (price, bits, run, term). Dijkstra over (names in scope, facts still to find)
    fn best(&mut self, c: Id, fun: Option<(Id, u32)>) -> Vec<(f64, u32, f64, T)> {
        #[derive(Clone)] enum Sp { Start, Case(T, Id, Id), Let(T, Id), Test(T, usize) }
        struct Lb { g: Vec<Id>, need: u8, bits: u32, run: f64, up: usize, sp: Sp, dead: bool }
        let mut s = vec![c]; let mut base = (28, 3.0 * STEP + pr(100., 100.)); if let Some((h, k)) = fun { s.push(h); base.0 += 8 + self.fns[k as usize].bits; base.1 += 3.0 * STEP } s.sort();
        let mut lb: Vec<Lb> = vec![Lb { g: s.clone(), need: self.need, bits: base.0, run: base.1, up: 0, sp: Sp::Start, dead: false }]; let mut at: HashMap<(Vec<Id>, u8), Vec<usize>> = HashMap::new(); at.insert((s, self.need), vec![0]);
        let mut hp = std::collections::BinaryHeap::new(); hp.push((std::cmp::Reverse(((base.1 * 1e4) as u64, base.0)), 0usize)); let mut o = vec![];
        while let Some((_, i)) = hp.pop() {
            if lb[i].dead { continue } self.spent += 1; let (g, need, bits, run) = (lb[i].g.clone(), lb[i].need, lb[i].bits, lb[i].run);
            if need == 0 { let mut t = Rc::new(Tm::Unit); let mut j = i; loop { t = match &lb[j].sp { Sp::Start => break, Sp::Case(s, a, b) => case(s, lam(*a, lam(*b, t))), Sp::Let(s, v) => ap(lam(*v, t), s.clone()), Sp::Test(s, n) => { let mut b: Vec<T> = (0..*n).map(|_| Rc::new(Tm::Err)).collect(); b.push(t); Rc::new(Tm::Case(s.clone(), b)) } }; j = lb[j].up }
                if let Some((h, k)) = fun { let z = &self.fns[k as usize]; let mut b = z.t.clone(); for p in z.params.iter().rev() { b = lam(*p, b) } t = ap(lam(h, t), b) }
                let (bits, run) = (bits + 10, run + STEP); let p = if self.goal == Goal::Run { run } else { self.price(bits, run) }; o.push((p, bits, run, lam(c, t))); continue }
            let ex = self.solve(&g, run); let mut keys: Vec<Key> = ex.keys().copied().collect(); keys.sort();
            for (v, f) in keys { for e in &ex[&(v, f)] { let mut to: Vec<(Vec<Id>, u8, u32, f64, Sp)> = vec![]; let nf = need & !f;
                match self.v[v as usize] { K(k) => { let sk = if k & 16 != 0 { 0 } else { 1 }; if nf & k != 0 { to.push((g.clone(), nf & !k, 6 + 5 * sk as u32, STEP, Sp::Test(e.t.clone(), sk))) } } I(1, 1) if nf & TAG != 0 => to.push((g.clone(), nf & !TAG, 11, STEP, Sp::Test(e.t.clone(), 1))), _ => {} }
                if let Some((a, b)) = self.parts(v) { let gb = self.with(&self.with(&g, a), b); if gb != g { to.push((gb, nf, 14, 3.0 * STEP, Sp::Case(e.t.clone(), a, b))) } }
                if self.lets && !self.dull(v) && !matches!(self.v[v as usize], I(..)) { let gb = self.with(&g, v); if gb != g { to.push((gb, nf, if self.letrun == 0.0 { 4 } else { 8 }, STEP + self.letrun, Sp::Let(e.t.clone(), v))) } }
                for (gb, nd, b, r, sp) in to { let (b, r) = (bits + e.bits + b, run + e.run + r); let l = self.left(&gb, None, nd); if gb.len() > self.cap + 1 + fun.is_some() as usize || self.over(b + l.0, r + l.1) { continue }
                    let key = (gb.clone(), nd); let c = at.entry(key).or_default(); if c.iter().any(|&j| lb[j].run <= r + 1e-7 && (self.goal == Goal::Run && lb[j].run < r - 1e-7 || lb[j].bits <= b)) { continue }
                    c.retain(|&j| { let kill = lb[j].run >= r - 1e-7 && (lb[j].bits >= b || self.goal == Goal::Run); if kill { lb[j].dead = true } !kill }); c.push(lb.len()); hp.push((std::cmp::Reverse(((r * 1e4) as u64, b)), lb.len())); lb.push(Lb { g: gb, need: nd, bits: b, run: r, up: i, sp, dead: false }) }
            } }
        }
        o.sort_by(|a, b| a.0.total_cmp(&b.0)); o
    }
    fn price(&self, bits: u32, run: f64) -> f64 { 44.0 * (((bits + 1) as f64 / 8.0).ceil() + 2.0).max(self.least) + run }
    fn over(&self, bits: u32, run: f64) -> bool { if self.goal == Goal::Run { run > self.cut } else { bits > self.max || self.price(bits, run) > self.cut } }
}
fn show(t: &T) -> String { match &**t { Tm::Var(i) => format!("x{i}"), Tm::Lam(i, b) => format!("(\\ x{i} {})", show(b)), Tm::App(f, x) => format!("[{} {}]", show(f), show(x)), Tm::Case(s, b) => format!("(case {}{})", show(s), b.iter().map(|x| " ".to_string() + &show(x)).collect::<String>()), Tm::Bi(b) => format!("#{}", NAME[*b as usize]), Tm::Int(i) => i.to_string(), Tm::Unit => "unit".into(), Tm::Nil => "nil".into(), Tm::Err => "error".into() } }
/// bodies for a function used more than once: pipelines of at most `len` steps from its last parameter. (parameters, bits with its lambdas, body)
fn bodies(len: usize) -> Vec<(u8, u32, T)> {
    let mut lv: Vec<(u32, T, u8)> = vec![(12, var(9000), 0)]; let mut o = vec![]; // what it is so far: 0 unknown, 1 pair, 2 list, 3 Data, 4 bytes or number
    for _ in 0..len { let mut n: Vec<(u32, T, u8)> = vec![]; for (b, t, k) in &lv { let mut q = |bits: u32, t: T, k: u8| n.push((b + bits, t, k)); let k = *k;
            if k == 0 || k == 3 { q(15, ap(bi(UNC), t.clone()), 1); q(15, ap(bi(UNB), t.clone()), 4); q(15, ap(bi(UNI), t.clone()), 4) }
            if k == 0 || k == 2 { q(19, ap(bi(HD), t.clone()), 3); q(19, ap(bi(TL), t.clone()), 2); for i in 1..3 { q(41, ap(ap(bi(DROP), Rc::new(Tm::Int(i))), t.clone()), 2) } }
            if k < 3 { q(25, case(t, lam(8001, bi(HD))), 3); q(25, case(t, lam(8001, bi(TL))), 2) }
            if k < 2 { q(21, case(t, bi(DROP)), 2) } }
        for (b, t, _) in &n { o.push((1, b + 4, t.clone())); o.push((2, b + 8, t.clone())) } lv = n }
    o
}
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect(); let val = |k: &str| a.iter().position(|x| x == k).map(|i| a[i + 1].clone()); let get = |k: &str, d: usize| val(k).map_or(d, |x| x.parse().unwrap()); let has = |k: &str| a.iter().any(|x| x == k);
    let mk = || { let mut w = W::new(a[0] == "warm-up"); w.cap = get("--cap", 2); w.build = get("--build", 0) as u8; w.tx = has("--tx"); if has("--tag") { w.need |= TAG } w.lets = !has("--nolet");
        w.goal = if val("--goal").as_deref() == Some("run") { Goal::Run } else { Goal::Price }; w.cut = val("--beat").map_or(1e9, |x| x.parse::<f64>().unwrap()); w.max = get("--max", 9999) as u32; w.least = get("--least", 0) as f64; if has("--cheaplet") { w.letrun = 0.0 } w };
    let t0 = std::time::Instant::now();
    if has("--fn") {
        let mut top: Vec<(f64, u32, f64, String)> = vec![]; let (mut tried, mut made) = (0, 0);
        for (ar, bits, t) in bodies(get("--len", 4)) { made += 1; let mut w = mk(); let c = w.ctx(); let params = if ar == 1 { vec![9000] } else { vec![8000, 9000] }; w.fns.push(Fnn { ar, bits, t, params, res: HashMap::new() }); let h = w.id(Fun(0), 0); 
            // it must work on two different values at least, or it isn't worth a name
            let mut seen = vec![c]; let mut i = 0; while i < seen.len() { let x = seen[i]; i += 1; for b in [HD, TL, UNC, SND, UNB, UNI] { if let Some((o, _)) = w.call(b, &[x]) { if !seen.contains(&o) { seen.push(o) } } } }
            let mut ok = 0; for &x in &seen { let p = if ar == 1 { Some(vec![x]) } else { w.parts(x).map(|(p, q)| vec![p, q]) }; if let Some(p) = p { if w.callf(0, &p).is_some() { ok += 1 } } } if ok < 2 { continue }
            tried += 1; if let Some(b) = w.best(c, Some((h, 0))).into_iter().next() { top.push((b.0, b.1, b.2, show(&b.3))) } }
        top.sort_by(|a, b| a.0.total_cmp(&b.0)); println!("{made} bodies, {tried} that work on two values, {:.1}s", t0.elapsed().as_secs_f64()); for (p, b, r, s) in top.iter().take(get("--show", 5)) { println!("{p:.2} {b} bits, run {r:.2}: {s}") } return
    }
    let mut w = mk(); let c = w.ctx(); let b = w.best(c, None); println!("{} scopes, {} values, {:.1}s", w.memo.len(), w.v.len(), t0.elapsed().as_secs_f64()); for (p, b, r, t) in b.iter().take(get("--show", 5)) { println!("{p:.2} {b} bits, run {r:.2}: {}", show(t)) }
}
