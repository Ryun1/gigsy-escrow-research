// knots: enumerates lambda terms by running them. A term starts as holes; the CEK machine runs the probes,
// and only when it meets a hole is that hole filled, every way the class allows. What never runs stays a hole (4 bits: `error`).
// usage: knots PROBLEM MAXBITS [price=P] [secs=S] [min=N]     problem format: see parse_problem
use std::collections::HashMap;
use std::time::Instant;
const NIL: u32 = u32::MAX;
#[derive(Clone, Copy, PartialEq, Debug)]
enum K { Hole, Var, Lam, App, Case1, Case2, Force, Delay, Bi, Int, Err, Sym }
#[derive(Clone, Copy, Debug)]
struct Node { k: K, a: u32, b: u32, c: u32, parent: u32, ctx: u8, scope: u32, redex: bool, uses: u8, lst: bool, fu: u8, data: bool, sk: bool, lst2: bool }
impl Node { fn sk2(&self) -> bool { self.lst2 } }
// contexts of a hole
const BODY: u8 = 0; const FNOK: u8 = 1; const FN: u8 = 2; const ARG: u8 = 3; const SCRUT: u8 = 4; const FORCED: u8 = 5; const BR: u8 = 6; // BR: branch of a case that is itself in a strict place
#[derive(Clone, Copy, PartialEq, Debug)]
enum V { Clo(u32, u32), Del(u32, u32), List(u16, u16), Atom(u16), Rec(u16), Int(i32), Bool(bool), Pair(u16), Bi(u8, u8, u8, u32), Sym(u8), Neu(u8, u8, u32) }
#[derive(Clone, Copy)]
enum F { ArgT(u32, u32), Fun(V), ArgV(V), Case(u32, u32), Force }
// builtins: name, bits, forces, arity
const BI: [(&str, u32, u8, u8); 10] = [("#headList", 15, 1, 1), ("#tailList", 15, 1, 1), ("#dropList", 15, 1, 2), ("#unConstrData", 11, 0, 1),
    ("#unListData", 11, 0, 1), ("#ifThenElse", 15, 1, 3), ("#chooseList", 19, 2, 3), ("#equalsData", 11, 0, 2), ("#sndPair", 19, 2, 1), ("#fstPair", 19, 2, 1)];
