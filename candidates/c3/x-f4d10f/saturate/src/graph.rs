//! A small e-graph whose classes are VALUES (or goals), not pieces of code. There are no lets in it: a variable, a case binder and an inlined copy of a term are the same class. Which values get a name, and how, is decided by extract.rs.
use crate::term::K; use std::collections::HashMap;
pub type Id = usize;
#[derive(Clone, PartialEq, Eq, Hash, Debug, PartialOrd, Ord)]
pub enum Op { Bi(u8), Ap, Kn(i64), Kx(usize), Sk(u32), Abs(Vec<Id>), Con(u32), If, LC, Err, Junk }
#[derive(Clone, PartialEq, Eq, Hash, Debug, PartialOrd, Ord)]
pub struct Nod { pub op: Op, pub ch: Vec<Id> }
#[derive(Default, Clone)]
pub struct G { uf: Vec<Id>, pub ns: Vec<Vec<Nod>>, memo: HashMap<Nod, Id>, pub ks: Vec<K>, pub dirty: bool, sk: u32 }
pub const JUNK: Id = 0; pub const ERR: Id = 1;
impl G {
    pub fn new() -> G { let mut g = G::default(); g.add(Op::Junk, vec![]); g.add(Op::Err, vec![]); g }
    pub fn from(ns: Vec<Vec<Nod>>, ks: Vec<K>) -> G { let mut g = G { uf: (0..ns.len()).collect(), ns, ks, ..Default::default() }; for x in 0..g.uf.len() { for n in g.ns[x].clone() { g.memo.insert(n, x); } } g }
    pub fn len(&self) -> usize { self.uf.len() }
    pub fn f(&self, mut x: Id) -> Id { while self.uf[x] != x { x = self.uf[x] } x }
    pub fn canon(&self, n: &Nod) -> Nod { Nod { op: match &n.op { Op::Abs(p) => Op::Abs(p.iter().map(|x| self.f(*x)).collect()), o => o.clone() }, ch: n.ch.iter().map(|x| self.f(*x)).collect() } }
    pub fn look(&self, op: Op, ch: Vec<Id>) -> Option<Id> { self.memo.get(&self.canon(&Nod { op, ch })).map(|x| self.f(*x)) }
    pub fn add(&mut self, op: Op, ch: Vec<Id>) -> Id { let n = self.canon(&Nod { op, ch }); if let Some(x) = self.memo.get(&n) { return self.f(*x) } let i = self.uf.len(); self.uf.push(i); self.ns.push(vec![n.clone()]); self.memo.insert(n, i); self.dirty = true; i }
    pub fn union(&mut self, a: Id, b: Id) -> bool { let (a, b) = (self.f(a), self.f(b)); if a == b { return false } let (a, b) = (a.min(b), a.max(b)); self.uf[b] = a; let v = std::mem::take(&mut self.ns[b]); self.ns[a].extend(v); self.dirty = true; true }
    pub fn rebuild(&mut self) { loop { let mut m: HashMap<Nod, Id> = HashMap::new(); let mut un = vec![]; for x in 0..self.len() { if self.f(x) != x { continue } let mut v: Vec<Nod> = vec![]; for n in &self.ns[x] { let n = self.canon(n); if !v.contains(&n) { v.push(n) } } for n in &v { match m.get(n) { Some(y) if *y != x => un.push((*y, x)), _ => { m.insert(n.clone(), x); } } } self.ns[x] = v } self.memo = m; if un.is_empty() { return } for (a, b) in un { self.union(a, b); } } }
    pub fn ids(&self) -> Vec<Id> { (0..self.len()).filter(|x| self.f(*x) == *x).collect() }
    pub fn bi(&mut self, b: u8) -> Id { self.add(Op::Bi(b), vec![]) }
    pub fn ap(&mut self, f: Id, x: Id) -> Id { self.add(Op::Ap, vec![f, x]) }
    pub fn b1(&mut self, b: u8, x: Id) -> Id { let f = self.bi(b); self.ap(f, x) }
    pub fn b2(&mut self, b: u8, x: Id, y: Id) -> Id { let f = self.b1(b, x); self.ap(f, y) }
    pub fn int(&mut self, n: i64) -> Id { self.add(Op::Kn(n), vec![]) }
    pub fn k(&mut self, k: &K) -> Id { if let K::I(n) = k { return self.int(*n) } let i = match self.ks.iter().position(|x| x == k) { Some(i) => i, None => { self.ks.push(k.clone()); self.ks.len() - 1 } }; self.add(Op::Kx(i), vec![]) }
    pub fn skolem(&mut self) -> Id { self.sk += 1; let s = self.sk; self.add(Op::Sk(s), vec![]) }
    pub fn cond(&mut self, c: Id, mut b: Vec<Id>) -> Id { while b.len() > 2 && b.last() == Some(&ERR) { b.pop(); } while b.len() < 2 { b.push(ERR) } if b.iter().all(|x| *x == ERR) { return ERR } if let Some(n) = self.constant(c) { return *b.get(n as usize).unwrap_or(&ERR) } let mut ch = vec![c]; ch.extend(b); self.add(Op::If, ch) }
    pub fn lcase(&mut self, l: Id, c: Id, n: Id) -> Id { if c == ERR && n == ERR { return ERR } self.add(Op::LC, vec![l, c, n]) }
    /// can x be made without any of the unknowns p?
    pub fn free_of(&self, x: Id, p: &[Id]) -> bool { fn go(g: &G, x: Id, p: &[Id], seen: &mut Vec<Id>) -> bool { let x = g.f(x); if p.iter().any(|q| g.f(*q) == x) { return false } if seen.contains(&x) { return false } seen.push(x); let r = g.ns[x].iter().any(|n| n.op != Op::Junk && n.ch.iter().all(|c| go(g, *c, p, seen))); seen.pop(); r } go(self, x, p, &mut vec![]) }
    /// the branch a constant picks
    pub fn constant(&self, x: Id) -> Option<i64> { self.ns[self.f(x)].iter().find_map(|n| match n.op { Op::Kn(n) => Some(n), Op::Kx(i) => match self.ks[i] { K::B(b) => Some(b as i64), K::U => Some(0), _ => None }, _ => None }) }
    /// (builtin, arguments) if x is a builtin with some of its arguments
    pub fn part(&self, x: Id, d: u32) -> Option<(u8, Vec<Id>)> { if d > 4 { return None } self.ns[self.f(x)].iter().find_map(|n| match n.op { Op::Bi(b) => Some((b, vec![])), Op::Ap => { let (b, mut a) = self.part(n.ch[0], d + 1)?; if a.len() + 1 > crate::term::AR[b as usize] as usize { return None } a.push(n.ch[1]); Some((b, a)) } _ => None }) }
    /// all the ways x is a full call of a builtin
    pub fn calls(&self, x: Id) -> Vec<(u8, Vec<Id>)> { self.ns[self.f(x)].iter().filter_map(|n| if n.op == Op::Ap { let (b, mut a) = self.part(n.ch[0], 0)?; if a.len() + 1 != crate::term::AR[b as usize] as usize { return None } a.push(self.f(n.ch[1])); Some((b, a)) } else { None }).collect() }
    pub fn name(&self, x: Id) -> String { fn go(g: &G, x: Id, d: u32) -> String { let x = g.f(x); if d > 5 { return format!("#{x}") } let n = g.ns[x].iter().min_by_key(|n| match n.op { Op::Kn(_) | Op::Kx(_) | Op::Sk(_) | Op::Bi(_) | Op::Err => 0, _ => 1 }).unwrap(); let c = |i: usize| go(g, n.ch[i], d + 1);
        match &n.op { Op::Bi(b) => crate::term::BN[*b as usize].into(), Op::Kn(n) => n.to_string(), Op::Kx(i) => format!("{:?}", g.ks[*i]), Op::Sk(i) => format!("s{i}"), Op::Err => "ERR".into(), Op::Junk => "_".into(), Op::Ap => format!("[{} {}]", c(0), c(1)), Op::Abs(p) => format!("(FN {:?} #{})", p, n.ch[0]), o => format!("({:?}{})", o, n.ch.iter().map(|y| " ".to_string() + &go(g, *y, d + 1)).collect::<String>()) } }
        go(self, x, 0) }
}
