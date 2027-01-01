//! typed: two-of-three skeletons from templates with holes, pruned by the kind of every value. See memo.md.
//! A program is run on small cases with keys as numbers. A hole is filled only when a case that must open gets there AND something looks at its value:
//! an argument stays undecided until it's applied, taken apart, compared or handed out, so what it may be is known from what's done with it.
//! Pieces with fixed price: FLD (fields of tx from 8 on), OPT (the option as a list [o]), (HL e) #headList, (UL e) #unListData, (KO e) the keys of o, (eq x y miss hit).
use std::sync::{atomic::*, Arc, Mutex};
use std::time::Instant;
const NO: u16 = u16::MAX;
const NIL: u32 = u32::MAX;
const ST: f32 = 6.9236;
// heads
const UND: u8 = 0; const VAR: u8 = 1; const LAM: u8 = 2; const UNIT: u8 = 3; const HOPT: u8 = 4; const HFLD: u8 = 5; const HEQ: u8 = 6; const HERR: u8 = 7;
// elims
const OPEN: u8 = 0; const SHUT: u8 = 1; const APP: u8 = 2; const CASE: u8 = 3; const WHL: u8 = 4; const WUL: u8 = 5; const WKO: u8 = 6;
#[derive(Clone, Copy, PartialEq, Debug)]
enum V { U, Key(u8), Sig(u8), KL(u8), SL(u8), OL(u8), FL(u8), RL(u8), RO, SF, J, B(bool), Clo(u16, u32), Th(u32), X }
#[derive(Clone, Copy, Debug)]
struct Pos { h: u8, lv: u8, d: u8, min: u8, a: u16, b: u16, el: u16, sc: u16, up: u8, par: u16, g: u8 } // up: 1 = argument of a let, 2 = body of a lambda, 3 = another argument, 4 = first branch of a case; par: whose argument
#[derive(Clone, Copy, Debug)]
struct El { k: u8, d: u8, a: u16, b: u16, nx: u16, sc: u16, own: u16, first: bool, pv: u16, debt: bool, un: bool }
#[derive(Clone, Copy)]
struct Sc { lam: u16, up: u16 }
#[derive(Clone, Copy)]
struct Lam { uses: u8, need: u8, imm: bool, mac: bool, ind: u8, pend: u8 }
#[derive(Clone, Copy)]
struct Th { p: u16, pre: bool, env: u32, rec: u32, prev: u32 }
#[derive(Clone, Copy)]
struct Rec { v: V, m: u64, nx: u32 } // a thunk's value for the cases of m
#[derive(Clone, Copy, Default)]
struct Set { all: u64, ok: u64, sc: u64, has: [u64; 9], eq: [[u64; 8]; 3] }
impl Set { fn new(c: &[Case]) -> Set { let mut s = Set::default(); for (i, c) in c.iter().enumerate() { let b = 1u64 << i; s.all |= b; if c.ok { s.ok |= b; } if c.scored { s.sc |= b; } for (j, x) in c.seq.iter().enumerate() { s.has[j] |= b; if *x < 3 { s.eq[*x as usize][j] |= b; } } } s } }
#[derive(Clone, Copy)]
struct Kf { t: u8, v: V, el: u16, env: u32, nx: u32 } // t: 0 Arg v, 1 El el env, 2 Force v=Th, 3 Case el env, 4 HL, 5 UL, 6 KO, 7 EqX pos=el env, 8 EqY v=key
#[derive(Clone, Copy, PartialEq, Debug)]
enum S { Eval(u16, u32), Elim(V, u16, u32), Ret(V), BranchB(u16, u32), Acc, Dead, Fin }
#[derive(Clone, Copy)]
struct Run { s: S, blk: bool, k: u32, tl: u32, cost: f32, last: f32, at: f32, steps: u16, hits: u8, miss: u8, f: u8, m: u64 }
enum Tr { P(u16, Pos), E(u16, El), T(u32, u32), L(u16, Lam) }
#[derive(Clone)]
struct Case { seq: Vec<u8>, ok: bool, scored: bool }
#[derive(Clone, Copy)]
struct Sv { np: usize, ne: usize, ns: usize, nen: usize, nk: usize, nt: usize, nr: usize, nl: usize, tr: usize, runs: usize, bits: i32, mins: i32, holes: i32, cur: u8, last: i32, g: [i32; 6], u: i32, debt: i32, fl: bool, op: bool, eq: bool, ul: bool, ko: bool, e2: bool }
/// writes a state down so that two programs whose rest runs the same way get the same hash
#[derive(Default)]
struct Can { h: u64, n: u32, pos: Vec<(u32, u32)>, th: Vec<(u32, u32)>, env: Vec<(u32, u32, u32)> }
impl Can { #[inline] fn w(&mut self, x: u64) { self.h = (self.h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15); self.h ^= self.h >> 29; } }
struct W {
    can: Can,
    p: Vec<Pos>, e: Vec<El>, sc: Vec<Sc>, lam: Vec<Lam>, lets: Vec<u16>, env: Vec<(V, u32)>, k: Vec<Kf>, t: Vec<Th>, rec: Vec<Rec>, tr: Vec<Tr>, runs: Vec<Run>, set: Set,
    s: Sv, lim: f32, base: f32, fin: bool, nodes: u64, sh: Arc<Sh>, o: O, stack: Vec<Run>, depth: usize, leaf: usize, id: usize, hoist: bool, dry: bool, kinds: Vec<(u8, u16)>, kn: Vec<(String, String)>, kp: u16, gm: [i32; 6], gc: [u8; 6], ng: usize, gm2: u32, dups: u64, nmac: i32, xu: i32, hist: Vec<u64>,
}
#[derive(Clone, Copy)]
struct O { split: usize, tx: bool, wrap: bool, show: usize, sub: bool, maxsteps: u16, noeq2: bool, sample: u64, cmin: i32, cmax: i32, glue: f32, first: f32, eager: bool, eqs: usize, pi: usize, pn: usize }
struct Sh { stop: AtomicBool, claimed: Vec<AtomicU8>, leaves: AtomicUsize, done: AtomicUsize, found: Mutex<Vec<(f32, i32, String)>>, bad: Mutex<Vec<(usize, String)>>, nbad: AtomicU64, t0: Instant, secs: f64, full: Vec<Case>, sets: Vec<Set>, tab: Vec<(AtomicU64, AtomicU64)>, dups: AtomicU64, nodes: AtomicU64, log: Option<Mutex<(std::fs::File, Instant)>>, total: AtomicUsize }

fn price(bits: i32, run: f32) -> f32 { 44.0 * (((bits + 1 + 7) / 8 + 2) as f32) + run }
const C_FLD: f32 = 9.0 * ST + 3.62 + 9.65; const C_OPT: f32 = 10.0 * ST + 3.62 + 7.84 + 8.78; const C_HL: f32 = 3.0 * ST + 7.843; const C_UL: f32 = 2.0 * ST + 3.715; const C_KO: f32 = 8.0 * ST + 3.62 + 7.843 + 3.715; const C_EQ: f32 = 3.0 * ST + 80.55;
impl W {
    fn setp(&mut self, i: u16, n: Pos) { self.tr.push(Tr::P(i, self.p[i as usize])); self.p[i as usize] = n; }
    fn sete(&mut self, i: u16, n: El) { self.tr.push(Tr::E(i, self.e[i as usize])); self.e[i as usize] = n; }
    fn sett(&mut self, i: u32, v: V, m: u64) { let old = self.t[i as usize].rec; self.tr.push(Tr::T(i, old)); self.rec.push(Rec { v, m, nx: old }); self.t[i as usize].rec = (self.rec.len() - 1) as u32; }
    #[inline] fn tv(&self, t: u32, m: u64) -> V { let mut r = self.t[t as usize].rec; while r != NIL { let x = &self.rec[r as usize]; if x.m & m != 0 { return x.v; } r = x.nx; } V::X }
    fn setl(&mut self, i: u16, l: Lam) { self.tr.push(Tr::L(i, self.lam[i as usize])); self.lam[i as usize] = l; }
    fn newp(&mut self, d: u8, sc: u16, min: u8, up: u8) -> u16 {
        self.p.push(Pos { h: UND, lv: 0, d, min, a: NO, b: NO, el: NO, sc, up, par: NO, g: self.s.cur }); self.lam.push(Lam { uses: 0, need: 0, imm: false, mac: false, ind: 0, pend: 0 }); self.s.mins += min as i32; self.s.holes += 1; (self.p.len() - 1) as u16
    }
    fn newe(&mut self, k: u8, d: u8, sc: u16, own: u16, first: bool) -> u16 { self.e.push(El { k, d, a: NO, b: NO, nx: NO, sc, own, first, pv: NO, debt: false, un: false }); (self.e.len() - 1) as u16 }
    #[inline(never)] fn save(&mut self) -> Sv { let mut s = self.s; s.np = self.p.len(); s.ne = self.e.len(); s.ns = self.sc.len(); s.nen = self.env.len(); s.nk = self.k.len(); s.nt = self.t.len(); s.nr = self.rec.len(); s.nl = self.lets.len(); s.runs = self.runs.len(); s.tr = self.tr.len(); self.stack.extend_from_slice(&self.runs); s }
    #[inline(never)] fn undo(&mut self, s: &Sv, keep: bool) {
        while self.tr.len() > s.tr { match self.tr.pop().unwrap() { Tr::P(i, p) => self.p[i as usize] = p, Tr::E(i, e) => self.e[i as usize] = e, Tr::T(i, v) => self.t[i as usize].rec = v, Tr::L(i, l) => self.lam[i as usize] = l } }
        self.p.truncate(s.np); self.lam.truncate(s.np); self.e.truncate(s.ne); self.sc.truncate(s.ns); self.env.truncate(s.nen); self.k.truncate(s.nk); self.t.truncate(s.nt); self.rec.truncate(s.nr); self.lets.truncate(s.nl); self.s = *s;
        let n = s.runs; let b = self.stack.len() - n; self.runs.clear(); self.runs.extend_from_slice(&self.stack[b..]); if !keep { self.stack.truncate(b); }
    }
    #[inline] fn look(&self, mut env: u32, d: u8, lv: u8, m: u64) -> V { for _ in 0..(d - 1 - lv) { env = self.env[env as usize].1; } self.res(self.env[env as usize].0, m) }
    #[inline] fn res(&self, mut v: V, m: u64) -> V { while let V::Th(t) = v { let w = self.tv(t, m); if w == V::X { break; } v = w; } v }
    fn undecided(&self, v: V) -> bool { if let V::Th(t) = v { self.p[self.t[t as usize].p as usize].h == UND } else { false } }
    #[inline] fn pushk(&mut self, r: &mut Run, t: u8, v: V, el: u16, env: u32) { self.k.push(Kf { t, v, el, env, nx: r.k }); r.k = (self.k.len() - 1) as u32; }
    fn list(&self, m: u64, v: V) -> Option<Option<(V, V)>> { // None: not a list; Some(None): empty
        match v {
            V::KL(i) => Some(if i < 3 { Some((V::Key(i), V::KL(i + 1))) } else { None }),
            V::SL(i) => Some(if self.set.has[i as usize] & m != 0 { Some((V::Sig(i), V::SL(i + 1))) } else { None }),
            V::OL(i) => Some(if i == 0 { Some((V::RO, V::OL(1))) } else { None }),
            V::FL(i) => Some(if i < 8 { Some((if i == 0 { V::SF } else { V::J }, V::FL(i + 1))) } else { None }),
            V::RL(i) => Some(if i < 2 { Some((V::J, V::RL(i + 1))) } else { None }),
            _ => None,
        }
    }
    /// goes on with run i until it stops at something undecided, ends or fails
    #[inline(never)] fn go(&mut self, i: usize) {
        let mut r = self.runs[i]; r.blk = false;
        loop {
            r.steps += 1; if r.steps > self.o.maxsteps { r.s = S::Dead; break; }
            match r.s {
                S::Eval(p, env) => {
                    let n = self.p[p as usize];
                    match n.h {
                        UND => { if self.fin { r.s = S::Dead; } else { r.blk = true; } break; }
                        VAR => { r.cost += ST; let v = self.look(env, n.d, n.lv, r.m); r.s = S::Elim(v, n.el, env); }
                        LAM => { r.cost += ST; r.s = S::Elim(V::Clo(n.a, env), n.el, env); }
                        UNIT => { r.cost += ST; r.s = S::Elim(V::U, n.el, env); }
                        HOPT => { r.cost += C_OPT; r.f |= 1; r.s = S::Elim(V::OL(0), n.el, env); }
                        HFLD => { r.cost += C_FLD; r.f |= 2; r.s = S::Elim(V::FL(0), n.el, env); }
                        HEQ => {
                            if !self.fin && self.kp == p && !self.kinds.is_empty() { let mut z = 0;
                                for &(lv, bp) in &self.kinds { let v = self.look(env, n.d, lv, r.m); let ok = match v { V::KL(_) => bp == NO, V::Clo(b, _) => bp != NO && self.p[bp as usize].a == b, V::Th(t) => { if self.o.eager || self.p[self.t[t as usize].p as usize].h != UND { z = 2; break; } true } _ => false }; if !ok { z = 1; break; } }
                                if z == 1 { r.s = S::Dead; break; }
                                if z == 2 { let &(lv, bp) = self.kinds.iter().find(|q| if let V::Th(t) = self.look(env, n.d, q.0, r.m) { self.o.eager || self.p[self.t[t as usize].p as usize].h != UND } else { false }).unwrap(); let v = self.look(env, n.d, lv, r.m); self.pushk(&mut r, 12, V::X, p, env); self.pushk(&mut r, 11, V::X, bp, 0); r.s = S::Ret(v); continue; } }
                            r.at = r.cost; self.pushk(&mut r, 1, V::X, n.el, env); self.pushk(&mut r, 7, V::X, n.b, env); r.s = S::Eval(n.a, env); }
                        _ => { r.s = S::Dead; break; }
                    }
                }
                S::Elim(v, el, env) => {
                    let v = self.res(v, r.m); let e = self.e[el as usize];
                    match e.k {
                        OPEN => {
                            if let V::Th(t) = v { if !self.undecided(v) { let th = self.t[t as usize]; self.pushk(&mut r, 1, V::X, el, env); self.pushk(&mut r, 2, v, 0, 0); if th.pre { r.cost -= ST; } r.s = S::Eval(th.p, th.env); continue; } }
                            if self.fin { r.s = S::Ret(v); continue; }
                            r.s = S::Elim(v, el, env); r.blk = true; break;
                        }
                        SHUT => r.s = S::Ret(v),
                        APP => {
                            r.cost += ST; if self.e[e.nx as usize].k != SHUT { self.pushk(&mut r, 1, V::X, e.nx, env); }
                            let a = self.p[e.a as usize]; let sh = a.h != UND && a.el != NO && self.e[a.el as usize].k == SHUT;
                            r.cost += ST;
                            let x = if sh && a.h == VAR { self.look(env, a.d, a.lv, r.m) } else if sh && a.h == LAM { V::Clo(a.a, env) } else if sh && a.h == UNIT { V::U } else {
                                r.cost -= ST; if a.h == UND { r.cost += ST; }
                                self.t.push(Th { p: e.a, pre: a.h == UND, env, rec: NIL, prev: r.tl }); r.tl = (self.t.len() - 1) as u32; V::Th(r.tl) };
                            self.pushk(&mut r, 0, x, 0, 0); r.s = S::Ret(v);
                        }
                        CASE => { r.cost += ST; if self.e[e.nx as usize].k != SHUT { self.pushk(&mut r, 1, V::X, e.nx, env); } self.pushk(&mut r, 3, V::X, el, env); r.s = S::Ret(v); }
                        w => { if self.e[e.nx as usize].k != SHUT { self.pushk(&mut r, 1, V::X, e.nx, env); } self.pushk(&mut r, w, V::X, 0, 0); r.s = S::Ret(v); }
                    }
                }
                S::BranchB(el, env) => { let b = self.e[el as usize].b; if b == NO { if self.fin { r.s = S::Dead; } else { r.blk = true; } break; } r.s = S::Eval(b, env); }
                S::Ret(v) => {
                    let v = self.res(v, r.m);
                    if r.k == NIL { r.s = S::Fin; if !self.o.wrap && v != V::U { r.s = S::Dead; break; } continue; }
                    let f = self.k[r.k as usize];
                    if let V::Th(t) = v {
                        if f.t != 1 && f.t != 2 { let th = self.t[t as usize]; self.pushk(&mut r, 2, v, 0, 0); if th.pre { r.cost -= ST; } r.s = S::Eval(th.p, th.env); continue; }
                    }
                    if let (V::SL(i), 3 | 4) = (v, f.t) { let h = self.set.has[i as usize] & r.m; if h != 0 && h != r.m { let mut o = r; o.s = S::Ret(v); o.m = r.m & !h; self.runs.push(o); r.m = h; } }
                    if let (V::Sig(b), 8, V::Key(a)) = (v, f.t, f.v) { let h = self.set.eq[a as usize][b as usize] & r.m; if h != 0 && h != r.m { let mut o = r; o.s = S::Ret(v); o.m = r.m & !h; self.runs.push(o); r.m = h; } }
                    r.k = f.nx;
                    match f.t {
                        0 => if let V::Clo(b, e) = v { self.env.push((f.v, e)); r.s = S::Eval(b, (self.env.len() - 1) as u32); } else { r.s = S::Dead; break; },
                        1 => r.s = S::Elim(v, f.el, f.env),
                        2 => { if let V::Th(t) = f.v { if self.tv(t, r.m) == V::X && v != f.v { self.sett(t, v, r.m); } else if v == f.v { r.s = S::Dead; break; } } r.s = S::Ret(v); }
                        3 => {
                            let e = self.e[f.el as usize];
                            match v {
                                V::U => { if e.b != NO { r.s = S::Dead; break; } r.s = S::Eval(e.a, f.env); }
                                V::B(b) => { if b { r.s = S::BranchB(f.el, f.env); } else { r.s = S::Eval(e.a, f.env); } }
                                _ => match self.list(r.m, v) {
                                    None => { r.s = S::Dead; break; }
                                    Some(None) => r.s = S::BranchB(f.el, f.env),
                                    Some(Some((h, t))) => { if let V::KL(_) = v { r.f |= 32; } if let V::SL(_) = v { r.f |= 64; } self.pushk(&mut r, 0, t, 0, 0); self.pushk(&mut r, 0, h, 0, 0); r.s = S::Eval(e.a, f.env); }
                                },
                            }
                        }
                        4 => { if let Some(Some((h, _))) = self.list(r.m, v) { r.cost += C_HL; if let V::KL(_) = v { r.f |= 32; } if let V::SL(_) = v { r.f |= 64; } r.s = S::Ret(h); } else { r.s = S::Dead; break; } }
                        5 => { if v == V::SF { r.cost += C_UL; r.f |= 4; r.s = S::Ret(V::SL(0)); } else { r.s = S::Dead; break; } }
                        6 => { if v == V::RO { r.cost += C_KO; r.f |= 8; r.s = S::Ret(V::KL(0)); } else { r.s = S::Dead; break; } }
                        11 => { let ok = match v { V::KL(_) => f.el == NO, V::Clo(b, _) => f.el != NO && self.p[f.el as usize].a == b, _ => false }; if !ok { r.s = S::Dead; break; } let g = self.k[r.k as usize]; r.k = g.nx; r.s = S::Eval(g.el, g.env); }
                        7 => { if let V::Key(_) = v { self.pushk(&mut r, 8, v, 0, 0); r.s = S::Eval(f.el, f.env); } else { r.s = S::Dead; break; } }
                        _ => { if let (V::Key(a), V::Sig(b)) = (f.v, v) { let e = self.set.eq[a as usize][b as usize] & r.m != 0; r.cost += C_EQ; r.last = r.cost; r.at = -1.0; /* charged here, together with hits/miss, or lb counts it twice */ if e { r.hits += 1; } else { r.miss += 1; } r.s = S::Ret(V::B(e)); } else { r.s = S::Dead; break; } }
                    }
                }
                S::Fin => { // what was handed over and never looked at is run too: its price counts, and it may fail
                    if r.tl == NIL { r.s = S::Acc; break; }
                    let t = r.tl; let th = self.t[t as usize]; r.tl = th.prev;
                    if self.tv(t, r.m) == V::X { if self.p[th.p as usize].h == UND { if r.m & !self.set.ok != 0 && !self.fin { r.f |= 16; } } else { self.pushk(&mut r, 9, V::X, 0, 0); self.pushk(&mut r, 2, V::Th(t), 0, 0); if th.pre { r.cost -= ST; } r.s = S::Eval(th.p, th.env); } }
                }
                S::Acc | S::Dead => break,
            }
            if let S::Ret(_) = r.s { if r.k != NIL && self.k[r.k as usize].t == 9 { r.k = NIL; r.s = S::Fin; } }
        }
        self.runs[i] = r;
    }
    #[inline(never)] fn lb(&self) -> f32 { // xu: uses still missing by letsok
        let s = &self.s; let mut b = s.bits + s.mins + s.debt; let mut gx = 0; for i in 1..6 { gx += (self.gm[i] - s.g[i]).max(0); } let mut items = 0;
        if !s.fl { b += 108 - 12; items += 1; } else if !s.ul { b += 15; }
        if !s.op { b += 147 - 12; items += 1; } else if !s.ko { b += 55; }
        if !s.eq { b += 70 - 12; items += 4; }
        let k = (s.u + self.xu - s.holes - items).max(0); let mut ub = 16 * k;
        if k > 0 { // a use costs 16 as an argument of its own, 13 as the nil branch a case still lacks (2 if that branch is already owed); a new case with two branches takes two for 31
            let mut o = 0; for e in &self.e { if e.k == CASE && !e.un && e.b == NO { o += 1; } } let d = s.debt / 11; let kd = k.min(d); let ko = (k - kd).min((o - d).max(0)); ub -= 14 * kd + 3 * ko + (k - kd - ko) / 2; }
        let (mut fm, mut em) = (0, 0); // fm: open holes dearer than their least size; em: values that need one more step
        let mut seen = [NO; 12]; let mut ns = 0;
        for r in &self.runs { if r.blk && r.m & self.set.ok != 0 { if let S::Eval(p, _) = r.s { if !seen[..ns].contains(&p) && ns < 12 { seen[ns] = p; ns += 1; let w = self.want(r.k); let m = self.p[p as usize].min as i32; let f = if w == 0 || w == 2 || w == 8 { 10 } else { 12 }; fm += (f - m).max(0); } } else if let S::Elim(v, e, _) = r.s { let w = self.want(r.k); let v = self.res(v, r.m); if ns < 12 && !seen[..ns].contains(&(e | 0x8000)) && !self.isfit(v, w) && !(v == V::SF && !s.ul) && !(v == V::RO && !s.ko) { seen[ns] = e | 0x8000; ns += 1; em += 12; } } } }
        b += gx.max(fm + ub.max(em)).max(0); /* one and the same bits can serve all of these, so the largest and never a sum; pieces still to come (UL, KO) are charged above */
        let (mut c, mut done, mut need) = (0.0, 0, 0); let mut cred = 0.0; // steps already made towards the next comparison; after a first hit 4 are enough
        for r in &self.runs { for _ in 0..(r.m & self.set.sc).count_ones() { c += r.cost; done += (r.hits + r.miss) as i32; need += r.miss as i32 + (r.hits as i32).max(2);
            let g = self.o.glue * ST; let e = if r.at >= 0.0 { cred += (r.cost - r.at).min(2.0 * ST); r.at } else { r.cost }; cred += if r.hits + r.miss == 0 { g } else { (e - r.last).min(g) }; /* before the first comparison only --first counts */ if r.hits < 2 { cred += (self.o.glue - 4.0).max(0.0) * ST; } if r.f & 1 == 0 { c += C_OPT; } if r.f & 2 == 0 { c += C_FLD; } if r.f & 4 == 0 { c += C_UL; } if r.f & 8 == 0 { c += C_KO; } if r.hits + r.miss == 0 { let mut z = r.cost; if r.f & 1 != 0 { z -= C_OPT; } if r.f & 2 != 0 { z -= C_FLD; } if r.f & 4 != 0 { z -= C_UL; } if r.f & 8 != 0 { z -= C_KO; }
                let mut o = 0.0; if r.f & 32 == 0 { o += 2.0; } if r.f & 64 == 0 { o += 2.0; } c += (o * ST).max(self.o.first * ST - z); } if r.hits < 2 { c += ST; } } }
        if need > self.o.cmax { return 1e9; } let rem = (need.max(self.o.cmin) - done).max(0) as f32; c += rem * (C_EQ + 3.0 * ST) + (rem * self.o.glue * ST - cred).max(0.0);
        price(b, self.base + c / 3.0)
    }
    /// what the top of the stack wants: 0 anything, 1 a function, 2 a list or unit, 3 a list, 4 SF, 5 RO, 6 key, 7 signer
    fn want(&self, mut k: u32) -> u8 {
        while k != NIL { let f = self.k[k as usize]; match f.t { 2 => k = f.nx, 0 => return 1, 1 | 9 => return 0, 3 => return 2, 4 => return 3, 5 => return 4, 6 => return 5, 11 => return if f.el == NO { 3 } else { 1 }, 7 => return 6, _ => return 7 } }
        if self.o.wrap { 0 } else { 8 }
    }
    fn fits(&self, v: V, w: u8) -> bool { // can v, or something made from it, be what's wanted
        match v { V::Key(_) => w == 0 || w == 6, V::Sig(_) => w == 0 || w == 7, V::J => w == 0, _ => true }
    }
    fn isfit(&self, v: V, w: u8) -> bool { // v itself
        if w == 0 { return true; }
        match v { V::Key(_) => w == 6, V::Sig(_) => w == 7, V::J => false, V::Clo(..) => w == 1, V::U => w == 2 || w == 8, V::RO => w == 5, V::SF => w == 4, V::Th(_) | V::X => true, V::B(_) => false, _ => w == 2 || w == 3 }
    }
    fn dec(&mut self, p: u16) { let m = self.p[p as usize].min as i32; self.s.mins -= m; self.s.holes -= 1; }
    #[inline(never)] fn step(&mut self) {
        let t = self.s.bits + self.s.mins; self.s.g[self.s.cur as usize] += t - self.s.last; self.s.last = t;
        let mut i = 0; while i < self.runs.len() { i += 1; let i = i - 1;
            let r = self.runs[i]; if matches!(r.s, S::Acc | S::Dead) { continue; }
            if r.blk { let rdy = match r.s { S::Eval(p, _) => self.p[p as usize].h != UND, S::Elim(_, e, _) => self.e[e as usize].k != OPEN, S::BranchB(e, _) => self.e[e as usize].b != NO, _ => true }; if !rdy { continue; } }
            self.go(i); let r = self.runs[i];
            if matches!(r.s, S::Dead) && r.m & self.set.ok != 0 { return; }
            if matches!(r.s, S::Acc) && r.m & !self.set.ok != 0 && r.f & 16 == 0 { return; }
            if matches!(r.s, S::Acc) && r.hits < 2 && r.m & self.set.ok != 0 { return; } // nobody is let in before two matches were seen
        }
        self.xu = 0; if self.lb() > self.lim || !self.letsok() || (self.xu > 0 && self.lb() > self.lim) { return; }
        self.nodes += 1;
        if !self.sh.tab.is_empty() && self.depth > self.o.split {
            let h = self.canon(); let c: f32 = self.runs.iter().map(|r| r.cost * (r.m & self.set.sc).count_ones() as f32).sum(); let (b, c) = ((self.s.bits + self.s.mins) as u64, (c * 4.0) as u64);
            let sh = self.sh.clone(); let e = &sh.tab[(h >> 41) as usize]; let k = e.0.load(Ordering::Relaxed); let x = e.1.load(Ordering::Relaxed);
            if k == h ^ x { let (b2, c2) = (x >> 40, x & 0xffffffffff); if b2 <= b && c2 <= c + 1 { self.dups += 1; return; } if !(b <= b2 && c <= c2 + 1) { } else { let y = b << 40 | c; e.1.store(y, Ordering::Relaxed); e.0.store(h ^ y, Ordering::Relaxed); } }
            else { let y = b << 40 | c; e.1.store(y, Ordering::Relaxed); e.0.store(h ^ y, Ordering::Relaxed); }
        }
        if self.o.sample > 0 && self.nodes % self.o.sample == 0 && self.id == 0 { println!("S {} {} b{} {}", self.depth, self.lb(), self.s.bits, self.text(0, &mut vec![])); }
        if self.nodes & 65535 == 0 && maxrss() > 1_500_000_000 { if !self.sh.stop.swap(true, Ordering::Relaxed) { println!("MEMORY LIMIT 1.5 GB: cut off"); } }
        if self.nodes & 4095 == 0 { if self.sh.stop.load(Ordering::Relaxed) || self.sh.t0.elapsed().as_secs_f64() > self.sh.secs { self.sh.stop.store(true, Ordering::Relaxed); } }
        if self.sh.stop.load(Ordering::Relaxed) { return; }
        if self.depth == self.o.split {
            let l = self.leaf; self.leaf += 1; if l >= self.sh.claimed.len() { panic!("too many parts"); }
            if self.dry { return; }
            if l % self.o.pn != self.o.pi { return; }
            if self.sh.claimed[l].swap(1, Ordering::Relaxed) != 0 { return; }
            let n0 = self.nodes; self.depth += 1; self.pick(); self.depth -= 1; if !self.sh.stop.load(Ordering::Relaxed) { self.sh.done.fetch_add(1, Ordering::Relaxed); self.sh.note(format!("D {l} {}", self.nodes - n0)); } return;
        }
        self.depth += 1; let d = self.depth; if d < 200 { self.hist[d] += 1; } self.pick(); self.depth -= 1;
    }
    #[inline(never)] fn pick(&mut self) {
        let mut site = usize::MAX; let mut best = 99;
        for (i, r) in self.runs.iter().enumerate() { if r.blk && r.m & self.set.ok != 0 {
            let c = match r.s { S::BranchB(..) => 0, S::Eval(..) => { let w = self.want(r.k); if w >= 3 { 1 } else if w > 0 { 2 } else { 4 } } _ => 3 };
            if c < best { best = c; site = i; } } }
        if site == usize::MAX { self.solved(); return; }
        let r = self.runs[site]; self.s.cur = match r.s { S::Eval(p, _) => self.p[p as usize].g, S::Elim(_, e, _) | S::BranchB(e, _) => self.p[self.e[e as usize].own as usize].g, _ => 0 }; let s = self.save(); let s0 = s.runs;
        match r.s {
            S::BranchB(el, _) => { let e = self.e[el as usize]; let b = self.newp(e.d, e.sc, 10, 0); let mut n = e; n.b = b; if n.debt { n.debt = false; self.s.debt -= 11; } self.sete(el, n); self.s.bits += 1; self.step(); self.undo(&s, true); }
            S::Eval(p, env) => {
                let n = self.p[p as usize]; let w = self.want(r.k);
                // variables
                let mut sc = n.sc; let mut lv = n.d;
                let mut vars = [(0u8, 0u16); 32]; let mut nv = 0; while sc != NO { lv -= 1; vars[nv] = (lv, self.sc[sc as usize].lam); nv += 1; sc = self.sc[sc as usize].up; }
                for &(lv, lam) in &vars[..nv] {
                    let v = self.look(env, n.d, lv, r.m); if !self.fits(v, w) { continue; }
                    if self.lam[lam as usize].mac && self.lam[lam as usize].uses > 0 { continue; }
                    if let V::Th(t) = v { if self.t[t as usize].p == p { continue; } }
                    self.dec(p); self.s.bits += 12; let el = self.newe(OPEN, n.d, n.sc, p, true); let mut m = n; m.h = VAR; m.lv = lv; m.el = el; self.setp(p, m);
                    { let mut l = self.lam[lam as usize]; if l.uses < l.need { self.s.u -= 1; } l.uses += 1; l.pend += 1; if l.need == 1 && l.uses == 1 && !l.mac && self.shallow(n.sc, lam) { l.need = 2; self.s.u += 1; } self.setl(lam, l); }
                    self.step(); self.undo(&s, true);
                }
                if w <= 2 || w == 8 { // a lambda, as it is or as a let
                    self.dec(p); self.s.bits += 4; self.sc.push(Sc { lam: p, up: n.sc }); let sc = (self.sc.len() - 1) as u16; let b = self.newp(n.d + 1, sc, 4, 2); let el = self.newe(OPEN, n.d, n.sc, p, true);
                    let mut m = n; m.h = LAM; m.a = b; m.el = el; self.setp(p, m); if n.up == 4 { let mut l = self.lam[p as usize]; l.imm = true; self.setl(p, l); } self.step(); self.undo(&s, true);
                }
                if (w == 2 || w == 0 || w == 8) && n.up != 1 { self.dec(p); self.s.bits += 10; let el = self.newe(SHUT, n.d, n.sc, p, true); let mut m = n; m.h = UNIT; m.el = el; self.setp(p, m); self.step(); self.undo(&s, true); }
                let gc = self.gc[self.s.cur as usize];
                if !self.s.op && w != 7 && gc & 1 != 0 { self.dec(p); self.s.bits += 73; self.s.op = true; self.s.g[self.s.cur as usize] -= 61; let el = self.newe(OPEN, n.d, n.sc, p, true); let mut m = n; m.h = HOPT; m.el = el; self.setp(p, m); self.step(); self.undo(&s, true); }
                if !self.s.fl && w != 6 && gc & 2 != 0 { self.dec(p); self.s.bits += 74; self.s.fl = true; self.s.g[self.s.cur as usize] -= 62; let el = self.newe(OPEN, n.d, n.sc, p, true); let mut m = n; m.h = HFLD; m.el = el; self.setp(p, m); self.step(); self.undo(&s, true); }
                if !self.s.eq || (self.o.eqs > 1 && !self.s.e2) {
                    self.dec(p); self.s.bits += 26; if self.s.eq { self.s.e2 = true; } self.s.eq = true; let x = self.newp(n.d, n.sc, 12, 3); let y = self.newp(n.d, n.sc, 12, 3); let a = self.newp(n.d, n.sc, 10, 0); let b = self.newp(n.d, n.sc, 10, 0);
                    let nx = self.newe(OPEN, n.d, n.sc, p, false); let el = self.newe(CASE, n.d, n.sc, p, true); let e = &mut self.e[el as usize]; e.a = a; e.b = b; e.nx = nx;
                    let mut m = n; m.h = HEQ; m.a = x; m.b = y; m.el = el; self.setp(p, m); self.step(); self.undo(&s, true);
                }
            }
            S::Elim(v, el, _) => {
                let e = self.e[el as usize]; let o = self.p[e.own as usize]; let w = self.want(r.k); let v = self.res(v, r.m); let th = matches!(v, V::Th(_));
                let ll = self.list(r.m & self.set.ok, v); let (isl, nil) = match ll { Some(x) => (true, x.is_none()), _ => (false, false) };
                // that's all
                if self.isfit(v, w) && !(e.first && o.up == 1 && o.h == VAR) {
                    let mut n = e; n.k = SHUT; self.sete(el, n); if e.first && o.h == VAR { self.settle(o, true); }
                    if e.first && o.up == 1 && o.h == LAM { let l = self.sc_let(e.own); if let Some(q) = l { let y = self.lam[q as usize]; if y.mac { } else if y.uses < 2 && y.need < 2 { self.s.u += 1; } if !y.mac { self.setl(q, Lam { need: 2, ..y }); } } }
                    if !self.eta(e.own) && !(o.par != NO && self.eta(o.par)) { self.step(); } self.undo(&s, true);
                }
                let nolet = e.first && o.h == LAM && (o.up == 1 || o.up == 3);
                // after (case L (\ a b ..)) anything more could stand inside, unless there's a second branch
                if e.pv != NO { let q = self.e[e.pv as usize]; if q.k == CASE && q.b == NO && !q.un { let a = self.p[q.a as usize]; if a.h == LAM && self.p[a.a as usize].h == LAM && self.e[a.el as usize].k == SHUT { self.s.debt += 11; let mut q = q; q.debt = true; self.sete(e.pv, q); } } }
                if e.first && o.h == VAR { self.settle(o, false); }
                let s = &{ let mut z = self.s; z.np = s.np; z.ne = s.ne; z.ns = s.ns; z.nen = s.nen; z.nk = s.nk; z.nt = s.nt; z.nr = s.nr; z.nl = s.nl; z.runs = s.runs; z.tr = self.tr.len(); z };
                if (th || matches!(v, V::Clo(..))) && !nolet {
                    let nlet = e.first && o.h == LAM; self.s.bits += 4; let a = self.newp(e.d, e.sc, 8, if nlet { 1 } else { 3 }); let nx = self.newe(if nlet { SHUT } else { OPEN }, e.d, e.sc, e.own, false); self.e[nx as usize].pv = el; self.p[a as usize].par = e.own; let mut n = e; n.k = APP; n.a = a; n.nx = nx; self.sete(el, n);
                    if nlet { self.lets.push(e.own); self.p[a as usize].b = e.own; let l = self.lam[e.own as usize]; self.s.u += 1; self.setl(e.own, Lam { need: 1, imm: true, ..l }); }
                    self.step(); self.undo(s, true);
                }
                if th || isl || v == V::U {
                    self.s.bits += 6; let b = self.newp(e.d, e.sc, if isl { 12 } else { 10 }, 4); let nx = self.newe(if v == V::U { SHUT } else { OPEN }, e.d, e.sc, e.own, false); self.e[nx as usize].pv = el; let mut n = e; n.k = CASE; n.a = b; n.nx = nx; n.un = v == V::U; self.sete(el, n); self.step(); self.undo(s, true);
                }
                if th || (isl && !nil) { if matches!(v, V::OL(_) | V::FL(_)) { self.s.g[self.s.cur as usize] -= 19; } self.wrap(el, WHL, 19); self.undo(s, true); }
                if th || v == V::SF { self.s.ul = true; self.s.g[self.s.cur as usize] -= 15; self.wrap(el, WUL, 15); self.undo(s, true); }
                if th || v == V::RO { self.s.ko = true; self.s.g[self.s.cur as usize] -= 55; self.wrap(el, WKO, 55); self.undo(s, true); }
            }
            _ => unreachable!(),
        }
        let n = self.stack.len() - s0; self.stack.truncate(n);
    }
    /// is the scope a run of lambdas that are filled at once, up to the let itself
    fn shallow(&self, mut sc: u16, lam: u16) -> bool { loop { let c = self.sc[sc as usize]; if c.lam == lam { return true; } if !self.lam[c.lam as usize].imm { return false; } sc = c.up; } }
    /// (\ a [h a])
    fn eta(&self, p: u16) -> bool {
        let n = self.p[p as usize]; if n.up != 2 || n.h != VAR || n.lv + 1 == n.d { return false; } let e = self.e[n.el as usize]; if e.k != APP || self.e[e.nx as usize].k != SHUT { return false; }
        let a = self.p[e.a as usize]; a.h == VAR && a.lv + 1 == n.d && self.e[a.el as usize].k == SHUT
    }
    fn room(&self, p: u16) -> bool { // can anything still be put in here
        let n = self.p[p as usize]; match n.h { UND => return true, LAM => if self.room(n.a) { return true; }, HEQ => if self.room(n.a) || self.room(n.b) { return true; }, _ => {} }
        let mut el = n.el; while el != NO { let e = self.e[el as usize]; match e.k { OPEN => return true, APP => if self.room(e.a) { return true; }, CASE => if self.room(e.a) || (e.b == NO && !e.un) || (e.b != NO && self.room(e.b)) { return true; }, _ => {} } el = e.nx; }
        false
    }
    /// does it use the variable of that level, or can it still
    fn uses(&self, p: u16, lv: u8) -> bool {
        let n = self.p[p as usize]; match n.h { UND => return true, VAR => if n.lv == lv { return true; }, LAM => if self.uses(n.a, lv) { return true; }, HEQ => if self.uses(n.a, lv) || self.uses(n.b, lv) { return true; }, _ => {} }
        let mut el = n.el; while el != NO { let e = self.e[el as usize]; match e.k { OPEN => return true, APP => if self.uses(e.a, lv) { return true; }, CASE => if self.uses(e.a, lv) || (e.b == NO && !e.un) || (e.b != NO && self.uses(e.b, lv)) { return true; }, _ => {} } el = e.nx; }
        false
    }
    fn occ(&self, p: u16, lv: u8) -> i32 {
        let n = self.p[p as usize]; let mut z = match n.h { VAR => (n.lv == lv) as i32, LAM => self.occ(n.a, lv), HEQ => self.occ(n.a, lv) + self.occ(n.b, lv), _ => 0 };
        let mut el = n.el; while el != NO { let e = self.e[el as usize]; if e.a != NO { z += self.occ(e.a, lv); } if e.b != NO { z += self.occ(e.b, lv); } el = e.nx; } z
    }
    /// its bits, or None while anything in it is open
    fn size(&self, p: u16) -> Option<i32> {
        let n = self.p[p as usize]; let mut z = match n.h { UND => return None, VAR => 12, LAM => 4 + self.size(n.a)?, UNIT => 10, HOPT => 73, HFLD => 74, HEQ => 20 + self.size(n.a)? + self.size(n.b)? - 1, _ => 4 };
        let mut el = n.el; while el != NO { let e = self.e[el as usize]; match e.k { OPEN => return None, APP => z += 4 + self.size(e.a)?, CASE => { if e.b == NO && !e.un { return None; } z += 6 + self.size(e.a)?; if e.b != NO { z += 1 + self.size(e.b)?; } } WHL => z += 19, WUL => z += 15, WKO => z += 55, _ => {} } el = e.nx; }
        Some(z)
    }
    /// the levels its code can use (all of them while anything is open)
    fn mask(&self, p: u16) -> u32 {
        let n = self.p[p as usize]; let mut m = match n.h { UND => return u32::MAX, VAR => 1 << n.lv, LAM => self.mask(n.a), HEQ => self.mask(n.a) | self.mask(n.b), _ => 0 };
        let mut el = n.el; while el != NO { m |= self.mel(el); if m == u32::MAX { return m; } el = self.e[el as usize].nx; } m
    }
    #[inline] fn mel(&self, el: u16) -> u32 { let e = self.e[el as usize]; match e.k { OPEN => u32::MAX, APP => self.mask(e.a), CASE => if e.b == NO && !e.un { u32::MAX } else { self.mask(e.a) | if e.b != NO { self.mask(e.b) } else { 0 } }, _ => 0 } }
    fn mels(&self, mut el: u16) -> u32 { let mut m = 0; while el != NO { m |= self.mel(el); el = self.e[el as usize].nx; } m }
    fn cpos(&mut self, c: &mut Can, p: u16) {
        let n = self.p[p as usize]; 
        if let Some(x) = c.pos.iter().find(|x| x.0 == p as u32) { let y = x.1; c.w(1 << 40 | y as u64); return; }
        c.pos.push((p as u32, c.n)); c.n += 1; let l = self.lam[p as usize];
        c.w(2 << 40 | (n.h as u64) << 32 | (n.d as u64) << 24 | if n.h == VAR { (n.lv as u64) << 16 } else { 0 } | if n.h == UND { (n.up as u64) << 8 | n.min as u64 } else { 0 });
        if n.h == LAM && l.need > 0 { c.w(3 << 40 | (l.need as u64) << 8 | l.uses.min(l.need) as u64); }
        if n.h == LAM || n.h == HEQ { self.cpos(c, n.a); } if n.h == HEQ { self.cpos(c, n.b); } self.cel(c, n.el);
    }
    fn cel(&mut self, c: &mut Can, mut el: u16) { while el != NO { let e = self.e[el as usize];
        if let Some(x) = c.pos.iter().find(|x| x.0 == el as u32 | 1 << 20) { let y = x.1; c.w(4 << 40 | y as u64); return; }
        c.pos.push((el as u32 | 1 << 20, c.n)); c.n += 1; c.w(5 << 40 | (e.k as u64) << 8 | (e.b == NO) as u64 | (e.un as u64) << 1 | (e.first as u64) << 2);
        if e.a != NO { self.cpos(c, e.a); } if e.b != NO { self.cpos(c, e.b); } el = e.nx; } }
    fn cenv(&mut self, c: &mut Can, env: u32, d: u8, m: u32, rm: u64) { // the variables of m, from the innermost out
        let d32 = d as u32; let m = if d32 >= 32 { m } else { m & ((1u32 << d32) - 1) };
        if let Some(x) = c.env.iter().find(|x| x.0 == env && x.1 == m) { let y = x.2; c.w(6 << 40 | y as u64); return; }
        c.env.push((env, m, c.n)); c.n += 1; let mut e = env; for l in (0..d).rev() { let (v, up) = self.env[e as usize]; if m >> l & 1 == 1 { c.w(7 << 40 | l as u64); self.cval(c, v, rm); } e = up; }
    }
    fn cval(&mut self, c: &mut Can, v: V, rm: u64) { match self.res(v, rm) {
        V::Clo(b, e) => { c.w(8 << 40); let d = self.p[b as usize].d; self.cpos(c, b); let m = self.mask(b); self.cenvl(c, e, d - 1, m, rm); }
        V::Th(t) => { if let Some(x) = c.th.iter().find(|x| x.0 == t) { let y = x.1; c.w(9 << 40 | y as u64); return; } c.th.push((t, c.n)); c.n += 1; let th = self.t[t as usize]; c.w(10 << 40 | th.pre as u64); let d = self.p[th.p as usize].d; self.cpos(c, th.p); let m = self.mask(th.p); self.cenvl(c, th.env, d, m, rm); }
        V::U => c.w(11 << 40), V::Key(i) => c.w(12 << 40 | i as u64), V::Sig(i) => c.w(13 << 40 | i as u64), V::KL(i) => c.w(14 << 40 | i.min(3) as u64), V::SL(i) => c.w(15 << 40 | i as u64), V::OL(i) => c.w(if i == 0 { 16 << 40 } else { 14 << 40 | 3 }), V::FL(i) => c.w(17 << 40 | i as u64), V::RL(i) => c.w(18 << 40 | i as u64),
        V::RO => c.w(19 << 40), V::SF => c.w(20 << 40), V::J => c.w(21 << 40), V::B(b) => c.w(22 << 40 | b as u64), V::X => c.w(23 << 40) } }
    #[inline] fn cenvl(&mut self, c: &mut Can, e: u32, d: u8, m: u32, rm: u64) { if d > 0 { self.cenv(c, e, d, m, rm); } }
    fn canon(&mut self) -> u64 {
        let mut c = std::mem::take(&mut self.can); c.h = 77; c.n = 0; c.pos.clear(); c.th.clear(); c.env.clear(); let s = self.s;
        c.w((s.u as u64) << 32 | (s.debt as u64) << 8 | s.fl as u64 | (s.op as u64) << 1 | (s.eq as u64) << 2 | (s.ul as u64) << 3 | (s.ko as u64) << 4);
        for i in 0..self.runs.len() { let r = self.runs[i]; match r.s { S::Acc | S::Dead => { if matches!(r.s, S::Acc) || r.m & self.set.ok != 0 { c.w(24 << 40 | (r.hits + r.miss) as u64); c.w(r.m); } continue; }
                S::Eval(p, e) => { c.w(25 << 40); self.cpos(&mut c, p); let (d, m) = (self.p[p as usize].d, self.mask(p)); self.cenvl(&mut c, e, d, m, r.m); }
                S::Elim(v, el, e) => { c.w(26 << 40); self.cval(&mut c, v, r.m); self.cel(&mut c, el); let (d, m) = (self.e[el as usize].d, self.mels(el)); self.cenvl(&mut c, e, d, m, r.m); }
                S::BranchB(el, e) => { c.w(27 << 40); self.cel(&mut c, el); let (d, m) = (self.e[el as usize].d, self.mels(el)); self.cenvl(&mut c, e, d, m, r.m); }
                _ => c.w(28 << 40) }
            c.w(r.m); c.w((r.hits as u64) << 16 | (r.miss as u64) << 8 | r.f as u64);
            let mut k = r.k; while k != NIL { let f = self.k[k as usize]; c.w(29 << 40 | f.t as u64); match f.t { 0 | 8 => self.cval(&mut c, f.v, r.m), 1 | 3 => { self.cel(&mut c, f.el); let (d, m) = (self.e[f.el as usize].d, self.mels(f.el)); self.cenvl(&mut c, f.env, d, m, r.m); } 7 => { self.cpos(&mut c, f.el); let (d, m) = (self.p[f.el as usize].d, self.mask(f.el)); self.cenvl(&mut c, f.env, d, m, r.m); } 2 => if let V::Th(t) = f.v { if let Some(x) = c.th.iter().find(|x| x.0 == t) { let y = x.1; c.w(y as u64); } else { c.w(999); } }, _ => {} } k = f.nx; }
            let mut t = r.tl; while t != NIL { let th = self.t[t as usize]; if self.tv(t, r.m) == V::X { self.cval(&mut c, V::Th(t), r.m); } t = th.prev; }
            c.w(30 << 40);
        }
        let h = c.h; self.can = c; h
    }
    fn lamof(&self, mut sc: u16, d: u8, lv: u8) -> u16 { for _ in 0..(d - 1 - lv) { sc = self.sc[sc as usize].up; } self.sc[sc as usize].lam }
    fn settle(&mut self, o: Pos, ind: bool) { let q = self.lamof(o.sc, o.d, o.lv); let mut l = self.lam[q as usize]; l.pend -= 1; if ind { l.ind += 1; } self.setl(q, l); }
    #[inline(never)] fn letsok(&mut self) -> bool {
        self.xu = 0;
        if self.hoist {
            // a named function so small that writing it out at every use is no dearer
            for x in 0..self.lets.len() { let i = self.lets[x] as usize; let l = self.lam[i]; if l.need != 2 || l.uses > 6 || l.mac { continue; } let a = self.e[self.p[i].el as usize].a; if a == NO { continue; } let m = self.p[a as usize]; if m.h != LAM || self.e[m.el as usize].k != SHUT { continue; }
                if let Some(z) = self.size(a) { if z <= 32 && l.uses > l.ind + l.pend && self.occ(m.a, m.d) < 2 { return false; } // [f x] written out is no longer
                    let mut n = 2; while n < 9 && z * (n - 1) <= 8 + 12 * n { n += 1; }
                    // its first name never used, and every use so far hands it something: one more use must stand alone
                    if l.ind == 0 && l.pend == 0 && !self.uses(m.a, m.d) { n = n.max(l.uses as i32 + 1); }
                    let miss = n - (l.uses.max(2) as i32); if miss > 0 { if !self.room(self.p[i].a) { return false; } self.xu += miss; } } }
            // a list opened for nothing
            for e in &self.e { if e.k == CASE && !e.un && e.b == NO { let a = self.p[e.a as usize]; if a.h == LAM && self.e[a.el as usize].k == SHUT { let b = self.p[a.a as usize]; if b.h == LAM && self.e[b.el as usize].k == SHUT && !self.uses(b.a, a.d) && !self.uses(b.a, a.d + 1) { return false; } } } }
        }
        if self.hoist { for x in 0..self.lets.len() { let i = self.lets[x] as usize; let l = self.lam[i]; if l.need == 0 { continue; } let n = self.p[i]; if n.d == 0 { continue; } if n.up != 2 && n.up != 4 { continue; } if n.up == 4 { continue; } let a = self.e[n.el as usize].a; if a == NO { continue; } let m = self.p[a as usize];
            if m.h == LAM && self.e[m.el as usize].k == SHUT && !self.uses(a, n.d - 1) { return false; } } }
        if self.s.u == 0 { return true; } for i in 0..self.p.len() { let l = self.lam[i]; if l.uses < l.need && !self.room(self.p[i].a) { return false; } } true }
    fn sc_let(&self, arg: u16) -> Option<u16> { let b = self.p[arg as usize].b; if b == NO { None } else { Some(b) } }
    fn wrap(&mut self, el: u16, w: u8, bits: i32) { let e = self.e[el as usize]; self.s.bits += bits; let nx = self.newe(OPEN, e.d, e.sc, e.own, false); let mut n = e; n.k = w; n.nx = nx; self.sete(el, n); self.step(); }
    /// every must-open case ended well and no must-refuse case got out: the whole program on every case
    fn solved(&mut self) {
        if self.s.debt > 0 || self.s.u > 0 || self.xu > 0 { return; } for e in &self.e { if e.k == CASE && self.p[e.a as usize].h == UND { return; } } let s = self.save(); let keep = self.set; self.fin = true; let mut bad = None; let mut run = 0.0; let sh = self.sh.clone();
        'o: for (ci, st) in sh.sets.iter().enumerate() { self.set = *st; self.runs.clear(); self.runs.push(Run { m: st.all, ..run0() }); let mut i = 0;
            while i < self.runs.len() { self.go(i); let r = self.runs[i]; i += 1; let w = if matches!(r.s, S::Acc) { r.m & !st.ok } else { r.m & st.ok }; if w != 0 { bad = Some(ci * 64 + w.trailing_zeros() as usize); break 'o; } run += r.cost * (r.m & st.sc).count_ones() as f32; } }
        self.fin = false; self.set = keep; let bits = self.s.bits + self.s.mins; self.undo(&s, false);
        let p = price(bits, self.base + run / 3.0);
        match bad {
            None => { if p <= self.lim && (self.depth > self.o.split || self.id == 0) { let t = self.text(0, &mut vec![]); let mut f = self.sh.found.lock().unwrap(); if f.len() < 500 && !f.iter().any(|x| x.2 == t) { self.sh.note(format!("F {p} {bits} {t}")); if f.len() < self.o.show { println!("FOUND {:.2} {} bits run {:.1} {:.0}s {}", p, bits, p - price(bits, 0.0), self.sh.t0.elapsed().as_secs_f64(), t); } f.push((p, bits, t)); } } }
            Some(c) => { self.sh.nbad.fetch_add(1, Ordering::Relaxed); let mut b = self.sh.bad.lock().unwrap(); if !b.iter().any(|x| x.0 == c) { let t = self.text(0, &mut vec![]); self.sh.note(format!("B {c} {t}")); b.push((c, t)); } }
        }
    }
    fn text(&self, p: u16, sc: &mut Vec<u16>) -> String {
        let n = self.p[p as usize]; let mut dum = false;
        let mut t = match n.h {
            UND => { if self.o.sample > 0 { "?".into() } else if n.min == 8 { "(\\ _ error)".into() } else { "error".to_string() } }
            VAR => if (n.lv as usize) < sc.len() { let l = sc[n.lv as usize]; if self.lam[l as usize].mac { let e = self.e[self.p[l as usize].el as usize]; let k = n.lv as usize; let mut sub = sc[..k].to_vec(); self.text(e.a, &mut sub) } else { format!("v{}", l) } } else { "??".into() },
            LAM => { sc.push(p); let b = self.text(n.a, sc); sc.pop(); format!("(\\ v{} {})", p, b) }
            UNIT => "unit".into(), HOPT => "OPT".into(), HFLD => "FLD".into(), HEQ => { dum = true; format!("[#equalsData {} {}]", self.text(n.a, sc), self.text(n.b, sc)) } _ => "error".into(),
        }; let _ = dum;
        let mut el = n.el;
        if n.h == LAM && self.lam[p as usize].mac { sc.push(p); t = self.text(n.a, sc); sc.pop(); el = self.e[el as usize].nx; }
        while el != NO { let e = self.e[el as usize]; match e.k {
            APP => t = format!("[{} {}]", t, self.text(e.a, sc)),
            CASE => { t = format!("(case {} {}", t, self.text(e.a, sc)); if e.b != NO { t += " "; t += &self.text(e.b, sc); } t += ")"; }
            WHL => t = format!("[#headList {}]", t), WUL => t = format!("[#unListData {}]", t), WKO => t = format!("(KO {})", t), OPEN => { if self.o.sample > 0 { t += "~"; } break } _ => break } el = e.nx; }
        t
    }
    /// reads a template
    fn read(&mut self, ts: &[String], i: &mut usize, names: &mut Vec<String>, sc: u16, up: u8, min: u8) -> u16 {
        let p = self.newp(names.len() as u8, sc, min, up); self.fill(p, ts, i, names, sc); p
    }
    fn fill(&mut self, p: u16, ts: &[String], i: &mut usize, names: &mut Vec<String>, sc: u16) {
        let mut ops: Vec<(u8, usize, usize)> = vec![]; // elims from the outside in, as token places
        // find the head: walk in
        fn skip(ts: &[String], mut i: usize) -> usize { let mut d = 0; loop { match ts[i].as_str() { "(" | "[" => d += 1, ")" | "]" => d -= 1, _ => {} } i += 1; if d == 0 { return i; } } }
        let start = *i; *i = skip(ts, start); let mut at = start; let d = names.len() as u8;
        loop {
            if ts[at] == "[" { // [f a b ..] : args from the last to the first
                let mut parts = vec![]; let mut j = at + 1; while ts[j] != "]" { parts.push(j); j = skip(ts, j); }
                for &a in parts[1..].iter().rev() { ops.push((APP, a, 0)); } at = parts[0];
            } else if ts[at] == "(" && ts[at + 1] == "case" { let v = at + 2; let b0 = skip(ts, v); let e = skip(ts, b0); ops.push((CASE, b0, if ts[e] == ")" { 0 } else { e })); at = v; }
            else if ts[at] == "(" && ts[at + 1] == "HL" { ops.push((WHL, 0, 0)); at += 2; } else if ts[at] == "(" && ts[at + 1] == "UL" { ops.push((WUL, 0, 0)); at += 2; } else if ts[at] == "(" && ts[at + 1] == "KO" { ops.push((WKO, 0, 0)); at += 2; }
            else { break; }
        }
        let mut h = self.p[p as usize]; let hole = ts[at].starts_with('?');
        if hole && ts[at].len() > 1 { let (t1, cap) = ts[at][1..].split_once(';').unwrap_or((&ts[at][1..], "ks")); let mut it = t1.split(':'); let m = it.next().unwrap(); let (m, id) = m.split_once('@').unwrap_or((m, "")); let m: i32 = m.parse().unwrap(); let g = if id.is_empty() { self.ng += 1; self.ng } else { id.parse().unwrap() }; /* @4: holes with the same number share their least size and their pieces */ { let cp = cap.contains('k') as u8 | (cap.contains('s') as u8) << 1; self.gm[g] = m.max(self.gm[g]); self.gc[g] = if self.gm2 >> g & 1 == 0 { cp } else { self.gc[g] | cp }; self.gm2 |= 1 << g; } self.p[p as usize].g = g as u8; self.s.g[g] += self.p[p as usize].min as i32;
            for x in it.next().unwrap_or("").split(',') { if x.is_empty() { continue; } let l = names.iter().rposition(|n| n == x).unwrap(); let mut s = sc; for _ in 0..(names.len() - 1 - l) { s = self.sc[s as usize].up; } let q = self.sc[s as usize].lam as usize; let w = &mut self.lam[q]; if w.mac { continue; } /* a macro has to be used once anyway */ w.need = w.need.max(w.uses) + 1; self.s.u += 1; w.mac |= false; } }
        if hole { if !ops.is_empty() { panic!("a hole can't be the head of something in a template"); } return; }
        self.dec(p); let first; let mut els: Vec<u16> = vec![];
        if ts[at] == "(" && ts[at + 1] == "\\" {
            let mac = ts[at + 2] == "!"; let mut q = at + 2 + mac as usize; if mac { self.lam[p as usize].mac = true; self.lam[p as usize].need = 1; self.s.u += 1; self.s.bits -= 20; self.nmac += 1; } let mut nm = vec![]; while skip(ts, q) != skip(ts, at) - 1 { nm.push(ts[q].clone()); q += 1; }
            // one lambda here, the others inside
            self.s.bits += 4; self.sc.push(Sc { lam: p, up: sc }); let mut s2 = (self.sc.len() - 1) as u16; names.push(nm[0].clone()); let mut b = self.newp(names.len() as u8, s2, 4, 0); h.h = LAM; h.a = b;
            for n in &nm[1..] { self.dec(b); self.s.bits += 4; self.sc.push(Sc { lam: b, up: s2 }); s2 = (self.sc.len() - 1) as u16; let el = self.newe(SHUT, names.len() as u8, s2, b, true); names.push(n.clone()); let c = self.newp(names.len() as u8, s2, 4, 0); let x = &mut self.p[b as usize]; x.h = LAM; x.a = c; x.el = el; b = c; }
            let mut j = q; self.fill(b, ts, &mut j, names, s2); for _ in &nm { names.pop(); }
            first = None;
        } else if ts[at] == "(" && ts[at + 1] == "eq" {
            self.s.bits += 26; self.s.eq = true; self.kp = p; let mut j = at + 2; h.h = HEQ;
            for (x, f) in self.kn.clone() { let lv = |y: &str| names.iter().rposition(|n| n == y).unwrap_or_else(|| panic!("no name {y}")); let l = lv(&x); let mut q = NO; if f != "L" { let m = lv(&f); let mut s = sc; for _ in 0..(names.len() - 1 - m) { s = self.sc[s as usize].up; } q = self.sc[s as usize].lam; } self.kinds.push((l as u8, q)); } h.a = self.read(ts, &mut j, names, sc, 0, 12); h.b = self.read(ts, &mut j, names, sc, 0, 12); let a = self.read(ts, &mut j, names, sc, 0, 10); let b = self.read(ts, &mut j, names, sc, 0, 10);
            let el = self.newe(CASE, d, sc, p, true); self.e[el as usize].a = a; self.e[el as usize].b = b; first = Some(el);
        } else { first = None; match ts[at].as_str() {
            "OPT" => { h.h = HOPT; self.s.bits += 73; self.s.op = true; } "FLD" => { h.h = HFLD; self.s.bits += 74; self.s.fl = true; } "unit" => { h.h = UNIT; self.s.bits += 10; } "error" => { h.h = HERR; self.s.bits += 4; }
            x => { let l = names.iter().rposition(|n| n == x).unwrap_or_else(|| panic!("no name {x}")); h.h = VAR; h.lv = l as u8; self.s.bits += 12; let mut s = sc; for _ in 0..(names.len() - 1 - l) { s = self.sc[s as usize].up; } let lam = self.sc[s as usize].lam; if lam != NO { let l = &mut self.lam[lam as usize]; if l.uses < l.need { self.s.u -= 1; } l.uses += 1; if ops.is_empty() || ops.last().unwrap().0 != APP { l.ind += 1; } } } } }
        if let Some(e) = first { els.push(e); }
        for &(k, a, b) in ops.iter().rev() {
            let nlet = els.is_empty() && h.h == LAM && k == APP; if nlet { self.lets.push(p); } let el = self.newe(k, d, sc, p, els.is_empty());
            match k { APP => { self.s.bits += 4; let mut j = a; let x = self.read(ts, &mut j, names, sc, if nlet { 1 } else { 0 }, 8); if nlet { self.p[x as usize].b = if self.p[x as usize].h == UND { p } else { self.p[x as usize].b }; } self.e[el as usize].a = x; }
                CASE => { self.s.bits += 6; let mut j = a; let x = self.read(ts, &mut j, names, sc, 0, 10); self.e[el as usize].a = x; if b > 0 { self.s.bits += 1; j = b; let y = self.read(ts, &mut j, names, sc, 0, 10); self.e[el as usize].b = y; } }
                WHL => self.s.bits += 19, WUL => { self.s.bits += 15; self.s.ul = true; } _ => { self.s.bits += 55; self.s.ko = true; } }
            els.push(el);
        }
        let el = self.newe(SHUT, d, sc, p, els.is_empty()); els.push(el);
        for q in 0..els.len() - 1 { self.e[els[q] as usize].nx = els[q + 1]; }
        h.el = els[0]; self.p[p as usize] = h;
    }
}
extern "C" { fn getrusage(who: i32, u: *mut [i64; 18]) -> i32; }
/// the most memory this process has held so far, in bytes (macOS counts ru_maxrss in bytes)
fn maxrss() -> i64 { let mut u = [0i64; 18]; unsafe { getrusage(0, &mut u); } u[4] }
fn cpu() -> f64 { let mut u = [0i64; 18]; unsafe { getrusage(0, &mut u); } u[0] as f64 + (u[1] & 0xffffffff) as f64 / 1e6 }
impl Sh { /// a line for the state file; whole lines only, on disk at least once a second
    fn note(&self, t: String) { if let Some(l) = &self.log { use std::io::Write; let mut l = l.lock().unwrap(); l.0.write_all(format!("{t}\n").as_bytes()).expect("state file"); if l.1.elapsed().as_secs_f64() > 1.0 { let _ = l.0.sync_data(); l.1 = Instant::now(); } } } }
fn run0() -> Run { Run { s: S::Eval(0, NIL), blk: false, k: NIL, tl: NIL, cost: 0.0, last: 0.0, at: -1.0, steps: 0, hits: 0, miss: 0, f: 0, m: 0 } }
fn seqs(max: usize) -> Vec<Vec<u8>> { // every order of different signers: keys 0 1 2, strangers 3 4 .. in the order they come
    let mut o = vec![vec![]]; let mut a = 0;
    while a < o.len() { let q: Vec<u8> = o[a].clone(); a += 1; if q.len() == max { continue; } let s = 3 + q.iter().filter(|x| **x > 2).count() as u8; for x in [0, 1, 2, s] { if !q.contains(&x) { let mut r = q.clone(); r.push(x); o.push(r); } } }
    o
}
fn mk(q: Vec<u8>) -> Case { let ok = q.iter().filter(|x| **x < 3).count() >= 2; let scored = q == [0, 1] || q == [1, 2] || q == [0, 2]; Case { seq: q, ok, scored } }
fn main() {
    let a: Vec<String> = std::env::args().collect(); let g = |n: &str, d: &str| a.iter().position(|x| x == n).map(|i| a[i + 1].clone()).unwrap_or(d.into()); let has = |n: &str| a.iter().any(|x| x == n);
    let src = if std::path::Path::new(&a[1]).exists() { std::fs::read_to_string(&a[1]).unwrap() } else { a[1].clone() };
    let mut s2 = src.clone(); for c in ["(", ")", "[", "]", "\\"] { s2 = s2.replace(c, &format!(" {c} ")); } let ts: Vec<String> = s2.split_whitespace().map(|x| x.to_string()).collect();
    let lim: f32 = g("--under", "5000.375").parse().unwrap(); let secs: f64 = g("--secs", "50").parse().unwrap(); let par: usize = g("--par", "4").parse().unwrap();
    if has("--rss") { println!("rss {}", maxrss()); }
    let o = O { split: g("--split", "12").parse().unwrap(), tx: has("--tx"), wrap: !has("--nowrap"), show: g("--show", "8").parse().unwrap(), sub: false, maxsteps: g("--steps", "1500").parse().unwrap(), noeq2: true, sample: g("--sample", "0").parse().unwrap(), cmin: g("--cmin", "8").parse().unwrap(), cmax: g("--cmax", "99").parse().unwrap(), glue: g("--glue", "7").parse().unwrap(), first: g("--first", "8").parse().unwrap(), eqs: g("--eqs", "1").parse().unwrap(), eager: has("--eager"), pi: g("--part", "0/1").split_once('/').unwrap().0.parse().unwrap(), pn: g("--part", "0/1").split_once('/').unwrap().1.parse().unwrap() };
    let _ = (o.sub, o.noeq2, o.tx);
    let full: Vec<Case> = seqs(5).into_iter().map(mk).collect();
    let mut small: Vec<Vec<u8>> = vec![vec![0, 1], vec![1, 2], vec![0, 2], vec![1, 0], vec![2, 1], vec![2, 0], vec![3, 0, 1], vec![0, 3, 1], vec![2, 3, 0], vec![3, 4, 2, 5, 1], vec![0, 3, 4, 2],
        vec![], vec![0], vec![1], vec![2], vec![3], vec![3, 4], vec![0, 3], vec![3, 1], vec![2, 3], vec![3, 2, 4]];
    for x in g("--add", "").split('/') { if !x.is_empty() { small.push(x.chars().map(|c| c as u8 - 48).collect()); } }
    let base: f32 = g("--base", "0").parse::<f32>().unwrap() + BASE; let wrapb = if o.wrap { 90 + 18 } else { 90 }; let base = base + if o.wrap { 3.0 * ST } else { 0.0 };
    let t00 = Instant::now();
    let state = g("--state", ""); let mut old: Vec<String> = vec![]; let mut r0 = 0; let mut cpu0 = 0.0;
    if !state.is_empty() {
        let mut k = vec![format!("H {}", src.trim())]; let mut i = 2; while i < a.len() { if ["--secs", "--par", "--state", "--show"].contains(&a[i].as_str()) { i += 2; continue; } k.push(a[i].clone()); i += 1; } let k = k.join(" ");
        let t = std::fs::read_to_string(&state).unwrap_or_default();
        if t.is_empty() { std::fs::write(&state, format!("{k}\n")).unwrap(); } else {
            let n = t.rfind('\n').map(|x| x + 1).unwrap_or(0); if n < t.len() { std::fs::write(&state, &t[..n]).unwrap(); } // half a line from a crash
            let ls: Vec<&str> = t[..n].lines().collect(); if ls[0] != k { panic!("the state file belongs to another search:\n{}\n{}", ls[0], k); }
            for l in &ls { if let Some(x) = l.strip_prefix("C ") { cpu0 += x.parse::<f64>().unwrap(); } if *l == "E" { println!("already FINISHED, see {state}"); } }
            if let Some(i) = ls.iter().rposition(|l| l.starts_with("R ")) { let w: Vec<&str> = ls[i].split(' ').collect(); r0 = w[1].parse().unwrap(); small = w[2].split('/').map(|q| q.chars().filter(|c| *c != '-').map(|c| c as u8 - 48).collect()).collect(); old = ls[i + 1..].iter().map(|x| x.to_string()).collect(); }
        } }
    for round in r0..40 {
        let sh = Arc::new(Sh { stop: AtomicBool::new(false), claimed: (0..4_000_000).map(|_| AtomicU8::new(0)).collect(), leaves: AtomicUsize::new(0), done: AtomicUsize::new(0), found: Mutex::new(vec![]), bad: Mutex::new(vec![]), nbad: AtomicU64::new(0), t0: Instant::now(), secs: secs - t00.elapsed().as_secs_f64(), full: full.clone(), sets: full.chunks(64).map(Set::new).collect(), tab: (0..if has("--tab") { 1usize << 23 } else { 0 }).map(|_| (AtomicU64::new(0), AtomicU64::new(0))).collect(), dups: AtomicU64::new(0), nodes: AtomicU64::new(0), total: AtomicUsize::new(0),
            log: if state.is_empty() { None } else { Some(Mutex::new((std::fs::OpenOptions::new().append(true).open(&state).unwrap(), Instant::now()))) } });
        let resumed = !old.is_empty(); let mut want = None;
        for l in old.drain(..) { let w: Vec<&str> = l.splitn(4, ' ').collect(); match w[0] {
            "D" => { if sh.claimed[w[1].parse::<usize>().unwrap()].swap(1, Ordering::Relaxed) == 0 { sh.done.fetch_add(1, Ordering::Relaxed); sh.nodes.fetch_add(w[2].parse().unwrap(), Ordering::Relaxed); } }
            "N" => want = Some(w[1].parse::<usize>().unwrap()),
            "F" => { let mut f = sh.found.lock().unwrap(); if !f.iter().any(|x| x.2 == w[3]) { f.push((w[1].parse().unwrap(), w[2].parse().unwrap(), w[3].to_string())); } }
            "B" => { let c: usize = w[1].parse().unwrap(); let mut b = sh.bad.lock().unwrap(); if !b.iter().any(|x| x.0 == c) { b.push((c, l[l.find(' ').unwrap() + 1..].split_once(' ').unwrap().1.to_string())); } }
            _ => {} } }
        if resumed { println!("carrying on in round {round}: {} parts done before", sh.done.load(Ordering::Relaxed)); } else { sh.note(format!("R {round} {}", small.iter().map(|q| format!("-{}", q.iter().map(|c| (c + 48) as char).collect::<String>())).collect::<Vec<_>>().join("/"))); }
        let kn: Vec<(String, String)> = g("--kind", "").split(',').filter(|x| !x.is_empty()).map(|x| { let (a, b) = x.split_once('=').unwrap(); (a.to_string(), b.to_string()) }).collect();
        let cases = Arc::new(small.iter().map(|q| mk(q.clone())).collect::<Vec<_>>());
        let hist = Arc::new(Mutex::new(vec![0u64; 200])); let mut hs = vec![]; let hoist = !has("--nohoist"); let mp: usize = g("--minparts", "4000").parse().unwrap();
        for id in 0..par { let (sh, cases, ts, hist, kn) = (sh.clone(), cases.clone(), ts.clone(), hist.clone(), kn.clone());
            hs.push(std::thread::Builder::new().stack_size(256 << 20).spawn(move || {
                let set = Set::new(&cases); let runs = vec![Run { m: set.all, ..run0() }];
                let mut w = W { can: Can::default(), p: vec![], e: vec![], sc: vec![], lam: vec![], lets: vec![], env: vec![], k: vec![], t: vec![], rec: vec![], tr: vec![], runs, set, lim, base, fin: false, nodes: 0, sh: sh.clone(), o, stack: vec![], depth: 0, leaf: 0, id, hoist, dry: false, kinds: vec![], kn: kn.clone(), kp: NO, gm: [0; 6], gc: [3; 6], ng: 0, gm2: 0, dups: 0, nmac: 0, xu: 0, hist: vec![0; 200],
                    s: Sv { np: 0, ne: 0, ns: 0, nen: 0, nk: 0, nt: 0, nr: 0, nl: 0, tr: 0, runs: 0, bits: wrapb, mins: 0, holes: 0, cur: 0, last: 0, g: [0; 6], u: 0, debt: 0, fl: false, op: false, eq: false, ul: false, ko: false, e2: false } };
                let mut i = 0; w.read(&ts, &mut i, &mut vec![], NO, 0, 10);
                w.base -= 3.0 * ST * w.nmac as f32; w.s.last = w.s.bits + w.s.mins; w.dry = true; w.id = 1; let keep = w.runs.clone(); let mut d = 4; loop { w.o.split = d; w.leaf = 0; let s = w.save(); w.step(); w.undo(&s, false); w.runs = keep.clone(); if w.leaf >= mp || d >= 60 || w.leaf == 0 { break; } d += 2; }
                sh.total.fetch_max(w.leaf, Ordering::Relaxed); if id == 0 { if let Some(n) = want { if n != w.leaf { panic!("{} parts now, {n} in the state file", w.leaf); } } else { sh.note(format!("N {}", w.leaf)); } }
                sh.leaves.fetch_max((0..w.leaf).filter(|l| l % w.o.pn == w.o.pi).count(), Ordering::Relaxed); w.dry = false; w.id = id; w.leaf = 0; w.nodes = 0; w.hist = vec![0; 200]; w.step();
                sh.nodes.fetch_add(w.nodes, Ordering::Relaxed); sh.dups.fetch_add(w.dups, Ordering::Relaxed); let mut h = hist.lock().unwrap(); for d in 0..200 { h[d] += w.hist[d]; }
            }).unwrap()); }
        for h in hs { h.join().unwrap(); }
        let cut = sh.stop.load(Ordering::Relaxed); let mut f = sh.found.lock().unwrap().clone(); f.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap()); let bad = sh.bad.lock().unwrap().clone();
        println!("build 25, {} comparison site(s)", o.eqs); println!("round {round}: {} | {} nodes, {} dups, {:.1}s, cpu {:.0}s, parts {}/{} done, {} right, {} wrong on more cases{}", if cut { "CUT OFF" } else { "FINISHED" }, sh.nodes.load(Ordering::Relaxed), sh.dups.load(Ordering::Relaxed), sh.t0.elapsed().as_secs_f64(), cpu0 + cpu(), sh.done.load(Ordering::Relaxed), sh.leaves.load(Ordering::Relaxed), f.len(), sh.nbad.load(Ordering::Relaxed), f.first().map(|x| format!(", best {:.2} {} bits {}", x.0, x.1, x.2)).unwrap_or_default());
        if has("--hist") { println!("{:?}", hist.lock().unwrap().iter().enumerate().filter(|x| *x.1 > 0).map(|x| *x.1).collect::<Vec<_>>()); }
        let mut more = false; for (c, t) in &bad { let q = full[*c].seq.clone(); if has("--bad") { println!("  bad {:?} {}", q, t); } if !small.contains(&q) { if small.len() < 60 { small.push(q); more = true; } } }
        if cut || !more { sh.note(format!("C {:.1}", cpu())); if !cut { sh.note("E".into()); } break; }
        println!("  again with {} cases", small.len());
    }
}
const BASE: f32 = 101.22; // from check.sh: g668, u1, u3, n1 all agree within 0.05
