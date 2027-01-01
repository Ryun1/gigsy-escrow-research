//! lazy CASES PROGRAM.tok [options]: takes a function and every place that calls it out of a program at once and fills all the holes
//! again, together, on demand. The machine runs the scored transactions; a hole is only filled when the run gets to it, with every
//! production, and the run goes on from there (Brady's tree normal form for busy beavers; live holes as in Smyth). What the run costs so
//! far, the bits written so far and the pieces still to be placed bound the price from below. A search that ends has tried everything in its class.
//! --under P   only programs at P or less (default: 1 less than the start)     --secs S   for one group     --total S
//! --group K   only the k-th group    --u N   how far around each seed is opened    --rest F   a scored run costs at least F of what it did (0.9)
//! --drop N    pieces that may be left out     --bi a,b   builtins to try     --list   the groups only     --nokind
#[allow(dead_code)] mod m; #[allow(dead_code)] mod t;
use m::*; use t::{*, T}; use std::collections::{HashMap, HashSet, BTreeSet};
extern "C" { fn clock() -> u64; }
fn cpu() -> f64 { unsafe { clock() as f64 / 1e6 } }
const IGN: u8 = 255; const NONE: u32 = u32::MAX;
fn unique(t: &T, m: &mut Vec<(u8, u8)>, c: &mut u8) -> T {
    match t {
        T::V(s) => T::V(m.iter().rev().find(|p| p.0 == *s).unwrap().1),
        T::L(s, b) => { let n = *c; *c += 1; assert!(n < 200); m.push((*s, n)); let b = unique(b, m, c); m.pop(); T::L(n, Box::new(b)) }
        T::A(f, x) => { let f = unique(f, m, c); T::A(Box::new(f), Box::new(unique(x, m, c))) }
        T::C(s, b) => { let s = unique(s, m, c); T::C(Box::new(s), b.iter().map(|x| unique(x, m, c)).collect()) }
        T::S(i, b) => T::S(*i, b.iter().map(|x| unique(x, m, c)).collect()),
        _ => t.clone(),
    }
}
fn fv(t: &T) -> Vec<u8> { let mut o = vec![]; free(t, &mut vec![], &mut o); o }
fn scope(t: &T, p: &[usize]) -> Vec<u8> { let mut o = vec![]; let mut t = t; for &i in p { if let T::L(s, _) = t { o.push(*s) } t = kids(t)[i] } o }
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
fn load_constants(src: &str, db: &mut Db) {
    let hx = |x: &str| -> Vec<u8> { (0..x.len() / 2).map(|i| u8::from_str_radix(&x[2 * i..2 * i + 2], 16).unwrap()).collect() }; let mut w = src.split_whitespace(); let mut o: Vec<(String, Option<u32>, V)> = vec![];
    while let Some(k) = w.next() { let e = match k { "kn" => ("kn x".to_string(), None, V::L(0, 0)), "ky" => { let x = w.next().unwrap(); let y = hx(&x[1..]); (format!("ky {x}"), Some(y.len() as u32), V::By(db.bytes(y))) } "kd" => { let x = w.next().unwrap(); let y = hx(x); let i = db.cbor(&y, &mut 0); (format!("kd {x}"), Some(y.len() as u32), V::D(i)) } _ => continue }; if !o.iter().any(|z| z.0 == e.0) { o.push(e) } }
    *KT.write().unwrap() = o; let n = db.by.len(); db.sha.resize(n, NONE);
}
struct Judge { db: &'static Db, gs: Vec<G>, scored: usize, kill: Vec<usize>, mc: Mc, last: usize }
impl Judge {
    /// unfilled holes in h count as a failure
    fn ok(&mut self, p: &P, h: &[u32], root: u32, g: usize) -> bool { let mut all = true; for j in 0..self.gs[g].runs.len() { let c = self.gs[g].runs[j]; let s = self.mc.start(root, c); if !matches!(self.mc.run(p, self.db, h, 255, s), Out::Done(V::U)) { all = false; break } } all == self.gs[g].want }
    fn price(&mut self, p: &P, h: &[u32], root: u32) -> Option<f64> { let mut z = 0.0; for g in 0..self.scored { for j in 0..self.gs[g].runs.len() { let c = self.gs[g].runs[j]; let s = self.mc.start(root, c); if !matches!(self.mc.run(p, self.db, h, 255, s), Out::Done(V::U)) { return None } z += self.mc.cost() } } Some(z / self.scored as f64) }
    fn wrong(&mut self, p: &P, h: &[u32], root: u32) -> usize { (0..self.gs.len()).filter(|&g| !self.ok(p, h, root, g)).count() }
    fn right(&mut self, p: &P, h: &[u32], root: u32) -> bool {
        for i in 0..self.kill.len() { let g = self.kill[i]; if !self.ok(p, h, root, g) { self.last = g; if i > 8 { self.kill.swap(i, i / 2) } return false } }
        for g in 0..self.gs.len() { if !self.ok(p, h, root, g) { self.last = g; self.kill.insert(0, g); return false } } true }
}
struct Piece { t: T, id: u32, bits: i32, fv: Vec<u8>, /** holes inside, with the names bound above each inside the piece */ holes: Vec<(u8, Vec<u8>)> }
struct Open { roots: Vec<Vec<usize>>, at: Vec<Vec<usize>>, t: T, pieces: Vec<Piece>, nh: usize, lost: Vec<u8>, leaves: Vec<T>, args: Vec<T>, vars: Vec<u8>, lets: i32, /** cases taken apart by a case, and cases with two branches */ cc: i32, c2: i32, bits: i32, sc0: Vec<(u8, Vec<u8>)> }
/// takes the opened places out: each connected patch becomes a hole, and what hung below it a piece
fn carve(t: &T, at: &mut Vec<usize>, op: &BTreeSet<Vec<usize>>, o: &mut Open) -> T {
    if op.contains(at) { let h = o.nh as u8; o.nh += 1; o.roots.push(at.clone()); patch(t, at, op, o); return T::H(h) }
    let mut r = t.clone(); let n = kids(t).len(); for i in 0..n { at.push(i); let k = carve(kids(t)[i], at, op, o); at.pop(); *kid_mut(&mut r, i) = k } r
}
fn patch(t: &T, at: &mut Vec<usize>, op: &BTreeSet<Vec<usize>>, o: &mut Open) {
    o.at.push(at.clone()); if let T::L(s, _) = t { o.lost.push(*s) } if let T::A(_, x) = t { if matches!(**x, T::U | T::Bo(_) | T::I(_) | T::K(_)) { o.args.push((**x).clone()) } }
    if let T::C(_, b) = t { if b.len() == 2 { o.c2 += 1 } }
    let ks = kids(t); if ks.is_empty() { o.bits += bits(t, 0) as i32; if let T::V(s) = t { o.vars.push(*s) } else if !o.leaves.contains(t) { o.leaves.push(t.clone()) } return }
    o.bits += bits(t, 0) as i32 - ks.iter().map(|k| bits(k, 0) as i32).sum::<i32>();
    for (i, k) in ks.into_iter().enumerate() { at.push(i); if op.contains(at) || kids(k).is_empty() { patch(k, at, op, o) } else { let c = carve(k, at, op, o); let mut holes = vec![]; find_holes(&c, &mut vec![], &mut holes); if !o.pieces.iter().any(|p| p.t == c) { let b = bits(&c, 0) as i32; o.pieces.push(Piece { fv: fv(&c), t: c, id: 0, bits: b, holes }) } else { /* the same piece twice: it stays once, and may be used again for its bits */ } } at.pop(); }
}
fn find_holes(t: &T, sc: &mut Vec<u8>, o: &mut Vec<(u8, Vec<u8>)>) { match t { T::H(h) => o.push((*h, sc.clone())), T::L(s, b) => { sc.push(*s); find_holes(b, sc, o); sc.pop(); } _ => for k in kids(t) { find_holes(k, sc, o) } } }

struct S1<'a> { j: &'a mut Judge, p: P, h: [u32; 256], sc: Vec<Vec<u8>>, mcs: Vec<Mc>, w: Vec<(u32, usize)>, cap: Vec<u32>, pc: Vec<Piece>, used: Vec<u8>, root: u32, base: i32, placed: i32, unpl: i32, nunpl: i32, open: i32, drop: i32, names: Vec<u8>, bound: Vec<u8>, /** fresh names given out, and how many there are */ nfr: u8, maxfr: u8, /** uses still owed to a name: one for a parameter, two for a let */ need: [i32; 256], owed: i32, lets: i32, cc: i32, c2: i32, /** parameters that nothing reads */ ig: i32, /** least bits of each open hole */ mn: Vec<i32>, /** arguments written right after a hole */ wt: Vec<u8>, bis: Vec<u8>, cons: Vec<T>, lim: f64, rest: f64, /** each scored run now: what the kept parts cost, and the steps in the opened places */ was: Vec<(f64, f64)>, gr: f64, end: f64, nodes: u64, peek: u64, late: bool, found: Vec<(f64, u32, String)>, seen: HashSet<String>, nsc: usize, /** names and builtins that weren't in the opened places: how many more uses are allowed */ far: i32, near: Vec<bool>, nearb: Vec<u8>, nearc: Vec<T>, refu: Vec<usize>, blob: i32, done: u64 }
impl<'a> S1<'a> {
    fn lb_bits(&self) -> i32 {
        let un = self.names.iter().zip(&self.bound).filter(|x| *x.1 == 0).count() as i32; let mut fill = self.nunpl + self.owed; let mut z = [0i32; 3];
        for i in 0..self.mn.len() { if self.h[i] == NONE { z[match self.mn[i] { 12 => 0, 10 => 1, _ => 2 }] += 1 } }
        let mut t = self.base + self.placed + self.unpl + 12 * self.owed + 4 * un; for (n, c) in z.iter().zip([12, 10, 4]) { let k = fill.min(*n); fill -= k; t += (n - k) * c } if self.open == 0 && fill > 0 && self.drop == 0 { t += 9999 } t
    }
    /// every name that is owed a use can still get it
    fn payable(&self) -> bool { if self.owed == 0 { return true } let far = self.nunpl > 0 && (0..self.pc.len()).any(|i| self.used[i] == 0 && !self.pc[i].holes.is_empty()); if far { return true } for f in 200..200 + self.nfr as usize { if self.need[f] > 0 { let mut n = 0; for i in 0..self.sc.len() { if self.h[i] == NONE && self.sc[i].contains(&(f as u8)) { n += 1; break } } if n == 0 { return false } } } true }
    /// least cost of the scored runs from the i-th on, none of them begun
    fn later(&self, i: usize) -> f64 { self.was[i.min(self.nsc)..].iter().map(|x| x.0 * self.rest + x.1 * self.gr * 6.92).sum() }
    fn dear(&self, sum: f64) -> bool { award((self.lb_bits() + 24 - self.blob).max(0) as u32, sum / self.j.scored as f64) > self.lim }
    /// least cost of the scored runs when machine d stands somewhere in run w
    fn least(&self, d: usize, w: usize, acc: f64) -> f64 { if w >= self.nsc { return acc } let m = &self.mcs[d]; let mut due = -self.nunpl; for i in 0..self.mn.len() { due += (self.mn[i] >= 10 && self.h[i] == NONE) as i32 } let due = due.max(0) as f64 * 6.92; acc + (m.cost() + due).max(self.was[w].0 * self.rest + m.glue as f64 * 6.92 + due) + self.later(w + 1) }
    fn go(&mut self, mut d: usize, mut w: usize, mut acc: f64, mut st: S) {
        let mut own = false; let mut since = 0;
        loop {
            let cap = if w < self.nsc { let b = award((self.lb_bits() + 24 - self.blob).max(0) as u32, 0.0); let later = self.later(w + 1); (((self.lim - b) * self.j.scored as f64 - acc - later) / 6.92).max(0.0) as u32 + 2 } else { self.cap[w] };
            let mc = &mut self.mcs[d]; if mc.steps >= cap { return } mc.lim = cap - mc.steps; let out = mc.run(&self.p, self.j.db, &self.h, 255, st);
            match out {
                Out::Fail => return, Out::Hole(r, e, k) => { self.expand(d, w, acc, r, e, k); return }
                Out::Done(V::U) => {
                    if w < self.nsc { acc += self.mcs[d].cost(); if self.dear(acc + self.later(w + 1)) { return } }
                    w += 1;
                    if w >= self.nsc { since += 1 } if w >= self.nsc && (!own && w == self.nsc || since == 25) { if self.nunpl > self.drop && self.open == 0 { return } let n = if since == 25 { self.refu.len() } else { 12 }; for i in 0..n.min(self.refu.len()) { let g = self.refu[i]; if !self.j.ok(&self.p, &self.h, self.root, g) { if i > 0 { self.refu.swap(i, i / 2) } return } } }
                    if w >= self.nsc && self.open == 0 || w == self.w.len() { self.finish(); return }
                    if !own { own = true; d += 1; if self.mcs.len() <= d { let mut m = Mc::new(); m.km = self.mcs[0].km.clone(); m.gl = self.mcs[0].gl; self.mcs.push(m) } }
                    let c = self.w[w].0; st = self.mcs[d].start(self.root, c);
                }
                _ => return,
            }
        }
    }
    fn finish(&mut self) {
        self.done += 1; if self.nunpl > self.drop { return }
        if !self.j.right(&self.p, &self.h, self.root) { let g = self.j.last; if !self.j.gs[g].want && !self.refu.contains(&g) { self.refu.insert(0, g) } return }
        let t = self.term(self.root); let b = bits(&t, 24); let Some(rt) = self.j.price(&self.p, &self.h, self.root) else { return }; let a = award(b, rt); if a > self.lim + 1e-6 { return }
        let s = show(&norm(&t, &mut vec![])); if self.seen.insert(s.clone()) { if self.found.iter().all(|f| a < f.0 - 0.004) { println!("  BEST {a:.2} {b} bits: {s}") } self.found.push((a, b, s)) }
    }
    fn peekt(&self, i: u32) -> T { match self.p.o[i as usize] { Op::Hole(r) => { let x = self.h[r as usize]; if x == NONE { T::H(r) } else if let Some(q) = self.pc.iter().position(|q| q.id == x) { let ks: Vec<T> = self.pc[q].holes.iter().filter(|z| self.h[z.0 as usize] != NONE).map(|z| self.peekt(self.h[z.0 as usize])).collect(); T::S(q as u8, ks) } else { self.peekt(x) } } Op::Lam(s, b) => T::L(s, Box::new(self.peekt(b))), Op::App(f, x) => T::A(Box::new(self.peekt(f)), Box::new(self.peekt(x))), Op::Case(s, b, n) => T::C(Box::new(self.peekt(s)), (0..n as u32).map(|j| self.peekt(self.p.bl[(b + j) as usize])).collect()), _ => self.term(i) } }
    fn term(&self, i: u32) -> T { match self.p.o[i as usize] { Op::Hole(r) => { let x = self.h[r as usize]; if x == NONE { T::E } else { self.term(x) } } Op::Lam(s, b) => T::L(s, Box::new(self.term(b))), Op::App(f, x) => T::A(Box::new(self.term(f)), Box::new(self.term(x))), Op::Case(s, b, n) => T::C(Box::new(self.term(s)), (0..n as u32).map(|j| self.term(self.p.bl[(b + j) as usize])).collect()), Op::Cons(t, b, n) => T::S(t, (0..n as u32).map(|j| self.term(self.p.bl[(b + j) as usize])).collect()), _ => get(&self.p, i, &[]) } }
    /// fill hole r with op, which has `kids` new holes, and go on
    fn put(&mut self, d: usize, w: usize, acc: f64, r: u8, e: u32, k: u32, b: i32, id: u32) {
        self.nodes += 1; if self.peek > 0 && self.nodes % self.peek == 0 { self.h[r as usize] = id; let t = self.peekt(self.root); self.h[r as usize] = NONE; println!("    .. run {w}, step {}, bits {}: {}", self.mcs[d].steps, self.lb_bits(), show(&t)) } if self.nodes & 1023 == 0 && cpu() > self.end { self.late = true }
        self.placed += b; self.open -= 1; self.h[r as usize] = id;
        let run = self.least(d, w, acc);
        if !self.dear(run) && self.payable() { let m = &mut self.mcs[d]; let (ck, s, c, me, g) = (m.ck(), m.steps, m.cpu, m.mem, m.glue); self.go(d, w, acc, S::Ev(id, e, k)); let m = &mut self.mcs[d]; m.back(ck); m.steps = s; m.cpu = c; m.mem = me; m.glue = g }
        self.h[r as usize] = NONE; self.placed -= b; self.open += 1;
    }
    fn hole(&mut self, sc: Vec<u8>, mn: i32, wt: u8) -> u32 { let n = self.sc.len(); assert!(n < 250); self.sc.push(sc); self.mn.push(mn); self.wt.push(wt); self.open += 1; self.p.o.push(Op::Hole(n as u8)); self.p.o.len() as u32 - 1 }
    fn undo(&mut self, m: (usize, usize, usize, i32)) { self.p.o.truncate(m.0); self.p.bl.truncate(m.1); self.sc.truncate(m.2); self.mn.truncate(m.2); self.wt.truncate(m.2); self.open = m.3 }
    fn mark(&self) -> (usize, usize, usize, i32) { (self.p.o.len(), self.p.bl.len(), self.sc.len(), self.open) }
    fn expand(&mut self, d: usize, w: usize, acc: f64, r: u8, e: u32, k: u32) {
        let sc = self.sc[r as usize].clone(); let mk = self.mark(); let wt = self.wt[r as usize]; let lw = wt.saturating_sub(1);
        // what the value is for: 0 taken apart, 1 called with an argument still to come, 2 called with one that's there, 3 an argument, 4 the answer
        let (use_, bi) = match self.mcs[d].fr[k as usize] { Fr::Case(..) => (0, None), Fr::Arg(..) => (1, None), Fr::A1(..) | Fr::A2(..) => (2, None), Fr::Fun(f, _) => (3, if let V::Bi(b, ..) = f { Some(b) } else { None }), Fr::Halt => (4, None), _ => (3, None) };
        let fun_ok = match use_ { 1 | 2 => true, 3 => bi.map_or(true, |b| b == 21 || b == 22), _ => false };
        macro_rules! stop { () => { if self.late { return } } }
        // pieces
        for i in 0..self.pc.len() {
            if self.used[i] > 0 && !self.pc[i].holes.is_empty() || self.used[i] > 1 || !self.pc[i].fv.iter().all(|s| sc.contains(s)) { continue }
            if !fun_ok && matches!(self.pc[i].t, T::L(..)) { continue }
            let first = self.used[i] == 0; let b = self.pc[i].bits; let hs = self.pc[i].holes.clone(); let mut old = vec![]; for (h, inner) in &hs { old.push(std::mem::take(&mut self.sc[*h as usize])); let mut s = sc.clone(); s.extend(inner); self.sc[*h as usize] = s }
            self.used[i] += 1; if first { self.unpl -= b; self.nunpl -= 1 } let id = self.pc[i].id; self.put(d, w, acc, r, e, k, b, id); if first { self.unpl += b; self.nunpl += 1 } self.used[i] -= 1;
            for ((h, _), o) in hs.iter().zip(old) { self.sc[*h as usize] = o } stop!();
        }
        // names; one hidden by an inner name of the same symbol can't be meant
        for i in 0..sc.len() { let s = sc[i]; if s == IGN || sc[i + 1..].contains(&s) { continue } let f = !self.near[s as usize] as i32; if f > self.far { continue } self.far -= f; let pay = self.need[s as usize] > 0; self.need[s as usize] -= 1; if pay { self.owed -= 1 } self.p.o.push(Op::Var(s)); let id = mk.0 as u32; self.put(d, w, acc, r, e, k, 12, id); self.undo(mk); self.need[s as usize] += 1; if pay { self.owed += 1 } self.far += f; stop!(); }
        // constants
        for i in 0..self.cons.len() { let c = self.cons[i].clone(); let ok = match use_ { 4 => c == T::U, 3 => true, _ => false }; if !ok { continue } let fa = (use_ == 3 && !self.nearc.contains(&c)) as i32; if fa > self.far { continue } self.far -= fa; let b = bits(&c, 0) as i32; let id = add(&mut self.p, &c); self.put(d, w, acc, r, e, k, b, id); self.undo(mk); self.far += fa; stop!(); }
        if fun_ok { for i in 0..self.bis.len() { let b = self.bis[i]; let f = !self.nearb.contains(&b) as i32; if f > self.far { continue } self.far -= f; self.p.o.push(Op::Bi(b)); self.put(d, w, acc, r, e, k, 11 + 4 * FO[b as usize] as i32, mk.0 as u32); self.undo(mk); self.far += f; stop!(); } }
        // case with one branch or two
        for n in 1..=2usize { let f = (use_ == 0 && self.cc == 0) as i32 + (n == 2 && self.c2 == 0) as i32; if f > self.far { continue } let old = (self.far, self.cc, self.c2); self.far -= f; if use_ == 0 && self.cc > 0 { self.cc -= 1 } if n == 2 && self.c2 > 0 { self.c2 -= 1 } let s = self.hole(sc.clone(), 12, 0); let mut br = vec![]; for _ in 0..n { br.push(self.hole(sc.clone(), 4, 0)) } let st = self.p.bl.len() as u32; self.p.bl.extend(&br); self.p.o.push(Op::Case(s, st, n as u8)); let id = self.p.o.len() as u32 - 1; self.put(d, w, acc, r, e, k, 5 + n as i32, id); self.undo(mk); (self.far, self.cc, self.c2) = old; stop!(); }
        { let f = self.hole(sc.clone(), 12, wt + 1); let x = self.hole(sc.clone(), 10, 0); self.p.o.push(Op::App(f, x)); let id = self.p.o.len() as u32 - 1; self.put(d, w, acc, r, e, k, 4, id); self.undo(mk); stop!(); }
        if fun_ok {
            if wt > 0 { if self.lets == 0 { return } self.lets -= 1 }
            for i in 0..self.names.len() { let s = self.names[i]; if sc.contains(&s) { continue } let mut c = sc.clone(); c.push(s); self.bound[i] += 1; let b = self.hole(c, 4, lw); self.p.o.push(Op::Lam(s, b)); let id = self.p.o.len() as u32 - 1; self.put(d, w, acc, r, e, k, 4, id); self.undo(mk); self.bound[i] -= 1; stop!(); }
            if self.nfr < self.maxfr { let s = 200 + self.nfr; self.nfr += 1; let n = if wt > 0 { 2 } else { 1 }; self.need[s as usize] = n; self.owed += n; let mut c = sc.clone(); c.push(s); let b = self.hole(c, 4, lw); self.p.o.push(Op::Lam(s, b)); let id = self.p.o.len() as u32 - 1; self.put(d, w, acc, r, e, k, 4, id); self.undo(mk); self.owed -= n; self.need[s as usize] = 0; self.nfr -= 1; stop!(); }
            if wt == 0 && self.ig > 0 { self.ig -= 1; let b = self.hole(sc.clone(), 4, lw); self.p.o.push(Op::Lam(IGN, b)); let id = self.p.o.len() as u32 - 1; self.put(d, w, acc, r, e, k, 4, id); self.undo(mk); self.ig += 1; stop!(); }
            if wt > 0 { self.lets += 1 }
        }
    }
}