#[derive(Clone)]
struct World { kl: Vec<u16>, ka: Vec<u16>, lists: Vec<Vec<V>>, recs: Vec<(i32, u16)>, atoms: Vec<i8>, names: HashMap<(u8, u16, u16), u8>, l: V, x: V }
struct Probe { val: bool, open: bool, root: u32, w: World, end: bool, group: usize, cap: u32, wt: f64, name: String }
// what some node of the term has been seen to do: a name gave an element / a list, a lambda took one, a case took a list / a bool, the test ran, lambdas that took a function
#[derive(Clone, Copy, PartialEq, Debug, Default)]
struct Fg { vk: u16, lk: u16, lcase: bool, bcase: bool, tapp: bool, f1: u32, f2: u32 }
#[derive(Clone, Copy, PartialEq, Debug)]
struct St { good: bool, fg: Fg, ret: bool, t: u32, e: u32, v: V, k: u32, steps: u32, cost: u32 }
struct Eng {
    n: Vec<Node>, env: Vec<(V, u32)>, kon: Vec<(F, u32)>, sc: Vec<(u32, u32)>, probes: Vec<Probe>, leaves: Vec<u8>, used: [bool; 26], bi: Vec<u8>, ints: Vec<i32>,
    unused: u32, missing: u32, holes: u32, bits: u32, maxb: u32, price: f64, steps: Vec<u32>, pats: Vec<u64>, pol: bool, fd: bool, allow_err: bool, minuse: u8,
    found: HashMap<Vec<u64>, Vec<(u32, Vec<u32>, String)>>, count: u64, t0: Instant, secs: f64, stop: bool, wsum: f64, polname: bool, distinct: u64, progress: u64, slack: u32, loops: bool, dups: u32, ones: u32, two: u32, mdata: u32, poly: bool, fresh: u32, nv: u16, nl: u16, hneed: u32, hused: u32, eqneed: u32, eqs: u32, joint: bool, mmax: u32, scan: bool,
}
// kinds of value, as bits: 1 T, 2 H or K, 4 E, 8 an element (or its key), 16 the main list, 32 an element's fields, 64 the fields of the record X, 128 its key, 256 a record element
impl World { fn kind(&self, v: V) -> u16 { match v { V::Sym(b'T') => 1, V::Sym(b'E') => 4, V::Sym(b'G') => 4, V::Sym(_) => 2, V::Atom(a) => *self.ka.get(a as usize).unwrap_or(&8), V::List(i, _) => *self.kl.get(i as usize).unwrap_or(&(if i == 0 { 16 } else { 32 })), V::Rec(_) => 256, _ => 0 } } }
enum Out { Fail, Done(V, u32, Fg), Hole(St, u32, bool) }
impl Eng {
    // least bits of any completion. Counting, for a term that has to loop (`loops`):
    //  two different names that carry a function are each used twice (one alone can't copy itself);
    //  a name gives the test its element, another gives a case the rest of the list; a lambda for each of the four;
    //  a case for the list, a two-way case for the bool, an application for the test.
    // With `poly` one name or lambda may do several of these jobs, and only the largest single need is charged.
    fn lb(&self) -> u32 { self.lbs(None).0 }
    fn lbs(&self, s: Option<&St>) -> (u32, u32) { let mut ex = 0;
        let (mut b, mut h) = (self.bits, self.holes); let mut m = self.missing - self.mdata;
        if self.loops {
            let f = match (self.dups, self.ones) { (0, 0) => 4, (0, 1) => 3, (0, _) => 2, (1, 0) => 2, (1, _) => 1, _ => 0 };
            m = m.max(f) + self.mdata + self.hneed.saturating_sub(self.hused);
            if let Some(s) = s { let g = &s.fg;
                if !self.poly { m += (self.nv & !g.vk).count_ones(); ex += (g.vk & 8 == 0) as u32 + (g.lk & 8 == 0) as u32; let need = (self.nl & !g.lk).count_ones() + (g.f1 == 0) as u32 + (g.f2 == 0) as u32; if need > self.fresh { b += 4 * (need - self.fresh); } }
                if !g.lcase || !g.bcase || !g.tapp {
                    let (mut p1, mut p2, mut ap, mut k) = (0, 0, false, s.k);
                    while k != NIL { match self.kon[k as usize].0 { F::Case(t, _) => if self.n[t as usize].k == K::Case2 { p2 += 1 } else { p1 += 1 }, F::ArgT(..) | F::Fun(V::Sym(b'T')) => ap = true, _ => {} } k = self.kon[k as usize].1; }
                    if s.ret == false && false { p1 += 1; }
                    if !g.bcase { if p2 > 0 { p2 -= 1; } else { b += 7; h += 2; ex += 1; } }
                    if !g.lcase && p1 + p2 == 0 && !self.poly { b += 6; h += 1; ex += 1; }
                    if !g.tapp && !ap { b += 4; h += 1; ex += 1; }
                } }
        } else { m += self.mdata + self.hneed.saturating_sub(self.hused); }
        let eq = self.eqneed.saturating_sub(self.eqs); b += 15 * eq; h += eq; let n = m + self.unused + eq; (b + 12 * m + 4 * if n > h { n - h } else { h - n }, ex) }
    fn hashole(&self, t: u32) -> bool { let n = self.n[t as usize]; match n.k { K::Hole => true, K::Lam | K::Force | K::Delay => self.hashole(n.a), K::App | K::Case1 => self.hashole(n.b) || self.hashole(n.a), K::Case2 => self.hashole(n.c) || self.hashole(n.b) || self.hashole(n.a), _ => false } }
    // a leaf was just put at a hole with this scope: is there still room for the uses that redex names in scope lack?
    fn room(&self, mut sc: u32) -> bool { if self.missing == 0 { return true; } while sc != NIL { let (l, nx) = self.sc[sc as usize]; let n = self.n[l as usize]; if n.redex && n.uses < self.minuse && !self.hashole(n.a) { return false; } sc = nx; } true }
    fn tail(&self, s: &St) -> bool { self.last(s) && (s.good || !self.loops) }
    fn last(&self, s: &St) -> bool { let mut k = s.k; while k != NIL { match self.kon[k as usize].0 { F::ArgV(_) | F::ArgT(..) => {}, _ => return false } k = self.kon[k as usize].1; } true }
    fn run(&mut self, p: usize, mut s: St) -> Out {
        let cap = self.probes[p].cap;
        loop {
            if !s.ret {
                let nd = self.n[s.t as usize];
                if nd.k == K::Hole { return Out::Hole(s, s.t, false); }
                if s.steps > cap { return Out::Fail; }
                if nd.k != K::Sym { s.steps += 1; s.cost += 692; }
                match nd.k {
                    K::Var => { let mut e = s.e; for _ in 0..nd.a { e = self.env[e as usize].1; } s.v = self.env[e as usize].0; if !nd.sk { s.fg.vk |= self.probes[p].w.kind(s.v); } s.ret = true; }
                    K::Lam => { s.v = V::Clo(nd.a, s.e); s.ret = true; }
                    K::Delay => { s.v = V::Del(nd.a, s.e); s.ret = true; }
                    K::App => { self.kon.push((F::ArgT(nd.b, s.e), s.k)); s.k = self.kon.len() as u32 - 1; s.t = nd.a; }
                    K::Case1 | K::Case2 => { self.kon.push((F::Case(s.t, s.e), s.k)); s.k = self.kon.len() as u32 - 1; s.t = nd.a; }
                    K::Force => { self.kon.push((F::Force, s.k)); s.k = self.kon.len() as u32 - 1; s.t = nd.a; }
                    K::Bi => { s.steps += BI[nd.a as usize].2 as u32; s.cost += 692 * BI[nd.a as usize].2 as u32; s.v = V::Bi(nd.a as u8, BI[nd.a as usize].3, 0, NIL); s.ret = true; }
                    K::Int => { s.v = V::Int(nd.a as i32); s.ret = true; }
                    K::Err => return Out::Fail,
                    K::Sym => { s.v = match nd.a as u8 { b'L' => self.probes[p].w.l, b'X' => self.probes[p].w.x, b'N' => V::List(self.probes[p].w.lists.len() as u16 - 1, 0), c => V::Sym(c) }; s.ret = true; }
                    K::Hole => unreachable!(),
                }
            } else {
                if s.k == NIL { return Out::Done(s.v, s.cost, s.fg); }
                let (f, nx) = self.kon[s.k as usize]; s.k = nx;
                let (fun, arg) = match f {
                    F::ArgT(t, e) => { match s.v { V::Clo(..) | V::Bi(..) | V::Neu(..) => {}, V::Sym(b'T') => {}, V::Sym(b'G') => { if s.good || !self.last(&s) { return Out::Fail; } }, V::Sym(c) if c != b'E' => { if !self.tail(&s) { return Out::Fail; } }, _ => return Out::Fail }
                        self.kon.push((F::Fun(s.v), s.k)); s.k = self.kon.len() as u32 - 1; s.t = t; s.e = e; s.ret = false; continue; }
                    F::Fun(g) => (g, s.v),
                    F::ArgV(a) => (s.v, a),
                    F::Force => match s.v { V::Del(b, e) => { s.t = b; s.e = e; s.ret = false; continue; } _ => return Out::Fail },
                    F::Case(t, e) => {
                        let nd = self.n[t as usize]; let two = nd.k == K::Case2; let w = &self.probes[p].w;
                        match s.v {
                            V::Bool(b) => { s.fg.bcase = true; if b && !two { return Out::Fail; } s.t = if b { nd.c } else { nd.b }; }
                            V::List(id, off) => { s.fg.lcase = true; let l = &w.lists[id as usize];
                                if (off as usize) < l.len() { let h = l[off as usize];
                                    self.kon.push((F::ArgV(V::List(id, off + 1)), s.k)); let k = self.kon.len() as u32 - 1;
                                    self.kon.push((F::ArgV(h), k)); s.k = k + 1; s.t = nd.b; s.e = e; s.ret = false;
                                    if self.n[nd.b as usize].k == K::Hole { return Out::Hole(s, nd.b, true); } continue;
                                } else { if !two { return Out::Fail; } s.t = nd.c; } }
                            V::Pair(r) => { if two { return Out::Fail; } let (tag, l) = w.recs[r as usize];
                                self.kon.push((F::ArgV(V::List(l, 0)), s.k)); let k = self.kon.len() as u32 - 1;
                                self.kon.push((F::ArgV(V::Int(tag)), k)); s.k = k + 1; s.t = nd.b; s.e = e; s.ret = false;
                                if self.n[nd.b as usize].k == K::Hole { return Out::Hole(s, nd.b, true); } continue; }
                            V::Int(i) => { if i == 0 { s.t = nd.b } else if i == 1 && two { s.t = nd.c } else { return Out::Fail; } }
                            _ => return Out::Fail,
                        }
                        s.e = e; s.ret = false; continue;
                    }
                };
                match fun {
                    V::Clo(b, e) => { if self.joint || !self.n[b as usize].sk2() { match arg { V::Clo(..) => { let g = &mut s.fg; if g.f1 == 0 || g.f1 == b { g.f1 = b } else if g.f2 == 0 { g.f2 = b } } _ => s.fg.lk |= self.probes[p].w.kind(arg) } } self.env.push((arg, e)); s.e = self.env.len() as u32 - 1; s.t = b; s.ret = false; }
                    V::Neu(c, n, a) => { if n >= 7 { return Out::Fail; } self.env.push((arg, a)); s.v = V::Neu(c, n + 1, self.env.len() as u32 - 1); }
                    V::Sym(b'T') => { match arg { V::Atom(a) => { let m = self.probes[p].w.atoms[a as usize]; if m < 0 { return Out::Fail; } s.fg.tapp = true; if m == 1 { s.good = true; } s.v = V::Bool((m == 1) != self.pol); } _ => return Out::Fail } }
                    V::Sym(b'E') => return Out::Fail,
                    V::Sym(c) => { if !(if c == b'G' { !s.good && self.last(&s) } else { self.tail(&s) }) { return Out::Fail; } self.env.push((arg, NIL)); s.v = V::Neu(c, 1, self.env.len() as u32 - 1); }
                    V::Bi(op, left, n, a) => { match op { 0 => { s.fg.lcase = true; s.fg.vk |= 8; s.fg.lk |= 8; } 5 => s.fg.bcase = true, _ => {} }
                        // type check at once
                        let ok = match (op, n) { (0, _) | (1, _) | (2, 1) | (6, 0) => matches!(arg, V::List(..)), (2, 0) => matches!(arg, V::Int(_)), (3, _) => matches!(arg, V::Rec(_)), (4, _) => false, (8, _) | (9, _) => matches!(arg, V::Pair(_)), (7, _) => matches!(arg, V::Atom(_) | V::Rec(_)), (5, 0) => matches!(arg, V::Bool(_)), _ => true };
                        if !ok { return Out::Fail; }
                        if left > 1 { self.env.push((arg, a)); s.v = V::Bi(op, left - 1, n + 1, self.env.len() as u32 - 1); continue; }
                        let w = &self.probes[p].w; s.cost += [784, 773, 865, 362, 372, 554, 1144, 6500, 1208, 1208][op as usize];
                        s.v = match (op, arg) {
                            (0, V::List(i, o)) => match w.lists[i as usize].get(o as usize) { Some(v) => *v, None => return Out::Fail },
                            (1, V::List(i, o)) => if (o as usize) < w.lists[i as usize].len() { V::List(i, o + 1) } else { return Out::Fail },
                            (2, V::List(i, o)) => { let V::Int(d) = self.env[a as usize].0 else { unreachable!() }; V::List(i, (o as i64 + d.max(0) as i64).min(w.lists[i as usize].len() as i64) as u16) }
                            (3, V::Rec(r)) => V::Pair(r), (8, V::Pair(r)) => V::List(w.recs[r as usize].1, 0), (9, V::Pair(r)) => V::Int(w.recs[r as usize].0),
                            (7, z) => { let y = self.env[a as usize].0; let id = |v: V| match v { V::Atom(i) => (0, w.atoms[i as usize] as i32 * if w.atoms[i as usize] < 0 { 0 } else { 1 } + if w.atoms[i as usize] < 0 { 100 + i as i32 } else { 0 }), V::Rec(i) => (1, i as i32), _ => (2, 0) }; let t = id(y) == id(z); s.fg.tapp = true; if t { s.good = true; } V::Bool(t) }
                            (5, z) => { let (y, n2) = self.env[a as usize]; if self.env[n2 as usize].0 == V::Bool(true) { y } else { z } }
                            (6, z) => { let (y, n2) = self.env[a as usize]; if let V::List(i, o) = self.env[n2 as usize].0 { if o as usize >= w.lists[i as usize].len() { y } else { z } } else { return Out::Fail } }
                            _ => return Out::Fail,
                        };
                    }
                    _ => return Out::Fail,
                }
            }
        }
    }
    fn code(&self, p: usize, v: V) -> u8 {
        let nm = &self.probes[p].w.names;
        match v { V::List(i, o) => *nm.get(&(0, i, o)).unwrap_or(&20), V::Atom(a) => *nm.get(&(1, a, 0)).unwrap_or(&21), V::Rec(r) => *nm.get(&(2, r, 0)).unwrap_or(&21),
            V::Int(_) => 22, V::Bool(_) => 23, V::Clo(..) | V::Del(..) | V::Bi(..) => 24, V::Sym(b'T') => 25, V::Sym(b'H') | V::Sym(b'K') => 26, V::Sym(_) => 27, V::Neu(..) => 28, V::Pair(_) => 29 }
    }
    // pattern of a result: symbol, then the codes of its arguments in the order applied; other values: 200 + code
    fn pat(&self, p: usize, v: V) -> u64 {
        match v { V::Sym(c) => c as u64,
            V::Neu(c, n, a) => { let mut cs = vec![]; let mut a = a; for _ in 0..n { let (v, nx) = self.env[a as usize]; cs.push(self.code(p, v)); a = nx; } let mut r = 0u64; for (i, x) in cs.iter().rev().enumerate() { r |= (*x as u64) << (8 * (i + 1)); } r | c as u64 }
            v => (1u64 << 62) + self.code(p, v) as u64 }
    }
    fn start(&mut self, p: usize, fg: Fg) {
        if p == self.probes.len() { self.solution(); return; }
        let root = self.probes[p].root; let (e, k) = (self.env.len(), self.kon.len());
        self.go(p, St { good: self.probes[p].open, fg, ret: false, t: root, e: NIL, v: V::Int(0), k: NIL, steps: 0, cost: 0 });
        self.env.truncate(e); self.kon.truncate(k);
    }
    fn finish(&mut self, p: usize, r: Option<V>, steps: u32, fg: Fg) {
        let g = self.probes[p].group; let end = self.probes[p].end;
        let pt = match r { None => { if !end { return; } 1 } Some(v) => self.pat(p, v) };
        if self.probes[p].val { if pt < (1u64 << 62) + 30 { return; } } else if !end { let c = (pt & 255) as u8; if pt >> 62 == 1 || !(c == b'H' || c == b'K') { return; } if (1..8).any(|i| { let x = (pt >> (8 * i)) & 255; x == 20 || x == 21 }) { return; } if self.probes[p].open { let has = |c: u64| (1..8).any(|i| (pt >> (8 * i)) & 255 == c); if !(has(30) && has(41)) { return; } } }
        else if self.probes.iter().enumerate().any(|(i, q)| i < p && !q.end && self.pats[q.group] == pt) { return; } // same answer as a hit
        if self.scan { let c: Vec<u64> = (1..8).map(|i| (pt >> (8 * i)) & 255).take_while(|x| *x > 0).collect(); let v = c.contains(&41) || c.contains(&31);
            if pt == 1 || pt >> 62 == 1 || !v { return; } if end { if (pt & 255) as u8 != b'G' || !c.contains(&26) { return; } } else if !c.ends_with(&[6, 2]) { return; } }
        let old = self.pats[g]; if old != 0 && old != pt { return; }
        self.pats[g] = pt; self.steps[p] = steps; self.start(p + 1, fg); self.pats[g] = old;
    }
    fn go(&mut self, p: usize, s: St) {
        if self.stop { return; }
        let (e0, k0) = (self.env.len(), self.kon.len());
        match self.run(p, s) {
            Out::Fail => self.finish(p, None, 0, s.fg),
            Out::Done(v, st, fg) => self.finish(p, Some(v), st, fg),
            Out::Hole(s, h, lst) => {
                self.count += 1;
                if self.slack > 0 && self.count % self.slack as u64 == 0 { println!("{} {} {}", self.lb(), p, self.show(self.probes[p].root, &mut vec![])); }
                if self.count & 0xfffff == 0 && self.t0.elapsed().as_secs_f64() > self.secs { self.stop = true; }
                self.fill(p, s, h, lst);
            }
        }
        self.env.truncate(e0); self.kon.truncate(k0);
    }
    fn ok(&self, p: usize, s: &St) -> bool {
        let (b, ex) = self.lbs(Some(s)); let ex = if p == 0 { ex } else { 0 }; if b > self.maxb { return false; }
        // joint search: the helper itself, all that a probe `open` runs, may take mmax bits
        if self.mmax > 0 && self.probes[p].open && self.bits + 12 * self.missing + 4 * self.holes.saturating_sub(1 + self.missing) > self.mmax { return false; }
        if self.price > 0.0 { let mut c = 0.0; for i in 0..p { c += self.steps[i] as f64 * self.probes[i].wt; } c += (s.cost + 692 * ex) as f64 * self.probes[p].wt; if b as f64 * 5.5 + 0.01 * c > self.price { return false; } }
        true
    }
    fn hole(&mut self, parent: u32, ctx: u8, scope: u32) -> u32 { self.n.push(Node { k: K::Hole, a: 0, b: 0, c: 0, parent, ctx, scope, redex: false, uses: 0, lst: false, fu: 0, data: false, sk: false, lst2: false }); self.n.len() as u32 - 1 }
    fn fill(&mut self, p: usize, s: St, h: u32, lst: bool) {
        let old = self.n[h as usize]; let len = self.n.len(); let hi = h as usize;
        let (ctx, scope) = (old.ctx, old.scope); let end = self.probes[p].end;
        let strict = ctx != BODY; let kont_fun = s.k != NIL && matches!(self.kon[s.k as usize].0, F::ArgV(_) | F::ArgT(..));
        let kont_case = s.k != NIL && matches!(self.kon[s.k as usize].0, F::Case(..)); let kont_force = s.k != NIL && matches!(self.kon[s.k as usize].0, F::Force);
        self.holes -= 1; let lb = old.parent != NIL && self.n[old.parent as usize].k == K::Lam; if lb { self.fresh -= 1; }
        // symbols
        for i in 0..self.leaves.len() { let c = self.leaves[i]; if self.used[(c - b'A') as usize] || self.probes[p].open { continue; }
            if (c == b'L' || c == b'X' || c == b'E') && kont_fun { continue; } if (c == b'T' || c == b'H' || c == b'K' || c == b'E') && (kont_case || kont_force) { continue; }
            let rl = if ctx == ARG && old.parent != NIL { let f = self.n[old.parent as usize].a; if self.n[f as usize].redex { f } else { NIL } } else { NIL };
            if rl != NIL { self.n[rl as usize].data = true; self.mdata += self.minuse as u32; }
            self.used[(c - b'A') as usize] = true; self.unused -= 1; self.n[hi] = Node { k: K::Sym, a: c as u32, ..old };
            if self.ok(p, &s) && self.room(scope) { self.go(p, s); }
            self.used[(c - b'A') as usize] = false; self.unused += 1; if rl != NIL { self.n[rl as usize].data = false; self.mdata -= self.minuse as u32; } }
        // variables
        self.bits += 12; let mut sc = scope; let mut i = 0; let par = old.parent;
        let eta = ctx == ARG && par != NIL && { let pn = self.n[par as usize]; pn.parent != NIL && self.n[pn.parent as usize].k == K::Lam && self.n[pn.parent as usize].redex == false && match self.n[pn.a as usize] { q if q.k == K::Var => q.a != 0, q => q.k == K::Sym || q.k == K::Bi } };
        while sc != NIL { let (lam, nx) = self.sc[sc as usize]; let l = lam as usize;
            if !(eta && i == 0) {
                let need = self.n[l].redex && self.n[l].uses < self.minuse; if need { self.missing -= 1; } let mut e = s.e; for _ in 0..i { e = self.env[e as usize].1; } let clo = (self.joint || !self.n[l].sk) && (self.poly || matches!(self.env[e as usize].0, V::Clo(..))); let u = self.n[l].fu; if clo { self.n[l].fu += 1; if u == 0 { self.ones += 1; } else if u == 1 { self.dups += 1; } } let sk = self.n[l].sk; if sk { self.hused += 1; } let dt = need && self.n[l].data; if dt { self.mdata -= 1; } self.n[l].uses += 1; self.n[hi] = Node { k: K::Var, a: i, ..old };
                if self.ok(p, &s) && self.room(scope) { self.go(p, s); }
                if sk { self.hused -= 1; } self.n[l].uses -= 1; if dt { self.mdata += 1; } if clo { self.n[l].fu = u; if u == 0 { self.ones -= 1; } else if u == 1 { self.dups -= 1; } } if need { self.missing += 1; } }
            sc = nx; i += 1; }
        self.bits -= 12;
        // error, only where failing is an answer
        if end && self.allow_err { self.bits += 4; self.n[hi] = Node { k: K::Err, ..old }; if self.ok(p, &s) && self.room(scope) { self.go(p, s); } self.bits -= 4; }
        // builtins and numbers
        if !kont_case && !kont_force { for j in 0..self.bi.len() { let b = self.bi[j]; let t2 = (b == 5 || b == 6) as u32; self.two += t2; if b == 7 { self.eqs += 1; } self.bits += BI[b as usize].1; self.n[hi] = Node { k: K::Bi, a: b as u32, ..old }; if self.ok(p, &s) && self.room(scope) { self.go(p, s); } self.bits -= BI[b as usize].1; self.two -= t2; if b == 7 { self.eqs -= 1; } } }
        if !kont_fun && !kont_force { for j in 0..self.ints.len() { self.bits += 18; self.n[hi] = Node { k: K::Int, a: self.ints[j] as u32, ..old }; if self.ok(p, &s) && self.room(scope) { self.go(p, s); } self.bits -= 18; } }
        // lambda
        let second = ctx == BR || (par != NIL && self.n[par as usize].k == K::Lam && self.n[par as usize].lst);
        let kont_argv = s.k != NIL && matches!(self.kon[s.k as usize].0, F::ArgV(_));
        if !kont_case && !kont_force && !(second && ctx == BODY && kont_argv) {
            let redex = ctx == FNOK; self.bits += 4; self.fresh += 1; self.holes += 1; if redex { self.missing += self.minuse as u32; }
            self.sc.push((h, scope)); let ns = self.sc.len() as u32 - 1; let b = self.hole(h, BODY, ns);
            self.n[hi] = Node { k: K::Lam, a: b, redex, uses: 0, fu: 0, data: false, sk: false, lst2: false, lst: ctx == BR && lst, ..old };
            if self.ok(p, &s) { self.go(p, s); }
            self.sc.pop(); self.n.truncate(len); self.bits -= 4; self.fresh -= 1; self.holes -= 1; if redex { self.missing -= self.minuse as u32; } }
        if self.fd && !kont_case && !kont_fun && ctx != FORCED { self.bits += 4; self.holes += 1; let b = self.hole(h, BODY, scope); self.n[hi] = Node { k: K::Delay, a: b, ..old }; if self.ok(p, &s) { self.go(p, s); } self.n.truncate(len); self.bits -= 4; self.holes -= 1; }
        if self.fd { self.bits += 4; self.holes += 1; let b = self.hole(h, FORCED, scope); self.n[hi] = Node { k: K::Force, a: b, ..old }; if self.ok(p, &s) { self.go(p, s); } self.n.truncate(len); self.bits -= 4; self.holes -= 1; }
        // application
        { self.bits += 4; self.holes += 2; let f = self.hole(h, if strict && ctx != BR { FN } else { if ctx == BR { FN } else { FNOK } }, scope); let a = self.hole(h, ARG, scope); self.n[hi] = Node { k: K::App, a: f, b: a, ..old };
          if self.ok(p, &s) { self.go(p, s); } self.n.truncate(len); self.bits -= 4; self.holes -= 2; }
        let bctx = if strict { BR } else { BODY };
        { self.bits += 6; self.holes += 2; let f = self.hole(h, SCRUT, scope); let a = self.hole(h, bctx, scope); self.n[hi] = Node { k: K::Case1, a: f, b: a, ..old };
          if self.ok(p, &s) { self.go(p, s); } self.n.truncate(len); self.bits -= 6; self.holes -= 2; }
        { self.bits += 7; self.holes += 3; self.two += 1; let f = self.hole(h, SCRUT, scope); let a = self.hole(h, bctx, scope); let c = self.hole(h, bctx, scope); self.n[hi] = Node { k: K::Case2, a: f, b: a, c, ..old };
          if self.ok(p, &s) { self.go(p, s); } self.n.truncate(len); self.bits -= 7; self.holes -= 3; self.two -= 1; }
        self.holes += 1; self.n[hi] = old; if lb { self.fresh += 1; }
    }
    fn show(&self, t: u32, env: &mut Vec<String>) -> String {
        let nd = self.n[t as usize];
        match nd.k {
            K::Hole => "?".into(), K::Var => env[env.len() - 1 - nd.a as usize].clone(), K::Err => "error".into(), K::Sym => (nd.a as u8 as char).to_string(), K::Int => nd.a.to_string(), K::Bi => BI[nd.a as usize].0.into(),
            K::Lam => { let nm = format!("{}", (b'a' + env.len() as u8) as char); env.push(nm.clone()); let b = self.show(nd.a, env); env.pop(); format!("(\\ {} {})", nm, b) }
            K::App => format!("[{} {}]", self.show(nd.a, env), self.show(nd.b, env)),
            K::Force => format!("(! {})", self.show(nd.a, env)), K::Delay => format!("(~ {})", self.show(nd.a, env)),
            K::Case1 => format!("(case {} {})", self.show(nd.a, env), self.show(nd.b, env)),
            K::Case2 => format!("(case {} {} {})", self.show(nd.a, env), self.show(nd.b, env), self.show(nd.c, env)),
        }
    }
    fn solution(&mut self) {
        if self.unused > 0 || self.missing > 0 { return; }
        let b = self.lb(); if b > self.maxb { return; } self.distinct += 1;
        let key = self.pats.clone(); let st = self.steps.clone();
        let dom = |x: &(u32, Vec<u32>, String), b: u32, s: &Vec<u32>| x.0 <= b && x.1.iter().zip(s).all(|(p, q)| p <= q);
        if let Some(v) = self.found.get(&key) { if v.iter().any(|x| dom(x, b, &st)) { return; } }
        // the same roots are shown once each, in the order of the probes
        let mut seen = vec![]; let mut txt = String::new();
        for q in &self.probes { if !seen.contains(&q.root) { seen.push(q.root); if !txt.is_empty() { txt.push_str("  ||  "); } txt += &self.show(q.root, &mut vec![]); } }
        let v = self.found.entry(key).or_default(); v.retain(|x| !(b <= x.0 && st.iter().zip(&x.1).all(|(p, q)| p <= q))); v.push((b, st, txt));
    }
}
const CODES: [&str; 64] = { let mut a = [""; 64]; a[1] = "cell"; a[2] = "rest"; a[4] = "x"; a[5] = "rec"; a[6] = "xrest"; a[7] = "xfields"; a[8] = "xrest2"; a[10] = "x1"; a[11] = "x2"; a[12] = "x3"; a[20] = "oldlist"; a[21] = "oldval"; a[22] = "int"; a[23] = "bool"; a[24] = "fn"; a[25] = "T"; a[26] = "k"; a[27] = "sym"; a[28] = "neu"; a[29] = "pair";
    a[30] = "f0"; a[31] = "f1"; a[32] = "f2"; a[33] = "f3"; a[34] = "f4"; a[40] = "all"; a[41] = "rest1"; a[42] = "rest2"; a[43] = "rest3"; a[44] = "rest4"; a[45] = "in"; a[46] = "in-all"; a[47] = "in-rest"; a[48] = "[]"; a[49] = "other[]"; a[50] = "in2"; a[51] = "in2-all"; a[52] = "in2-rest"; a[53] = "in2-rest2"; a[54] = "in2f0"; a[55] = "in2f1"; a[57] = "inf1"; a[58] = "inf2"; a[59] = "inf3"; a[60] = "c-all"; a[61] = "c-r1"; a[62] = "c-r2"; a[63] = "c-r3"; a };
