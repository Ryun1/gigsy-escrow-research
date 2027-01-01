//! Reads a program into the graph by running it on unknown inputs: every let, helper and case binder disappears, and only values, tests and loops are left.
use crate::{graph::*, term::{*, N, K as Kc}}; use std::{collections::HashMap, rc::Rc};
type En = Rc<HashMap<u32, Val>>;
#[derive(Clone)] pub enum Val { C(Id), Clo(u32, T, En), If(Id, Vec<Val>), Lc(Id, Box<Val>, Box<Val>), Er, Con(u32, Vec<Val>) }
use Val::*;
pub struct Imp<'a> { pub g: &'a mut G, pub loops: Vec<(T, Vec<Id>, Id)>, pub fuel: u32, /** closed functions used more than once, left as they are: (name, its unknown, the function) */ pub given: Vec<(u32, Id, T)>, pub keep: bool }
fn selfcall(x: u32, b: &T) -> bool { match &b.n { N::A(f, a) if matches!((&f.n, &a.n), (N::V(p), N::V(q)) if *p == x && *q == x) => true, _ => kids(b).iter().any(|k| selfcall(x, k)) } }
impl<'a> Imp<'a> {
    pub fn new(g: &'a mut G) -> Self { Imp { g, loops: vec![], fuel: 200000, given: vec![], keep: false } }
    pub fn kind(&self, x: Id) -> u8 { self.k_(x, 0) }
    /// what a kept function gives back, read off its body
    fn gives(t: &T, args: usize) -> u8 { let mut t = t.clone(); let mut n = args; loop { match &t.clone().n { N::L(_, b) if n > 0 => { t = b.clone(); n -= 1 } _ => break } } if n > 0 { return 0 } let mut a = 0; let mut h = t.clone(); while let N::A(f, _) = &h.clone().n { a += 1; h = f.clone() } match &h.n { N::B(b) if a == AR[*b as usize] as usize => match b { 2 => 4, 3 | 17 | 30 => 2, 25 => 3, 0 | 1 | 7 | 18 | 19 => 0, _ => 7 }, _ => 0 } }
    fn k_(&self, x: Id, d: u32) -> u8 { if d > 20 { return 0 } let mut h = self.g.f(x); let mut a = 0; while let Some(n) = self.g.ns[h].iter().find(|n| n.op == Op::Ap) { h = self.g.f(n.ch[0]); a += 1; if a > 8 { break } } if a > 0 { if let Some(q) = self.given.iter().find(|q| self.g.f(q.1) == h) { return Self::gives(&q.2, a) } } for n in &self.g.ns[self.g.f(x)] { let k = match &n.op { Op::Kn(_) => 6, Op::Kx(i) => match self.g.ks[*i] { Kc::Nil => 2, Kc::B(_) => 7, _ => 9 }, Op::Sk(_) => 2, Op::If => n.ch[1..].iter().find(|c| **c != ERR).map_or(0, |c| self.k_(*c, d + 1)), Op::Ap => match self.g.part(x, 0) { Some((b, a)) if a.len() == AR[b as usize] as usize => match b { 0 if self.k_(a[0], d + 1) == 3 => 5, 0 => 1, 1 | 7 => self.k_(*a.last().unwrap(), d + 1), 2 => 4, 3 | 17 | 30 => 2, 25 => 3, 19 => if self.k_(a[0], d + 1) == 5 { 1 } else { 2 }, _ => 7 }, _ => 7 }, _ => 0 }; if k > 0 { return k } } 0 }
    /// a test that only one branch survives goes outside whatever uses the value
    fn out(&mut self, v: Val, f: &mut dyn FnMut(&mut Self, Val) -> Val) -> Val { match v { Er => Er, If(c, bs) if bs.iter().filter(|b| !matches!(b, Er)).count() == 1 => { let r = bs.into_iter().map(|b| if let Er = b { Er } else { self.out(b, f) }).collect(); If(c, r) } Lc(l, a, b) if matches!(*a, Er) != matches!(*b, Er) => { let mut go = |b: Val| if let Er = b { Er } else { self.out(b, f) }; let a = go(*a); let b = go(*b); Lc(l, Box::new(a), Box::new(b)) } v => f(self, v) } }
    pub fn quote(&mut self, v: Val) -> Id { match v { C(i) => i, Er => ERR, If(c, bs) => { let b = bs.into_iter().map(|b| self.quote(b)).collect(); self.g.cond(c, b) } Lc(l, a, b) => { let a = self.quote(*a); let b = self.quote(*b); self.g.lcase(l, a, b) } Clo(x, b, e) => self.abs(x, &b, &e), Con(i, vs) => { let c = vs.into_iter().map(|v| self.quote(v)).collect(); self.g.add(Op::Con(i), c) } } }
    fn abs(&mut self, x: u32, b: &T, e: &En) -> Id {
        let mut fr: Vec<Id> = vec![]; for v in free(b) { if v != x { let q = e[&v].clone(); let i = self.quote(q); fr.push(i) } }
        if let Some(l) = self.loops.iter().find(|l| Rc::ptr_eq(&l.0, b) && l.1 == fr) { return l.2 }
        let mut m = (**e).clone(); let mut ps = vec![]; let mut x = x; let mut t = b.clone(); loop { let s = self.g.skolem(); ps.push(s); m.insert(x, C(s)); match &t.clone().n { N::L(y, c) => { x = *y; t = c.clone() } _ => break } }
        let r = self.ev(&t, &Rc::new(m)); let r = self.quote(r); let i = self.g.add(Op::Abs(ps), vec![r]); self.loops.push((b.clone(), fr, i)); i
    }
    pub fn apply(&mut self, f: Val, a: Val) -> Val { match f {
        Er => Er, If(c, bs) => { let r = bs.into_iter().map(|b| self.apply(b, a.clone())).collect(); If(c, r) } Lc(l, p, q) => { let p = self.apply(*p, a.clone()); let q = self.apply(*q, a); Lc(l, Box::new(p), Box::new(q)) }
        C(i) => self.out(a, &mut |s, a| { let j = s.quote(a); C(s.g.ap(i, j)) }),
        Clo(x, b, e) => { if let Clo(_, c, _) = &a { if Rc::ptr_eq(&b, c) && selfcall(x, &b) { let i = self.abs(x, &b, &e); return C(self.g.ap(i, i)) } } self.out(a, &mut |s, a| { let mut m = (*e).clone(); m.insert(x, a); s.ev(&b, &Rc::new(m)) }) }
        Con(..) => Er } }
    pub fn ev(&mut self, t: &T, e: &En) -> Val { self.fuel = self.fuel.checked_sub(1).expect("the program doesn't unfold"); match &t.n {
        N::V(x) => e[x].clone(), N::L(x, b) => Clo(*x, b.clone(), e.clone()), N::A(f, a) => { if self.keep { if let (N::L(x, b), N::L(..)) = (&f.n, &a.n) { if a.sz > 6 && free(a).iter().all(|y| self.given.iter().any(|g| g.0 == *y)) && occurs(*x, b) > 1 && !selfcall(*x, b) { let i = match self.given.iter().find(|g| g.0 == *x) { Some(g) => g.1, None => { let i = self.g.skolem(); self.given.push((*x, i, a.clone())); i } }; let mut m = (**e).clone(); m.insert(*x, C(i)); return self.ev(b, &Rc::new(m)) } } } let f = self.ev(f, e); let a = self.ev(a, e); self.apply(f, a) }
        N::B(b) => C(self.g.bi(*b)), N::K(k) => C(self.g.k(k)), N::E => Er, N::S(i, es) => { let v = es.iter().map(|x| self.ev(x, e)).collect(); Con(*i, v) }
        N::C(s, bs) => { let s = self.ev(s, e); self.out(s, &mut |m, s| { if let Con(i, vs) = s { let Some(b) = bs.get(i as usize) else { return Er }; let mut r = m.ev(b, e); for v in vs { r = m.apply(r, v) } return r }
            let i = m.quote(s); if let Some(n) = m.g.constant(i) { return bs.get(n as usize).map_or(Er, |b| m.ev(b, e)) } let r = m.ev(&bs[0], e);
            match m.kind(i) { 2 | 3 => { let (h, t) = (m.g.b1(0, i), m.g.b1(1, i)); let r = m.apply(r, C(h)); let r = m.apply(r, C(t)); let n = if bs.len() > 1 { m.ev(&bs[1], e) } else { Er }; Lc(i, Box::new(r), Box::new(n)) } 4 | 5 => { let (h, t) = (m.g.b1(18, i), m.g.b1(19, i)); let r = m.apply(r, C(h)); m.apply(r, C(t)) } _ => { let mut v = vec![r]; for b in &bs[1..] { v.push(m.ev(b, e)) } If(i, v) } } }) }
        _ => panic!("force or delay") } }
}
/// the program's goal for the context: (context, goal), and the class of each kept function
pub fn import(m: &mut Imp, t: &T) -> (Id, Id, Vec<(Id, Id)>) { let c = m.g.skolem(); let f = m.ev(t, &Rc::new(HashMap::new())); let r = m.apply(f, C(c)); let r = m.quote(r); let gv = m.given.clone(); let mut e = HashMap::new(); let mut o = vec![]; for (x, i, d) in gv { let v = m.ev(&d, &Rc::new(e.clone())); let q = m.quote(v); o.push((i, q)); e.insert(x, C(i)); } (c, r, o) }