/// names that ever hold the same function, from real runs, with that function; and the kinds each name held
fn flows(j: &mut Judge, p: &P, root: u32) -> (HashMap<u32, BTreeSet<u8>>, Vec<u32>) {
    let mut f: HashMap<u32, BTreeSet<u8>> = HashMap::new(); let mut km = vec![0u32; 256]; let yes: Vec<usize> = (0..j.gs.len()).filter(|&g| j.gs[g].want).collect();
    for g in yes { for r in 0..j.gs[g].runs.len() { let c = j.gs[g].runs[r]; let s = j.mc.start(root, c); j.mc.run(p, j.db, &[], 0, s); for i in 1..j.mc.env.len() { let c = j.mc.env[i]; if c.s == IGN { continue } km[c.s as usize] |= j.mc.kind(j.db, c.v); if let V::Clo(t, _) = c.v { f.entry(t).or_default().insert(c.s); } } } } (f, km)
}
/// is the function at q called with an argument that's written right there?
fn waits(t: &T, q: &[usize]) -> bool { let mut n = 0i32; let mut q = q.to_vec(); while let Some(i) = q.pop() { match t::at(t, &q) { T::A(..) if i == 0 => n += 1, T::L(..) => n -= 1, T::C(..) if i > 0 => return n > 0, _ => return n > 0 } if n > 0 { return true } } false }
/// wrong programs made from a right one by two breaks in places apart, each wrong by itself, that still open the scored runs and save 8 to 80 bits together
fn damage(j: &mut Judge, p0: &T, seed: u64, count: usize) {
    let whole = bits(p0, 0) as i32; let mut one: Vec<(Vec<usize>, T, i32)> = vec![]; let mut ps = vec![]; paths(p0, &mut vec![], &mut ps);
    let state = |j: &mut Judge, t: &T| -> (bool, bool) { let mut p = P::default(); let r = add(&mut p, t); j.mc.lim = 3000; let ok = j.price(&p, &[], r).is_some(); let wrong = ok && !j.right(&p, &[], r); j.mc.lim = 6000; (ok, wrong) };
    for q in &ps { let n = t::at(p0, q).clone(); let sc = scope(p0, q); let mut new: Vec<T> = vec![]; let mut sub = vec![]; paths(&n, &mut vec![], &mut sub); for r in sub { if r.is_empty() { continue } let d = t::at(&n, &r).clone(); if fv(&d).iter().all(|s| sc.contains(s)) && !new.contains(&d) { new.push(d) } } for &v in &sc { if !new.contains(&T::V(v)) { new.push(T::V(v)) } } if let T::C(s, b) = &n { if b.len() == 2 { new.push(T::C(s.clone(), vec![b[0].clone()])) } }
        for d in new { let t = put(p0, q, d.clone()); let sv = whole - bits(&t, 0) as i32; if sv < 1 || sv > 45 { continue } if state(j, &t) == (true, true) { one.push((q.clone(), d, sv)) } } }
    let mut z = seed.wrapping_mul(0x9E3779B97F4A7C15) | 1; let mut next = |n: usize| { z ^= z << 13; z ^= z >> 7; z ^= z << 17; (z >> 20) as usize % n }; let mut out = 0; println!("{} single breaks", one.len()); if one.len() < 2 { return }
    for _ in 0..20000 { let (a, b) = (&one[next(one.len())], &one[next(one.len())]); let c = a.0.iter().zip(&b.0).take_while(|x| x.0 == x.1).count(); if c == a.0.len() || c == b.0.len() || (a.0.len() - c) + (b.0.len() - c) < 4 { continue } let sv = a.2 + b.2; if sv < 8 || sv > 80 { continue } let t = put(&put(p0, &a.0, a.1.clone()), &b.0, b.1.clone()); if state(j, &t) != (true, true) { continue } println!("DAMAGED {}", show(&t)); println!("  saved {sv}: {} -> {} ; {} -> {}", show(t::at(p0, &a.0)), show(&a.1), show(t::at(p0, &b.0)), show(&b.1)); out += 1; if out == count { break } }
}
fn builtin(t: &T) -> bool { let mut t = t; let mut a = false; while let T::A(f, _) = t { t = f; a = true } a && matches!(t, T::B(_)) }
/// the places opened around a seed: up through what it's applied to or taken apart by, and down from a function's head
fn grow(t: &T, seeds: &[Vec<usize>], u: usize, dn: usize) -> BTreeSet<Vec<usize>> {
    let mut o = BTreeSet::new(); fn down(t: &T, at: &[usize], u: i32, o: &mut BTreeSet<Vec<usize>>) { let n = t::at(t, at); if kids(n).is_empty() { return } let c = if matches!(n, T::L(..)) { 0 } else { 1 }; if u < c || builtin(n) { return } o.insert(at.to_vec()); for i in 0..kids(n).len() { let mut q = at.to_vec(); q.push(i); down(t, &q, u - c, o) } }
    for s in seeds { match t::at(t, s) { T::V(_) => { let mut at = s.clone(); let mut c = u as i32; while at.pop().is_some() { let n = t::at(t, &at); c -= if matches!(n, T::L(..)) { 0 } else { 1 }; if c < 0 || matches!(n, T::L(..)) || builtin(n) { break } o.insert(at.clone()); } } _ => down(t, s, dn as i32, &mut o) } } o
}
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(run).unwrap().join().unwrap() }
fn run() {
    let a: Vec<String> = std::env::args().collect(); let has = |s: &str| a.iter().any(|x| x == s); let sopt = |s: &str| a.iter().position(|x| x == s).map(|i| a[i + 1].clone()); let opt = |s: &str, d: f64| sopt(s).map_or(d, |x| x.parse().unwrap());
    let mut db = Db::default(); let gs = db.load(&a[1]); let scored = db.scored; db.hashes(); let src = std::fs::read_to_string(&a[2]).unwrap(); load_constants(&src, &mut db);
    let db: &'static Db = Box::leak(Box::new(db)); let p0 = unique(&read(src.lines().next().unwrap()), &mut vec![], &mut 0); let mut j = Judge { db, gs, scored, kill: vec![], mc: Mc::new(), last: 0 };
    let mut c = P::default(); let r = add(&mut c, &p0); let rt = j.price(&c, &[], r).expect("the start refuses a scored transaction"); let b0 = bits(&p0, 24); let wr = j.wrong(&c, &[], r); let start = award(b0, rt);
    println!("start {start:.2} {b0} bits, {wr} wrong of {}", j.gs.len()); let (fl, km) = flows(&mut j, &c, r); let lim = opt("--under", start - 1.0);
    if has("--damage") { damage(&mut j, &p0, opt("--damage", 1.0) as u64, opt("--count", 2.0) as usize); return }
    let fix = wr > 0; if fix { println!("a wrong start: repairing") } let (dfar, dfresh) = if fix { (2.0, 1.0) } else { (0.0, 0.0) };
    // every wanted run with the steps it takes now
    let mut w: Vec<(u32, usize)> = vec![]; let mut cap = vec![]; let mut nsc = 0; for g in 0..j.gs.len() { if !j.gs[g].want { continue } for k in 0..j.gs[g].runs.len() { let x = j.gs[g].runs[k]; let s = j.mc.start(r, x); j.mc.run(&c, db, &[], 0, s); if g < scored { nsc += 1 } w.push((x, g)); cap.push((j.mc.steps as f64 * opt("--cap", 1.5)) as u32 + 40) } }
    // from a wrong start: the runs it gets wrong come right after the scored ones, and may take as long as the longest right one
    if fix { let bad: Vec<bool> = w.iter().map(|x| !j.ok(&c, &[], r, x.1)).collect(); let top = (0..w.len()).filter(|&i| !bad[i]).map(|i| cap[i]).max().unwrap(); let mut o: Vec<usize> = (0..nsc).collect(); o.extend((nsc..w.len()).filter(|&i| bad[i])); o.extend((nsc..w.len()).filter(|&i| !bad[i])); w = o.iter().map(|&i| w[i]).collect(); cap = o.iter().map(|&i| if bad[i] { top } else { cap[i] }).collect(); let (nw, nr) = (bad.iter().filter(|b| **b).count(), wr); println!("{nw} wanted runs go wrong, of {nr} wrong cases; steps allowed there {top}") }
    // the groups: one for every function that a name holds, with all the names that ever hold it
    let ps = { let mut o = vec![]; paths(&p0, &mut vec![], &mut o); o }; let mut ids: HashMap<u32, Vec<usize>> = HashMap::new(); { fn walk(p: &P, i: u32, at: &mut Vec<usize>, o: &mut HashMap<u32, Vec<usize>>) { o.insert(i, at.clone()); let ks: Vec<u32> = match p.o[i as usize] { Op::Lam(_, b) => vec![b], Op::App(f, x) => vec![f, x], Op::Case(s, b, n) => { let mut v = vec![s]; v.extend(&p.bl[b as usize..(b + n as u32) as usize]); v } Op::Cons(_, b, n) => p.bl[b as usize..(b + n as u32) as usize].to_vec(), _ => vec![] }; for (n, k) in ks.into_iter().enumerate() { at.push(n); walk(p, k, at, o); at.pop(); } } walk(&c, r, &mut vec![], &mut ids); }
    let back: HashMap<Vec<usize>, u32> = ids.iter().map(|(a, b)| (b.clone(), *a)).collect(); let mut groups: Vec<(String, Vec<Vec<usize>>)> = vec![]; let mut fl: Vec<_> = fl.into_iter().collect(); fl.sort();
    for (t, ns) in fl { let mut sd = vec![ids[&t].clone()]; for q in &ps { match t::at(&p0, q) { T::V(s) if ns.contains(s) => sd.push(q.clone()), T::L(s, _) if ns.contains(s) => { sd.push(q.clone()); if let Some((&0, up)) = q.split_last() { if matches!(t::at(&p0, up), T::A(..)) { sd.push(up.to_vec()) } } } _ => {} } } groups.push((format!("the function at {:?} held by {:?}", ids[&t], ns), sd)) }
    // --names: also every other name, with its binder and all its uses
    if has("--names") { let mut all = vec![]; for q in &ps { if let T::L(s, _) = t::at(&p0, q) { all.push(*s) } } if !has("--fun") { groups.clear() } for n in all { let mut sd = vec![]; for q in &ps { match t::at(&p0, q) { T::V(s) if *s == n => sd.push(q.clone()), T::L(s, _) if *s == n => { sd.push(q.clone()); if let Some((&0, up)) = q.split_last() { if matches!(t::at(&p0, up), T::A(..)) { sd.push(up.to_vec()) } } } _ => {} } } if sd.len() > 1 { groups.push((format!("the name {n}"), sd)) } } }
    let (us, ds) = (opt("--u", 0.0) as usize, opt("--dn", 0.0) as usize); let mut jobs: Vec<(String, Open)> = vec![]; let mut had = HashSet::new();
    for (name, sd) in &groups { for u in 1..=5 { for dn in 0..=5 { if us > 0 && u != us || ds > 0 && dn != ds { continue } let op = grow(&p0, sd, u, dn); if op.is_empty() || !had.insert(op.clone()) { continue } let mut o = Open { roots: vec![], at: vec![], t: T::E, pieces: vec![], nh: 0, lost: vec![], leaves: vec![], args: vec![], vars: vec![], lets: 0, cc: 0, c2: 0, bits: 0, sc0: vec![] }; o.t = carve(&p0, &mut vec![], &op, &mut o); o.cc = o.at.iter().filter(|q| matches!(t::at(&p0, q), T::C(..)) && q.last() == Some(&0) && matches!(t::at(&p0, &q[..q.len() - 1]), T::C(..))).count() as i32; o.lets = o.at.iter().filter(|q| matches!(t::at(&p0, q), T::L(..)) && waits(&p0, q)).count() as i32; let mut z = vec![]; find_holes(&o.t, &mut vec![], &mut z); o.sc0 = z; jobs.push((format!("up {u} down {dn}, {name}"), o)) } } }
    // --pairs: any two places, each opened as far down as --dn says (1), and up to its parent with --up
    if has("--pairs") || has("--triples") { jobs.clear(); had.clear(); let dn = ds.max(1); let mut one: Vec<BTreeSet<Vec<usize>>> = vec![]; for q in &ps { if kids(t::at(&p0, q)).is_empty() { continue } let mut o = grow(&p0, &[q.clone()], 0, dn); if o.is_empty() { o.insert(q.clone()); } if !one.contains(&o) { one.push(o) } }
        let hi = opt("--to", 70.0) as i32; let n = one.len(); let mut sets: Vec<(String, BTreeSet<Vec<usize>>)> = vec![]; let two = |a: &BTreeSet<Vec<usize>>, b: &BTreeSet<Vec<usize>>| -> BTreeSet<Vec<usize>> { a.union(b).cloned().collect() };
        // a rough size first: the opened nodes' own bits, leaves included
        let own = |o: &BTreeSet<Vec<usize>>| -> i32 { o.iter().map(|q| { let t = t::at(&p0, q); bits(t, 0) as i32 - kids(t).iter().filter(|k| !kids(k).is_empty()).map(|k| bits(k, 0) as i32).sum::<i32>() }).sum() };
        for i in 0..n { for k in i + 1..n { let q = two(&one[i], &one[k]); if own(&q) > hi { continue } if has("--triples") { for l in k + 1..n { let r = two(&q, &one[l]); if own(&r) <= hi && had.insert(r.clone()) { sets.push((format!("places {i} {k} {l}"), r)) } } } else if had.insert(q.clone()) { sets.push((format!("places {i} {k}"), q)) } } }
        for (nm, op) in sets { let mut o = Open { roots: vec![], at: vec![], t: T::E, pieces: vec![], nh: 0, lost: vec![], leaves: vec![], args: vec![], vars: vec![], lets: 0, cc: 0, c2: 0, bits: 0, sc0: vec![] }; o.t = carve(&p0, &mut vec![], &op, &mut o); if o.bits > hi { continue } o.cc = o.at.iter().filter(|q| matches!(t::at(&p0, q), T::C(..)) && q.last() == Some(&0) && matches!(t::at(&p0, &q[..q.len() - 1]), T::C(..))).count() as i32; o.lets = o.at.iter().filter(|q| matches!(t::at(&p0, q), T::L(..)) && waits(&p0, q)).count() as i32; let mut z = vec![]; find_holes(&o.t, &mut vec![], &mut z); o.sc0 = z; jobs.push((nm, o)) } }
    jobs.sort_by_key(|x| x.1.bits); let (lo, hi) = (opt("--from", 0.0) as i32, opt("--to", 999.0) as i32); jobs.retain(|x| x.1.bits >= lo && x.1.bits <= hi); let only = opt("--group", -1.0) as i64; let total = opt("--total", 230.0);
    let mut best = 1e9; let mut tal = [0; 3]; println!("{} jobs", jobs.len());
    for (i, (name, o)) in jobs.into_iter().enumerate() { if only >= 0 && only != i as i64 { continue }
        let quiet = has("--quiet"); let (pk, pn) = (opt("--part", 0.0) as usize, opt("--parts", 1.0) as usize); if i % pn != pk || i < opt("--skip", 0.0) as usize { continue } if quiet && cpu() > total { println!("stopped at job {i}"); break } if !quiet { println!("job {i}: {name}: {} bits open, {} holes, {} pieces", o.bits, o.nh, o.pieces.len()); } if has("--show") || has("--list") { println!("    {}", show(&o.t)); for p in &o.pieces { println!("    piece {} bits: {}", p.bits, show(&p.t)) } } if has("--list") { continue } if cpu() > total { println!("    no time left"); continue }
        let mut p = P::default(); let mut pc = o.pieces; for q in &mut pc { q.id = add(&mut p, &q.t) } let root = add(&mut p, &o.t); let nh = o.nh; let mut sc = vec![vec![]; nh]; let mut wt = vec![0u8; nh]; for (i, q) in o.roots.iter().enumerate() { let mut n = 0; let mut q = q.clone(); while let Some(i) = q.pop() { match t::at(&p0, &q) { T::A(..) if i == 0 => n += 1, _ => break } } wt[i] = n } for (h, s) in &o.sc0 { sc[*h as usize] = s.clone() }
        let used: HashSet<u8> = pc.iter().flat_map(|q| q.fv.clone()).collect(); let names: Vec<u8> = o.lost.iter().copied().filter(|s| used.contains(s)).collect(); let nf = o.lost.len() - names.len(); let maxfr = (nf + opt("--fresh", dfresh) as usize) as u8; let o_lets = o.lets; let o_ig = o.at.iter().filter(|q| if let T::L(s, b) = t::at(&p0, q) { !fv(b).contains(s) } else { false }).count() as i32; let o_args = o.args;
        let mut near = vec![false; 256]; for f in 200..256 { near[f] = true } for &s in o.lost.iter().chain(&o.vars) { near[s as usize] = true } let nearb: Vec<u8> = o.leaves.iter().filter_map(|l| if let T::B(b) = l { Some(*b) } else { None }).collect(); let mut cons: Vec<T> = vec![T::U]; for l in &o.leaves { if !matches!(l, T::B(_) | T::E | T::U) { cons.push(l.clone()) } } let mut bis: Vec<u8> = sopt("--bi").unwrap_or("headList,tailList".into()).split(',').filter(|x| !x.is_empty()).map(|x| BN.iter().position(|b| *b == x).unwrap() as u8).collect(); for l in &o.leaves { if let T::B(b) = l { if !bis.contains(b) { bis.push(*b) } } } if fix { for q in &ps { match t::at(&p0, q) { T::B(b) => if !bis.contains(b) { bis.push(*b) }, l @ T::I(_) => if !cons.contains(l) { cons.push(l.clone()) }, _ => {} } } }
        let mut was = vec![]; j.mc.flag = vec![false; c.o.len()]; for q in &o.at { j.mc.flag[back[q] as usize] = true } for i in 0..nsc { let s = j.mc.start(r, w[i].0); j.mc.run(&c, db, &[], 0, s); let g = j.mc.glue as f64; was.push((j.mc.cost() - 6.92 * g, g)) } j.mc.flag.clear(); let mut m = Mc::new(); m.gl = p.o.len() as u32; if !has("--nokind") { for &n in &names { m.km[n as usize] = km[n as usize] } }
        let unpl: i32 = pc.iter().map(|q| q.bits).sum(); let base = bits(&o.t, 0) as i32; let no: Vec<usize> = (0..j.gs.len()).filter(|&g| !j.gs[g].want).collect(); let refu: Vec<usize> = no.iter().step_by((no.len() / 60).max(1)).copied().collect(); let nb = { let mut n = 0; fn cnt(t: &T, n: &mut i32) { if let T::K(_) = t { *n += 1 } for k in kids(t) { cnt(k, n) } } cnt(&p0, &mut n); n };
        let k = names.len(); let np = pc.len(); let t0 = cpu(); let mut s = S1 { j: &mut j, p, h: [NONE; 256], sc, mcs: vec![m], w: w.clone(), cap: cap.clone(), used: vec![0; np], pc, root, base, placed: 0, unpl, nunpl: np as i32, open: nh as i32, drop: opt("--drop", 0.0) as i32, names, bound: vec![0; k], nfr: 0, maxfr, need: [0; 256], owed: 0, lets: opt("--lets", o_lets as f64) as i32, cc: o.cc, c2: o.c2, ig: o_ig + opt("--ig", 1.0) as i32, mn: vec![4; nh], wt, bis, cons, lim, rest: opt("--rest", 1.0), was, gr: opt("--glue", 0.8), end: (t0 + opt("--secs", 20.0)).min(total), nodes: 0, peek: opt("--peek", 0.0) as u64, late: false, found: vec![], seen: HashSet::new(), nsc, far: opt("--far", dfar) as i32, near, nearb, nearc: o_args, refu, blob: if nb > 0 { 14 } else { 0 }, done: 0 };
        let c0 = s.w[0].0; let st = s.mcs[0].start(root, c0); s.go(0, 0, 0.0, st);
        tal[s.late as usize] += 1; if start <= lim + 1e-6 && !s.late && !s.seen.contains(&show(&norm(&p0, &mut vec![]))) { tal[2] += 1 } if !quiet || s.late && has("-v") { println!("    {} after {:.1} s, {} fills, {} whole programs, {} right{}", if s.late { "CUT OFF" } else { "finished" }, cpu() - t0, s.nodes, s.done, s.found.len(), if start > lim + 1e-6 { "" } else if s.seen.contains(&show(&norm(&p0, &mut vec![]))) { ", the start among them" } else if s.late { "" } else { ", BUT NOT THE START" }) } if has("--all") { for f in &s.found { println!("    ALL {:.2} {} bits {}", f.0, f.1, f.2) } } for f in &s.found { if f.0 < best - 0.004 { best = f.0; println!("    NEW {:.2} {} bits {}", f.0, f.1, f.2) } }
    }
    println!("best {best:.2}; {} jobs finished, {} cut off, {} of the finished ones lost the start", tal[0], tal[1], tal[2]);
}