fn pname(p: u64) -> String { if p == 0 { return "-".into(); } if p == 1 { return "FAIL".into(); } if p >> 62 == 1 { return format!("<{}>", CODES[(p & 63) as usize]); } let mut s = String::from((p & 255) as u8 as char); for i in 1..8 { let c = (p >> (8 * i)) & 255; if c > 0 { s.push(' '); s += CODES[c as usize]; } } s }
fn world(spec: &str) -> World {
    let mut w = World { kl: vec![], ka: vec![], lists: vec![], recs: vec![], atoms: vec![], names: HashMap::new(), l: V::Int(0), x: V::Int(0) };
    let (kind, a) = spec.split_once(':').unwrap();
    match kind {
        "keys" | "recs" | "recs2" => { // main list is list 0. m miss, h hit. The anchor is the first h
            let anc = a.find('h'); w.lists.push(vec![]);
            for (i, c) in a.chars().enumerate() { w.atoms.push((c == 'h') as i8); let k = V::Atom(w.atoms.len() as u16 - 1);
                let el = if kind == "keys" { k } else { let nf = if kind == "recs" { 3 } else { 2 + i % 2 }; let mut f = vec![k]; for _ in 1..nf { w.atoms.push(-1); f.push(V::Atom(w.atoms.len() as u16 - 1)); } w.lists.push(f); let li = w.lists.len() as u16 - 1; w.recs.push((0, li)); 
                    if Some(i) == anc { w.names.insert((0, li, 0), 7); w.names.insert((0, li, 1), 6); w.names.insert((0, li, 2), 8); w.names.insert((2, w.recs.len() as u16 - 1, 0), 5); } V::Rec(w.recs.len() as u16 - 1) };
                if Some(i) == anc { if let V::Atom(k) = k { w.names.insert((1, k, 0), 4); } } w.lists[0].push(el); }
            if let Some(i) = anc { w.names.insert((0, 0, i as u16), 1); w.names.insert((0, 0, i as u16 + 1), 2); } w.l = V::List(0, 0); }
        "cnt" => { let anc = a.find('h'); w.lists.push(vec![]); w.kl.push(16);
            for (i, c) in a.chars().enumerate() { let mut f = vec![]; for j in 0..4 { w.atoms.push(if j == 0 { (c == 'h') as i8 } else { -1 }); w.ka.push(if j == 0 { 8 } else { 512 }); f.push(V::Atom(w.atoms.len() as u16 - 1)); }
                w.lists.push(f.clone()); w.kl.push(32); let li = w.lists.len() as u16 - 1; w.recs.push((0, li)); let ri = w.recs.len() as u16 - 1;
                if Some(i) == anc { for j in 0..4u16 { if let V::Atom(q) = f[j as usize] { w.names.insert((1, q, 0), if j == 0 { 4 } else { 9 + j as u8 }); } w.names.insert((0, li, j), [7, 6, 8, 9][j as usize]); } w.names.insert((2, ri, 0), 5); } w.lists[0].push(V::Rec(ri)); }
            if let Some(i) = anc { w.names.insert((0, 0, i as u16), 1); w.names.insert((0, 0, i as u16 + 1), 2); } w.l = V::List(0, 0);
            let mut f = vec![]; for j in 0..3u8 { w.atoms.push(if j == 0 { 1 } else { -1 }); w.ka.push(if j == 0 { 128 } else { 512 }); let q = w.atoms.len() as u16 - 1; f.push(V::Atom(q)); w.names.insert((1, q, 0), 30 + j); }
            w.lists.push(f); w.kl.push(64); let li = w.lists.len() as u16 - 1; for j in 0..4u16 { w.names.insert((0, li, j), 40 + j as u8); } w.recs.push((0, li)); w.x = V::Rec(w.recs.len() as u16 - 1); w.names.insert((2, w.recs.len() as u16 - 1, 0), 45);
            w.lists.push(vec![]); w.kl.push(1024); w.names.insert((0, w.lists.len() as u16 - 1, 0), 48); }
        "rec" | "list" | "rec1" => { // a record (tag 0) or list of N fields; field 0 is itself a record of 3 fields, whose field 0 is one of 2
            let n: usize = a.parse().unwrap(); let mut mk = |w: &mut World, fs: Vec<V>| { w.lists.push(fs); let l = w.lists.len() as u16 - 1; w.recs.push((0, l)); (l, w.recs.len() as u16 - 1) };
            let mut at = |w: &mut World, c: u8| { w.atoms.push(-1); let i = w.atoms.len() as u16 - 1; w.names.insert((1, i, 0), c); V::Atom(i) };
            let i2: Vec<V> = (0..1 + n % 2).map(|i| at(&mut w, 54 + i as u8)).collect(); let i2n = i2.len(); let (l2, r2) = mk(&mut w, i2); w.names.insert((2, r2, 0), 50); w.names.insert((0, l2, 0), 51); w.names.insert((0, l2, 1), 52); if i2n > 1 { w.names.insert((0, l2, 2), 53); }
            let mut i1 = vec![V::Rec(r2)]; for i in 0..n { i1.push(at(&mut w, 57 + i as u8)); } let (l1, r1) = mk(&mut w, i1); w.names.insert((2, r1, 0), 30); w.names.insert((0, l1, 0), 46); w.names.insert((0, l1, 1), 47);
            let mut f = vec![V::Rec(r1)]; for i in 1..n { f.push(at(&mut w, 30 + i as u8)); } let (l0, r0) = mk(&mut w, f); for i in 0..=n { w.names.insert((0, l0, i as u16), 40 + i as u8); } w.names.insert((2, r0, 0), 5);
            if kind == "rec1" { w.recs[r0 as usize].0 = 1; } w.x = if kind != "list" { V::Rec(r0) } else { V::List(l0, 0) }; w.l = V::List(l0, 0); }
        "chain" => { // ctx = 0 [tx, red, info]; info = 1 [ref, some]; some = 0 [datum]; datum = 0 [d0, d1(, d2)]
            let nd: usize = a.parse().unwrap(); let mut at = |w: &mut World, c: u8| { w.atoms.push(-1); let i = w.atoms.len() as u16 - 1; w.names.insert((1, i, 0), c); V::Atom(i) };
            let d: Vec<V> = (0..nd).map(|i| at(&mut w, 30 + i as u8)).collect(); w.lists.push(d); w.recs.push((0, 0)); for i in 0..=nd { w.names.insert((0, 0, i as u16), 40 + i as u8); } w.names.insert((2, 0, 0), 5);
            w.lists.push(vec![V::Rec(0)]); w.recs.push((0, 1)); w.names.insert((2, 1, 0), 45); w.names.insert((0, 1, 0), 46); w.names.insert((0, 1, 1), 48);
            let r = at(&mut w, 57); w.lists.push(vec![r, V::Rec(1)]); w.recs.push((1, 2)); w.names.insert((2, 2, 0), 50); w.names.insert((0, 2, 0), 51); w.names.insert((0, 2, 1), 52); w.names.insert((0, 2, 2), 53);
            let (t, rd) = (at(&mut w, 58), at(&mut w, 59)); w.lists.push(vec![t, rd, V::Rec(2)]); w.recs.push((0, 3)); w.x = V::Rec(3); w.l = V::List(3, 0); for i in 0..4 { w.names.insert((0, 3, i), 60 + i as u8); } }
        _ => panic!("world {}", spec),
    } w
}
// ---- reading skeletons: the notation of lab/uplc.py, ?name a hole (same name, same hole), L T H K X E symbols
struct Rd { toks: Vec<String>, i: usize, names: HashMap<String, u32> }
impl Rd {
    fn node(&self, g: &mut Eng, k: K, a: u32, b: u32, c: u32) -> u32 { g.n.push(Node { k, a, b, c, parent: NIL, ctx: BODY, scope: NIL, redex: false, uses: 0, lst: false, fu: 0, data: false, sk: true, lst2: false }); g.n.len() as u32 - 1 }
    fn read(&mut self, g: &mut Eng, env: &mut Vec<String>, sc: u32) -> u32 {
        let t = self.toks[self.i].clone(); self.i += 1;
        if t == "[" { let mut f = self.read(g, env, sc); while self.toks[self.i] != "]" { let a = self.read(g, env, sc); f = self.node(g, K::App, f, a, 0); } self.i += 1; return f; }
        if t == "(" { let h = self.toks[self.i].clone(); self.i += 1;
            let r = if h == "\\" { let mut ns = vec![]; loop { let x = self.toks[self.i].clone(); if self.toks[self.i + 1] == ")" && !ns.is_empty() || x == "(" || x == "[" || x.starts_with('?') { break; } ns.push(x); self.i += 1; }
                    fn lam(r: &mut Rd, g: &mut Eng, env: &mut Vec<String>, sc: u32, ns: &[String]) -> u32 { if ns.is_empty() { return r.read(g, env, sc); } let me = r.node(g, K::Lam, 0, 0, 0); g.sc.push((me, sc)); let s2 = g.sc.len() as u32 - 1; env.push(ns[0].clone()); let b = lam(r, g, env, s2, &ns[1..]); env.pop(); g.n[me as usize].a = b; if g.n[b as usize].k != K::Hole || true { g.n[b as usize].lst2 = true; } me }
                    lam(self, g, env, sc, &ns) }
                else if h == "case" { let s = self.read(g, env, sc); let b = self.read(g, env, sc); if self.toks[self.i] == ")" { self.node(g, K::Case1, s, b, 0) } else { let c = self.read(g, env, sc); self.node(g, K::Case2, s, b, c) } }
                else { panic!("{}", h) };
            assert!(self.toks[self.i] == ")", "{:?}", &self.toks[self.i..]); self.i += 1; return r; }
        if let Some(p) = env.iter().rposition(|x| *x == t) { return self.node(g, K::Var, (env.len() - 1 - p) as u32, 0, 0); }
        if t.starts_with('?') { if let Some(h) = self.names.get(&t) { return *h; } let h = g.hole(NIL, if t.starts_with("?!") { ARG } else { BODY }, sc); g.holes += 1; if sc != NIL { g.fresh += 1; g.n[h as usize].parent = g.sc[sc as usize].0; } self.names.insert(t, h); return h; }
        if let Some(b) = BI.iter().position(|b| b.0 == t) { return self.node(g, K::Bi, b as u32, 0, 0); }
        if let Ok(i) = t.parse::<i32>() { return self.node(g, K::Int, i as u32, 0, 0); }
        if t == "error" { return self.node(g, K::Err, 0, 0, 0); }
        assert!(t.len() == 1, "{}", t); self.node(g, K::Sym, t.as_bytes()[0] as u32, 0, 0)
    }
}
fn main() {
    let a: Vec<String> = std::env::args().collect(); let src = std::fs::read_to_string(&a[1]).unwrap();
    let opt = |k: &str, d: f64| a.iter().find_map(|x| x.strip_prefix(&format!("{}=", k)).map(|v| v.parse().unwrap())).unwrap_or(d);
    let mut g = Eng { n: vec![], env: vec![], kon: vec![], sc: vec![], probes: vec![], leaves: vec![], used: [false; 26], bi: vec![], ints: vec![], unused: 0, missing: 0, holes: 0, bits: 0, maxb: a[2].parse().unwrap(), price: opt("price", 0.0),
        steps: vec![], pats: vec![0; 8], pol: opt("neg", 0.0) == 1.0, fd: false, allow_err: true, minuse: opt("minuse", 2.0) as u8, found: HashMap::new(), count: 0, t0: Instant::now(), secs: opt("secs", 60.0), stop: false, wsum: 0.0, polname: false, distinct: 0, progress: 0, slack: opt("sample", 0.0) as u32, loops: false, dups: 0, ones: 0, two: 0, mdata: 0, poly: opt("poly", 0.0) == 1.0, fresh: 0, nv: 24, nl: 24, hneed: 0, hused: 0, eqneed: 0, eqs: 0, joint: false, mmax: opt("mmax", 0.0) as u32, scan: false };
    let capx = opt("cap", 0.0) as u32; let mut names = HashMap::new(); let mut roots: HashMap<String, u32> = HashMap::new();
    for l in src.lines() { let l = l.split(';').next().unwrap().trim(); if l.is_empty() { continue; } let (c, r) = l.split_once(' ').unwrap_or((l, ""));
        match c { "leaves" => g.leaves = r.split_whitespace().map(|x| x.as_bytes()[0]).collect(), "bi" => g.bi = r.split_whitespace().map(|x| BI.iter().position(|b| b.0 == x).expect(x) as u8).collect(), "ints" => g.ints = r.split_whitespace().map(|x| x.parse().unwrap()).collect(), "fd" => g.fd = true, "loops" => g.loops = true, "dups" => g.dups = r.parse().unwrap(), "eqneed" => g.eqneed = 1, "scan" => g.scan = true, "joint" => g.joint = true, "hneed" => g.hneed = r.parse().unwrap(), "need" => { let m: u16 = r.parse().unwrap(); g.nv |= m; g.nl |= m; } "nv" => g.nv = r.parse().unwrap(), "nl" => g.nl = r.parse().unwrap(),
            // probe hit|end GROUP CAP WEIGHT WORLD TERM
            "probe" => { let v: Vec<&str> = r.splitn(6, ' ').collect(); let txt = v[5].to_string();
                let root = if let Some(x) = roots.get(&txt) { *x } else { let t = txt.replace("(", " ( ").replace(")", " ) ").replace("[", " [ ").replace("]", " ] "); let mut rd = Rd { toks: t.split_whitespace().map(|x| x.to_string()).collect(), i: 0, names: std::mem::take(&mut names) }; let x = rd.read(&mut g, &mut vec![], NIL); names = rd.names; roots.insert(txt.clone(), x); x };
                g.probes.push(Probe { val: v[0] == "val", open: v[0] == "open", root, w: world(v[4]), end: v[0] == "end", group: v[1].parse().unwrap(), cap: v[2].parse::<u32>().unwrap() + capx, wt: v[3].parse().unwrap(), name: v[4].into() }); }
            _ => panic!("{}", c) } }
    g.unused = g.leaves.len() as u32; g.steps = vec![0; g.probes.len()];
    std::thread::Builder::new().stack_size(1 << 30).spawn(move || {
        let f0 = Fg { f1: g.dups, ..Fg::default() }; g.start(0, f0);
        println!("{} max {} bits{}: {} fills, {} right terms, {:.1} s{}", a[1], g.maxb, if g.price > 0.0 { format!(", price {}", g.price) } else { "".into() }, g.count, g.distinct, g.t0.elapsed().as_secs_f64(), if g.stop { "  STOPPED, NOT COMPLETE" } else { "  complete" });
        let ng = g.probes.iter().map(|p| p.group).max().unwrap() + 1; let show = opt2(&a, "show", 12);
        if opt2(&a, "quiet", 0) == 1 { return; } let mut ks: Vec<_> = g.found.iter().collect(); ks.sort_by_key(|(_, v)| v.iter().map(|x| x.0).min());
        let top = opt2(&a, "classes", 40);
        println!("steps of: {}", g.probes.iter().map(|p| p.name.clone()).collect::<Vec<_>>().join(" "));
        for (k, v) in ks.iter().take(top) { println!("== {}", k[..ng].iter().map(|p| pname(*p)).collect::<Vec<_>>().join(" | ")); let mut v = (*v).clone(); v.sort(); for x in v.iter().take(show) { let l: Vec<String> = x.1.iter().map(|c| format!("{:.1}", *c as f64 / 692.0)).collect(); println!("  {} bits, steps [{}]  {}", x.0, l.join(", "), x.2); } }
        if ks.len() > top { println!("({} classes more)", ks.len() - top); }
    }).unwrap().join().unwrap();
}
fn opt2(a: &Vec<String>, k: &str, d: usize) -> usize { a.iter().find_map(|x| x.strip_prefix(&format!("{}=", k)).map(|v| v.parse().unwrap())).unwrap_or(d) }
