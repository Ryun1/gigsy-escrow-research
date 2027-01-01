//! synth: whole counter programs from nothing. See ../memo.md. A program is a machine run: a state is (names in scope, values waiting as arguments, facts still to prove, wanted result).
//! Every value has one number, so a state is small and two programs that get to the same place share the rest.
#![allow(dead_code, unused_assignments, unused_mut)]
use std::{collections::HashMap, cmp::Reverse, hash::{BuildHasherDefault, Hasher}, rc::Rc};
#[derive(Default)] struct Fx(u64);
impl Hasher for Fx {
    fn finish(&self) -> u64 { self.0 }
    fn write(&mut self, b: &[u8]) { for c in b.chunks(8) { let mut x = [0u8; 8]; x[..c.len()].copy_from_slice(c); self.write_u64(u64::from_le_bytes(x)) } }
    fn write_u64(&mut self, x: u64) { self.0 = (self.0.rotate_left(5) ^ x).wrapping_mul(0x517cc1b727220a95) }
    fn write_u128(&mut self, x: u128) { self.write_u64(x as u64); self.write_u64((x >> 64) as u64) }
    fn write_u8(&mut self, x: u8) { self.write_u64(x as u64) }
    fn write_usize(&mut self, x: usize) { self.write_u64(x as u64) }
}
type Map<K, V> = HashMap<K, V, BuildHasherDefault<Fx>>;
type V = u8;
macro_rules! ids { ($($n:ident)*) => { ids!(@ 1u8; $($n)*); pub const NAMES: &[&str] = &["", $(stringify!($n)),*]; }; (@ $i:expr; $n:ident $($r:ident)*) => { const $n: V = $i; ids!(@ $i + 1; $($r)*); }; (@ $i:expr;) => { const NV: V = $i; } }
ids!(CTX C0 C1 C2 T TF0 TF1 TF2 TF3 TF4 TF5 TF6 TF7 TF8 INSD INSL OUTSD OUTSL REDD REDM RT INFO IF0 IF1 SOME SF0 N NI R1 OUT OF0 OF1 VAL FI FO NF1 NF2 VV DAT DF0 N1 N1I T2 JUNK EQ DIFF UNIT TAG0 TAG1 TAG2
    PCTX PT PINFO PSOME POUT PDAT
    A2T A2INSD A2OUTSD A2INFO A2SOME A2N A2OUT A2VAL A2VV A2DAT A2N1 A2UNIT
    A6T A6INSD A6OUTSD A6INFO A6SOME A6N A6OUT A6VAL A6VV A6DAT A6N1 A6UNIT KN);
const CONT: V = 0x7f; const PU: V = 0x80; // PU marks a value that was pushed as an argument (not handed over by an opening)
const PLAIN: [V; 12] = [T, INSD, OUTSD, INFO, SOME, N, OUT, VAL, VV, DAT, N1, UNIT];
const F2: u8 = 1; const F5: u8 = 2; const F6: u8 = 4; const F7: u8 = 8; const F8: u8 = 16; // one redeemer; no second output; same value; one higher; the end of the list read its k (kv), so it fails if k is still a handler
fn m(v: V) -> u128 { 1u128 << v }
fn plain(v: V) -> (V, u8) { if v >= A2T && v < A6T { (PLAIN[(v - A2T) as usize], F2) } else if v >= A6T && v < KN { (PLAIN[(v - A6T) as usize], F6) } else { (v, 0) } }
fn taint(v: V, f: u8) -> Option<V> { PLAIN.iter().position(|&p| p == v).map(|i| if f == F2 { A2T } else { A6T } + i as V) }
/// a list's head and tail
fn list(l: V) -> Option<(V, V)> { Some(match l {
    C0 => (T, C1), C1 => (JUNK, C2), C2 => (INFO, JUNK), TF0 => (INSD, TF1), TF1 => (JUNK, TF2), TF2 => (OUTSD, TF3), TF8 => (REDD, JUNK),
    REDM => (JUNK, RT), IF0 => (JUNK, IF1), IF1 => (SOME, JUNK), SF0 => (N, JUNK), R1 => (OUT, JUNK), OF0 => (JUNK, OF1), OF1 => (VAL, JUNK), NF1 => (VV, NF2), NF2 => (DAT, JUNK), DF0 => (N1, JUNK), _ => return None }) }
/// a record's tag and fields
fn rec(x: V) -> Option<(V, V, V)> { Some(match x { CTX => (TAG0, C0, PCTX), T => (TAG0, TF0, PT), INFO => (TAG1, IF0, PINFO), SOME => (TAG0, SF0, PSOME), OUT => (TAG0, OF0, POUT), DAT => (TAG2, DF0, PDAT), _ => return None }) }
fn un(x: V) -> Option<(V, &'static str, i64)> { Some(match x { INSD => (INSL, "#unListData", 37162), OUTSD => (OUTSL, "#unListData", 37162), REDD => (REDM, "#unMapData", 36217), N => (NI, "#unIData", 33420), N1 => (N1I, "#unIData", 33420), _ => return None }) }
const HEAD: i64 = 78415; const TAIL: i64 = 77343; const DROP: i64 = 86457; const DROPK: i64 = 1411; const UNC: i64 = 36192; const SND: i64 = 120840; const ITE: i64 = 55408; const CHO: i64 = 114353; const SUB: i64 = 74125; const EQU: i64 = 1100510;
const BIT: i64 = 55000; const ST: i64 = 69236;
const fn c(b: i64, s: i64) -> i64 { b * BIT + s * ST }

#[derive(Debug)] enum Tm { Var(V), Lam(V, Tp), App(Tp, Tp), Case(Tp, Vec<Tp>), End(Tp, V, Tp), S(&'static str), K(i64) }
type Tp = Rc<Tm>;
fn show(t: &Tm) -> String { match t {
    Tm::Var(v) => format!("{}", NAMES[*v as usize].to_lowercase()), Tm::S(s) => s.to_string(), Tm::K(n) => n.to_string(),
    Tm::Lam(..) => { let mut s = "(\\".to_string(); let mut t = t; while let Tm::Lam(v, b) = t { s += " "; s += &if *v == JUNK { "_".into() } else { NAMES[*v as usize].to_lowercase() }; t = b; } format!("{s} {})", show(t)) }
    Tm::End(f, k, t) => format!("{{{} {} {}}}", show(f), NAMES[*k as usize].to_lowercase(), show(t)),
    Tm::App(f, a) => format!("[{} {}]", show(f), show(a)), Tm::Case(s, b) => format!("(case {} {})", show(s), b.iter().map(|x| show(x)).collect::<Vec<_>>().join(" ")) } }
#[derive(Clone)] struct R { b: i64, r: i64, t: Tp }
impl R { fn lin(&self) -> i64 { self.b * BIT + self.r } }
type Rs = Rc<Vec<R>>;
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)] struct State { g: u128, s: u128, k: [u128; 2], f: u8, goal: V, al: u8, kv: V }
impl State {
    fn len(&self) -> usize { (128 - self.s.leading_zeros() as usize + 7) / 8 }
    fn at(&self, i: usize) -> V { (self.s >> (8 * i)) as u8 }
    fn drop(mut self, n: usize) -> State { for i in 0..n { if self.at(i) & 0x7f == CONT { self.k = [self.k[1], 0]; } } self.s = if n >= 16 { 0 } else { self.s >> (8 * n) }; self }
    fn push(mut self, v: V) -> State { assert!(self.len() < 16); self.s = self.s << 8 | v as u128; self.al = 0; self }
    fn mode(mut self, x: u8) -> State { self.al = x << 4; self }
    fn show(&self) -> String { format!("names {{{}}} waiting [{}] facts {} want {}{}", (1..NV).filter(|&v| self.g & m(v) != 0).map(|v| NAMES[v as usize]).collect::<Vec<_>>().join(" "),
        (0..self.len()).map(|i| { let v = self.at(i); if v & 0x7f == CONT { "K".into() } else { format!("{}{}", NAMES[(v & 0x7f) as usize], if v & PU != 0 { "'" } else { "" }) } }).collect::<Vec<_>>().join(" "), self.f, NAMES[self.goal as usize], ["", " *", " (take)", " (k)", " (finder)", " (second)", " (pop)", " (args)"][if self.al == 0 { 0 } else { (self.al >> 4) as usize + 1 }]) }
}
struct Form { end: bool, vnamed: bool, name: String, jbits: i64, wbits: i64, junk: bool, hit: Vec<String>, j: i64, fi: i64, fo: i64, h1: i64, h2: i64, nv: i64, whole: i64 }
struct Eng { lbm: Map<State, i64>, nav: Vec<[i64; 128]>, w: Form, memo: Map<State, (i64, Rs)>, parents: Vec<u128>, anc: Vec<u128>, relc: Map<(u8, V, u128), u128>, n: u64, bad: u64, scale: f64, never: bool, retnever: bool, kend: bool, picks: u8, deep: u32, kfull: u64, round: i64, limit: usize, over: bool, two: bool, stop: Option<std::time::Instant>, hist: Map<(V, u8), (u64, State)> }
/// A test sits right after the name it needs: anywhere later it could move out to there at the same price. Bits: one redeemer, value, count, a let
fn after(q: V, g: u128) -> u8 { let ts = m(T) | TFS; 8 | if ts & m(q) != 0 && g & ts == 0 { 1 } else { 0 } | if [VV, VAL, NF1, OF0, OF1, OUT, R1, EQ].contains(&q) { 2 } else { 0 } | 4 }
fn cell(t: Tm) -> Tp { Rc::new(t) }
fn add(o: &mut Vec<R>, b: i64, r: i64, bound: i64, t: impl FnOnce() -> Tm) {
    if b * BIT + r > bound || o.iter().any(|x| x.b <= b && x.r <= r) { return; }
    o.retain(|x| !(x.b >= b && x.r >= r)); o.push(R { b, r, t: cell(t()) });
}
/// at least so much to get from one value to another, whatever else is there: the shortest way over the cheapest steps
fn nav(w: &Form) -> Vec<[i64; 128]> {
    let far = i64::MAX / 8; let mut d = vec![[far; 128]; 128]; let mut e = |a: V, b: V, x: i64| { if b != JUNK { let y = &mut d[a as usize][b as usize]; *y = (*y).min(x); } };
    for v in 1..NV { e(v, v, 0); if let Some((h, t)) = list(v) { e(v, h, c(15, 2)); e(v, t, c(10, 2)); }
        if let Some((_, f, p)) = rec(v) { e(v, p, c(11, 1) + UNC); e(p, f, c(10, 2)); let (h, t) = list(f).unwrap(); e(v, h, OPEN); e(v, t, OPEN); e(v, f, OPEN - c(2, 0)); }
        if let Some((r, _, x)) = un(v) { e(v, r, c(11, 1) + x); } }
    for (a, k) in [(TF0, 8), (TF1, 7), (TF2, 6), (TF3, 5)] { e(a, TF8, c(37, 4) + DROP + k * DROPK); }
    for a in [INFO, FI, INSL] { for b in [SOME, R1, OUT, IF1] { e(a, b, w.h1); } } for a in [OUT, FO, OUTSL] { for b in [VAL, NF1, T2, VV, NF2, OF1] { e(a, b, w.h2); } }
    e(INFO, FI, w.fi); e(OUT, FO, w.fo); e(N1I, DIFF, 0); e(NI, DIFF, 0); e(VV, EQ, 0); e(VAL, EQ, 0); e(REDM, RT, c(10, 2));
    for i in 0..12u8 { for t in [A2T, A6T] { e(PLAIN[i as usize], t + i, 0); e(t + i, PLAIN[i as usize], 0); } }
    for k in 0..128 { for i in 0..128 { if d[i][k] < far { for j in 0..128 { let x = d[i][k] + d[k][j]; if x < d[i][j] { d[i][j] = x; } } } } }
    d
}
impl Eng {
    fn new(w: Form) -> Eng {
        let mut p = vec![0u128; 128];
        for l in 1..NV { if let Some((h, t)) = list(l) { p[h as usize] |= m(l); p[t as usize] |= m(l); }
            if let Some((_, f, pr)) = rec(l) { p[f as usize] |= m(l) | m(pr); p[pr as usize] |= m(l); let (h, t) = list(f).unwrap(); p[h as usize] |= m(l); p[t as usize] |= m(l); }
            if let Some((r, _, _)) = un(l) { p[r as usize] |= m(l); } }
        for v in TF0..=TF3 { p[TF8 as usize] |= m(v); } p[FI as usize] |= m(INFO); p[FO as usize] |= m(OUT);
        for v in [SOME, R1] { p[v as usize] |= m(FI) | m(INSL); }
        for v in [VAL, NF1, T2] { p[v as usize] |= m(FO) | m(OUTSL); }
        p[EQ as usize] |= m(VV) | m(VAL); p[DIFF as usize] |= m(N1I) | m(NI); p[JUNK as usize] = 0;
        for i in 0..12u8 { p[(A2T + i) as usize] |= m(PLAIN[i as usize]) | m(RT); p[(A6T + i) as usize] |= m(PLAIN[i as usize]) | m(EQ); }
        let mut a = p.clone(); for v in 1..NV as usize { a[v] |= m(v as V); }
        loop { let mut ch = false; for v in 1..NV as usize { let mut x = a[v]; for u in 1..NV { if a[v] & m(u) != 0 { x |= a[u as usize]; } } if x != a[v] { a[v] = x; ch = true; } } if !ch { break; } }
        let nav = nav(&w); Eng { lbm: Map::default(), nav, w, memo: Map::default(), parents: p, anc: a, relc: Map::default(), n: 0, bad: 0, scale: 1.0, never: true, retnever: true, kend: true, picks: 3, deep: 0, kfull: 0, round: 0, limit: 60_000_000, over: false, two: true, stop: None, hist: Map::default() }
    }
    fn roots(f: u8, goal: V) -> [V; 6] { [goal, if f & F2 != 0 { RT } else { goal }, if f & F5 != 0 { T2 } else { goal }, if f & F5 != 0 { FO } else { goal }, if f & F6 != 0 { EQ } else { goal }, if f & F7 != 0 { DIFF } else { goal }] }
    /// names worth keeping: walking back from what's wanted, stopping at a value that already has a name
    fn rel(&mut self, f: u8, goal: V, g: u128) -> u128 {
        if let Some(&r) = self.relc.get(&(f, goal, g)) { return r; }
        let mut seen = 0u128; let mut todo: Vec<V> = Self::roots(f, goal).to_vec();
        for v in A2T..KN { if g & m(v) != 0 && (f & plain(v).1 != 0 || goal == v) { todo.push(v); } }
        while let Some(v) = todo.pop() { if seen & m(v) != 0 { continue; } seen |= m(v); if g & m(v) != 0 { continue; } for u in 1..NV { if self.parents[v as usize] & m(u) != 0 { todo.push(u); } } }
        self.relc.insert((f, goal, g), seen & g); seen & g
    }
    fn norm(&mut self, mut s: State) -> State {
        if s.f & F8 == 0 { s.kv = 0; }
        s.g = s.g & (m(KN) | if s.kv != 0 { m(s.kv) } else { 0 }) | self.rel(s.f, s.goal, s.g & !m(KN)); for i in 0..2 { if s.k[i] != 0 { s.k[i] = self.rel(s.f, s.goal, s.k[i] & !1) | 1; } }
        let mut a = 0; for r in Self::roots(s.f, s.goal) { a |= self.anc[r as usize]; }
        for i in 0..s.len() { let v = s.at(i); let p = v & 0x7f; if p == CONT { continue; } let (q, t) = plain(p);
            let keep = if t != 0 { s.f & t != 0 || p == s.goal || a & m(q) != 0 } else { p == UNIT || a & m(p) != 0 };
            if !keep { s.s = s.s & !(0xffu128 << (8 * i)) | (JUNK as u128) << (8 * i); } }
        s.al &= 0xf0 | if s.f & F2 != 0 { 1 } else { 0 } | if s.f & F6 != 0 { 2 } else { 0 } | if s.f & F7 != 0 { 4 } else { 0 } | 8;
        s
    }
    fn lbc(&mut self, st: &State) -> i64 { if let Some(&x) = self.lbm.get(st) { return x; } let x = self.lb(st); if self.lbm.len() > 6_000_000 { self.lbm.clear(); } self.lbm.insert(*st, x); x }
    /// at least this much more to pay
    fn lb(&self, st: &State) -> i64 {
        let mut gm = st.g; let mut sm = 0u128; let mut pm = 0u128; let mut junk = 0i64; let mut conts = 0i64; let n = st.len();
        for i in 0..n { let v = st.at(i); let p = v & 0x7f; if p == CONT { conts += 1; continue; } let (q, _) = plain(p); if v & PU != 0 { pm |= m(p) | m(q); } else { sm |= m(p) | m(q); if p == JUNK { junk += 1; } } }
        gm |= st.k[0] & !1 | st.k[1] & !1; for i in 0..12 { if gm & (m(A2T + i) | m(A6T + i)) != 0 { gm |= m(PLAIN[i as usize]); } }
        let (goal, gt) = plain(st.goal); let f = st.f;
        let mut l = Lb { g: gm, s: sm | pm, p: pm, a: gm | sm | pm, sum: 0, ev: 0, w: &self.w, fr: 0, goal, both: f & (F6 | F7) == F6 | F7, five: f & F5 != 0, used: 0 };
        let got = |t: u8| (0..12).any(|i| l.a & m(if t == F2 { A2T } else { A6T } + i) != 0); let (g2, g6) = (got(F2), got(F6));
        if goal != UNIT && l.a & self.anc[st.goal as usize] == 0 { return i64::MAX / 4; }
        for r in Self::roots(f, st.goal) { if r != UNIT && l.a & self.anc[r as usize] == 0 && !(r == RT && g2) && !(r == EQ && g6) { return i64::MAX / 4; } }
        // leftovers: each has to be dropped, but for the one under what a pick takes and the one W ignores
        if n >= 2 { let (x, y) = (st.at(n - 2) & 0x7f, st.at(n - 1) & 0x7f); if y == JUNK && (taint(x, F2).is_some() || x == CONT) { junk -= 1; } else if (0..n - 1).any(|i| [INFO, OUT].contains(&plain(st.at(i) & 0x7f).0) && st.at(i + 1) & 0x7f == JUNK) { junk -= 1; } }
        if n >= 2 && conts > 0 && (0..n - 1).any(|i| st.at(i) & 0x7f == CONT && st.at(i + 1) & 0x7f == JUNK) { junk -= 1; }
        if f & F5 != 0 && (0..n.max(1) - 1).any(|i| st.at(i) & 0x7f == JUNK && st.at(i + 1) & 0x7f == T2) { junk -= 1; } // T2's search takes what's above it
        if self.w.junk && f & F5 != 0 && gm & (m(OUT) | m(INFO)) != 0 { junk -= 1; }
        l.sum += junk.max(0) * c(4, 1);
        // the walks first, so what they hand over is known to be free
        let new = m(N1I) | m(N1) | m(DF0) | m(DAT) | m(NF2) | m(NF1); let val = m(VV) | m(NF1) | m(EQ);
        let want_new = f & F7 != 0 && l.a & new == 0 || f & F6 != 0 && !g6 && l.a & val == 0 || f & F5 != 0 && l.a & m(T2) == 0
            || [N1I, N1, DF0, DAT, NF2, NF1, VV, EQ, DIFF, PDAT, T2].contains(&goal) && l.a & (self.anc[goal as usize] & (m(goal) | new | val)) == 0;
        let fos = want_new as i64 + (f & F5 != 0) as i64;
        if want_new { l.sum += self.w.h2 + if conts > 0 { 0 } else { c(4, 1) } + self.w.hit.iter().filter(|x| *x == "Vr" || *x == "key").count() as i64 * c(4, 1); l.outsl(); l.ev |= H2; }
        if f & F5 != 0 { l.sum += self.w.nv; }
        if fos > 0 { if gm & m(FO) != 0 { l.sum += fos * c(12, 1); } else { l.sum += if l.s & m(OUT) != 0 { c(12, 1) } else { c(16, 2) } + self.w.fo + if fos == 2 { c(32, 4) } else { 0 }; l.out(); } }
        if f & F7 != 0 || goal == DIFF { l.sum += SUB + if goal == DIFF { c(11, 1) + c(4, 1) * (2 - n as i64).max(0) } else { c(30, 4) }; l.n1i(); l.ni(); }
        if (f & F6 != 0 && !g6) || goal == EQ || gt == F6 { if l.a & m(EQ) == 0 { l.sum += EQU + if goal == EQ { c(11, 1) + c(4, 1) * (2 - n as i64).max(0) } else { c(19, 3) }; l.vv(); l.val(); } if goal != EQ { l.sum += if gt == F6 { c(15, 2) } else if l.a & (m(N1) | m(N1I)) != 0 && l.a & (m(N) | m(NI)) != 0 && l.p & m(N1) == 0 { c(11, 1) } else { ITE + c(3, 1) }; } }
        if (f & F2 != 0 && !g2) || goal == RT || gt == F2 { l.redm(); l.sum += if goal == RT { if l.a & m(RT) != 0 { 0 } else { c(10, 2) } } else if gt == F2 { CHO + if l.a & m(RT) != 0 { c(19, 3) } else { c(29, 5) } } else if l.a & m(RT) != 0 { c(3, 1) } else if G0 & m(goal) != 0 { TAIL + c(29, 4) } else { CHO + c(13, 3) }; }
        let pushed = if pm != 0 { c(4, 1) } else { 0 };
        match goal { UNIT => if l.a & m(UNIT) == 0 { l.sum += c(10, 1) }, EQ | DIFF | RT => (),
            FO => if gm & m(FO) != 0 { l.sum += c(12, 1) } else { l.sum += if n >= 1 { c(12, 1) } else { c(16, 2) } + self.w.fo; l.out(); },
            FI => { l.sum += c(12, 1) + self.w.fi; l.info(); }
            N1I => { l.n1i(); l.sum -= pushed; } NI => { l.ni(); l.sum -= pushed; } INSL => { l.insl(); l.sum -= c(4, 1) + pushed; } OUTSL => { l.outsl(); l.sum -= c(4, 1) + pushed; } REDM => { l.redm(); l.sum -= pushed; }
            _ if gt != 0 => if l.a & m(goal) == 0 { match goal { DAT => l.dat(), N1 => { l.n1(); l.sum -= c(16, 2); } _ => () } },
            VV => { l.vv(); } VAL => { l.val(); } DAT => { let b = l.a & (m(DAT) | m(NF2)) == 0; l.dat(); if b && l.five && !self.w.end { l.sum += c(6, 1); } else if l.a & m(DAT) == 0 { l.sum += c(15, 2) + HEAD; } } N1 => { l.n1(); } N => { l.n(); } INFO => l.info(), OUT | R1 => l.out(), SOME => l.some(), T => l.t(), REDD => l.redd(), INSD => { l.arr(INSD); } OUTSD => l.outsd(),
            PDAT => { l.sum += c(11, 1) + UNC + if pm & m(DAT) != 0 { 0 } else { c(4, 1) }; l.dat(); } PSOME => { l.sum += c(11, 1) + UNC + if pm & m(SOME) != 0 { 0 } else { c(4, 1) }; l.some(); }
            TF8 => { if !l.has(TF8) { l.sum += c(37, 4) + DROP + 5 * DROPK + if n == 0 && gm & (m(TF0) | m(TF1) | m(TF2) | m(TF3)) != 0 { c(4, 1) } else { 0 }; l.tl(TFS); } }
            TF0 | TF1 | TF2 | TF3 => { if !l.has(goal) { if goal == TF2 && l.a & (m(TF0) | m(TF1)) != 0 && f != 0 { l.sum += c(10, 2); } l.tl(TFS); } }
            C1 | C2 => { if !l.has(goal) { if goal == C2 && l.a & m(C1) != 0 && f != 0 { l.sum += c(10, 2); } if !l.has(C1) { l.octx(); } } }
            _ => if gm & m(goal) != 0 && l.s & m(goal) == 0 { l.sum += c(12, 1) } else if l.a & m(goal) == 0 && f == 0 { l.sum += c(11, 1);
                if goal >= TF2 && goal <= TF8 && gm & (m(TF0) | m(TF1) | m(TF2) | m(TF3) | m(TF4) | m(TF5) | m(TF6) | m(TF7)) != 0 && n == 0 { l.sum += c(5, 1) + if goal == TF8 && gm & m(TF7) == 0 { DROP + c(37 - 1, 4) } else { c(11, 2) }; } } }
        // waiting values the count above had no use for have to be dropped, or opened if they were pushed
        let mut seen = 0u128; let tail2 = n >= 2 && { let x = st.at(n - 2) & 0x7f; x == CONT || taint(x, F2).is_some() }; let mut extra = 0;
        for i in 0..n { let v = st.at(i); let q = v & 0x7f; if q == CONT || q == JUNK || q == UNIT || q >= A2T { continue; } let u = (l.used & m(q) != 0 || l.direct(q) || q >= TAG0 && q <= TAG2 || q == RT || q == EQ || [T2, INSL, OUTSL, NI, N1I, FO, FI].contains(&q)) && seen & m(q) == 0; seen |= m(q); if u { continue; }
            if v & PU != 0 { if rec(q).map_or(false, |r| r.2 != goal) && !(i + 1 < n && st.at(i + 1) & 0x7f == T2) { extra += 1_400_000; } } else if i + 1 < n && st.at(i + 1) & 0x7f == T2 || i > 0 && [INFO, OUT].contains(&plain(st.at(i - 1) & 0x7f).0) { continue } else if i == n - 1 && tail2 || i > 0 && st.at(i - 1) & 0x7f == CONT { continue } else if (q == INFO || q == OUT) && f != 0 { continue } else { extra += c(4, 1); } }
        l.sum += extra;
        if st.goal != UNIT { let mut b = i64::MAX / 4; for i in 0..n { let q = st.at(i) & 0x7f; if q != CONT { b = b.min(self.nav[q as usize][st.goal as usize]); } } let mut g = gm; while g != 0 { let v = g.trailing_zeros(); g &= g - 1; b = b.min(c(12, 1) + self.nav[v as usize][st.goal as usize]); } let b = b + if gt == F2 { c(19, 3) + CHO } else if gt == F6 { c(15, 2) + ITE } else { 0 }; l.sum = l.sum.max(b + (junk.max(0)) * c(4, 1) + if f == 0 { extra } else { 0 }); }
        if self.scale == 1.0 { l.sum } else { (l.sum as f64 * self.scale) as i64 }
    }
    fn hit(&self, st: &State, base: State, info: bool) -> State {
        let mut s = base; let mut items = vec![];
        for x in &self.w.hit { match (x.as_str(), info) {
            ("V0", true) => items.push(SOME), ("Vr", _) => items.push(JUNK), ("V", true) => items.push(IF1), ("r", true) => items.push(R1), ("r0", true) => items.push(OUT), ("rr", true) => items.push(JUNK), ("t", true) => items.push(JUNK),
            ("V0", false) => items.push(VAL), ("V", false) => items.push(OF1), ("r", false) => items.push(NF1), ("r0", false) => items.push(VV), ("rr", false) => items.push(NF2), ("t", false) => items.push(T2), ("key", _) => items.push(JUNK), _ => panic!("hit {x}") } }
        for &v in items.iter().rev() { s = s.push(v); }
        s.g = st.k[0] & !1; s
    }
    fn solve(&mut self, st: State, bound: i64) -> Rs {
        let lb = self.lbc(&st); if lb > bound { return Rc::new(vec![]); }
        if st.s == 0 && (st.f == 0 && st.g & m(st.goal) != 0 || st.f == F8 && st.goal == st.kv) { return Rc::new(vec![R { b: 12, r: ST, t: cell(Tm::Var(st.goal)) }]); }
        if let Some((b, r)) = self.memo.get(&st) { if *b >= bound { return r.clone(); } }
        if self.n % 256 == 0 { if let Some(t) = self.stop { if std::time::Instant::now() > t { self.over = true; } } }
        if self.over || self.memo.len() > self.limit { self.over = true; return Rc::new(vec![]); }
        let bound = bound + self.round;
        self.n += 1; { let h = self.hist.entry((st.goal, st.f)).or_insert((0, st)); h.0 += 1; if self.n % 97 == 0 { h.1 = st; } } let mut o: Vec<R> = vec![]; let n = st.len(); let (f, goal) = (st.f, st.goal);
        macro_rules! wrap { ($s:expr, $b:expr, $r:expr, $t:expr) => {{ let (b, r) = ($b, $r); let s = self.norm($s); for x in self.solve(s, bound - b * BIT - r).iter() { let t = &x.t; add(&mut o, b + x.b, r + x.r, bound, || $t(t.clone())); } }} }
        let bi = |s| cell(Tm::S(s));
        let ft = if st.g & m(KN) != 0 { 0xff } else { f }; // a program that was given a continuation has to call it before it can end
        if n == 0 {
            if ft == 0 && st.g & m(goal) != 0 { add(&mut o, 12, ST, bound, || Tm::Var(goal)); }
            if ft == 0 && goal == UNIT { add(&mut o, 10, ST, bound, || Tm::S("unit")); }
        } else {
            let x = st.at(0); let q = x & 0x7f; let (p, tn) = plain(q);
            if x & PU == 0 && q != CONT && q != CTX { let mut s = st.drop(1); s.g |= m(q) & !m(JUNK); s.al = st.al & 15 | after(q, st.g); let name = if q == UNIT { JUNK } else { q }; if q == UNIT { s.g &= !m(UNIT); } wrap!(s, 4, ST, |t| Tm::Lam(name, t)); }
            if n == 1 && q != CONT {
                if ft == 0 { if let Some((h, t)) = list(q) { if h == goal { add(&mut o, 15, 2 * ST + HEAD, bound, || Tm::S("#headList")); } if t == goal && t != JUNK { add(&mut o, 15, 2 * ST + TAIL, bound, || Tm::S("#tailList")); } } }
                if ft == 0 && ((q >= TF0 && q <= TF3 && goal > q + 1 && goal <= TF8 && (goal <= TF3 || goal == TF8)) || (q == C0 && goal == C2)) { let k = (goal - q) as i64 + (goal == TF8) as i64; add(&mut o, 37, 4 * ST + DROP + k * DROPK, bound, || Tm::App(bi("#dropList"), cell(Tm::K(k)))); }
                if ft == tn { if let Some((y, nm, e)) = un(p) { if y == goal { add(&mut o, 11, ST + e, bound, || Tm::S(nm)); } } if let Some((_, _, pr)) = rec(p) { if pr == goal { add(&mut o, 11, ST + UNC, bound, || Tm::S("#unConstrData")); } } }
                if ft == 0 { for r in [CTX, T, INFO, SOME, OUT, DAT] { let (_, fl, pr) = rec(r).unwrap(); if q == pr && goal == fl { add(&mut o, 19, 3 * ST + SND, bound, || Tm::S("#sndPair")); } } }
            }
            if n == 2 {
                let (p2, t2) = plain(st.at(1) & 0x7f); let q2 = st.at(1) & 0x7f;
                if goal == EQ && ft == tn | t2 && (p == VV && p2 == VAL || p == VAL && p2 == VV) { add(&mut o, 11, ST + EQU, bound, || Tm::S("#equalsData")); }
                if goal == DIFF && ft == 0 && q == N1I && q2 == NI { add(&mut o, 11, ST + SUB, bound, || Tm::S("#subtractInteger")); }
                if ft == 0 && ((q == TAG0 && q2 == goal && list(goal).is_some()) || (q == TAG1 && list(q2).map_or(false, |(_, t)| t == goal && t != JUNK))) { let k = (q - TAG0) as i64; add(&mut o, 15, 2 * ST + DROP + k * DROPK, bound, || Tm::S("#dropList")); }
            }
            if n >= 3 && self.picks & if q == RT { 1 } else { 2 } != 0 && (q == RT || q == EQ) {
                let (fa, b, r, nm) = if q == RT { (F2, 19, 3 * ST + CHO, "#chooseList") } else { (F6, 15, 2 * ST + ITE, "#ifThenElse") };
                let a = st.at(1) & 0x7f;
                if n == 3 && ft == 0 && a != CONT && taint(a, fa) == Some(goal) { add(&mut o, b, r, bound, || Tm::S(nm)); }
                if n == 3 && ft == fa && a == UNIT && goal == UNIT { add(&mut o, b, r, bound, || Tm::S(nm)); }
                if a == CONT && f & (fa | F8) == fa && n > 3 { let mut s = st.drop(3); s.g = st.k[0] & !1; s.f &= !fa; s.al = 0; let s = self.norm(s); for x in self.solve(s, bound - b * BIT - r).iter() { let y = &x.t; let y = y.clone(); add(&mut o, b + x.b, r + x.r, bound, || Tm::Lam(0, Rc::new(Tm::App(bi(nm), y)))); } }
            }
            if let Some((_, fl, _)) = rec(p) { let (h, t) = list(fl).unwrap(); let mut s = st.drop(1).push(t).push(h); s.f &= !tn; s.al = POP << 4; let j = self.w.j; wrap!(s, 16, 2 * ST + j, |t| Tm::App(cell(Tm::S("J")), t)); }
            if (p == INFO || p == OUT) && (tn == 0 || f & tn != 0) { let q = p; let k = if self.w.junk { 2 } else { 1 }; if n >= k && (k == 1 || st.at(1) & 0x7f != CONT) {
                let r = ST + if q == INFO { self.w.fi } else { self.w.fo }; let fin = if q == INFO { FI } else { FO };
                if n == k && goal == fin && f == tn { if st.g & m(KN) == 0 { add(&mut o, 12, r, bound, || Tm::S("W")); } }
                self.walk(fin, State { f: f & !tn, ..st.drop(k) }, 12, r, bound, "W", &mut o); } }
            for fin in [FI, FO] { if st.g & m(fin) != 0 { self.walk(fin, st, 12, ST, bound, if fin == FI { "fi" } else { "fo" }, &mut o); } }
        }
        if st.g & m(KN) != 0 && f & F8 == 0 && n > 0 { let i = (0..n).filter(|&i| st.at(i) & 0x7f == CONT).count(); let mut s = st; s.g = st.k[i] & !1; s.k[i] = 0; if i == 0 { s.k[1] = 0; } s.al = POP << 4;
            for j in 0..n { if st.at(j) & 0x7f != CONT { s.s &= !((PU as u128) << (8 * j)); } } let s = self.norm(s);
            for x in self.solve(s, bound - 12 * BIT - ST).iter() { let t = x.t.clone(); add(&mut o, 12 + x.b, ST + x.r, bound, || Tm::Lam(0, cell(Tm::App(cell(Tm::S("k")), t)))); } }
        // arguments: a continuation, values, lists taken apart, tests. An argument is pushed right before what takes it, so after most pushes only one kind of move is left (see memo: order)
        let mode = st.al >> 4; let top = if n > 0 { st.at(0) & 0x7f } else { 0 };
        let lst = top == INSL || top == OUTSL || top == T2 && f & F5 != 0;
        if (mode == NEEDK || (mode == FREE || mode == POP) && lst) && (top != T2 || n > 1 || self.w.end && self.kend) {
            if st.k[1] != 0 { self.kfull += 1; } else { let mut s = st.push(CONT); s.al = FIND << 4; s.k = [st.g | 1, st.k[0]];
                // the continuation is solved when it's used, so its term comes back inside, and lift moves it out
                let s = self.norm(s); for x in self.solve(s, bound - c(4, 1)).iter() { if let Some(t) = lift(&x.t) { add(&mut o, 4 + x.b, ST + x.r, bound, || t); } } } }
        if lst && top == T2 && mode != CONS && mode != FIND {
            if !self.w.end { if n == 1 && goal != T2 { self.split(st, st.push(goal | PU).mode(FIND), goal, 4, bound, &mut o, |a, v| Tm::App(a, v)); }
                if n > 2 { self.split(st, st.push(FO | PU).mode(FIND), FO, 4, bound, &mut o, |a, v| Tm::App(a, v)); } }
            else { for y in 1..NV { let (yp, yt) = plain(y); if y == JUNK || y == T2 || yt != 0 && f & yt == 0 || yt == 0 && G0 & m(yp) != 0 || rec(yp).is_none() && [PSOME, POUT, INSL, OUTSL, FO, FI, TAG0, TAG1, TAG2].contains(&yp) { continue; }
                self.split(st, st.push(y | PU).mode(FIND), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); } } }
        if mode == NEEDK && top == OUTSL && self.w.hit[0] == "r" && self.w.hit.len() == 2 { self.split(st, st.push(FO | PU).mode(FIND), FO, 4, bound, &mut o, |a, v| Tm::App(a, v)); }
        let find = mode == FIND || n == 0 && mode == FREE && (goal == FO || goal == FI);
        if find { let fin = if n == 0 { goal } else { match st.at(1) & 0x7f { INSL => FI, _ => FO } }; let r = if fin == FI { INFO } else { OUT };
            for y in [r, taint(r, F2).unwrap(), taint(r, F6).unwrap()] { let t = plain(y).1; if t != 0 && f & t == 0 { continue; }
                if self.w.junk { self.split(st, st.push(JUNK).push(y | PU).mode(CONS), y, 18, bound, &mut o, |a, v| Tm::App(cell(Tm::App(a, v)), cell(Tm::S("unit")))); } else { self.split(st, st.push(y | PU).mode(CONS), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); } }
            if self.w.junk { let l = if fin == FI { C2 } else { R1 }; self.split(st, st.push(JUNK).push(r).mode(CONS), l, 6, bound, &mut o, |a, v| Tm::Case(v, vec![a])); } }
        if st.g & m(KN) != 0 && (mode == ARGS || mode == FREE) && n < 12 { for y in 1..NV { let (yp, yt) = plain(y); if [JUNK, CTX, KN, FO, FI, TAG0, TAG1, TAG2, INSL, OUTSL].contains(&yp) || yt != 0 && f & yt == 0 { continue; }
            self.split(st, st.push(y | PU).mode(ARGS), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); } }
        if mode == SEC { for y in 1..NV { let (yp, yt) = plain(y); if yt != 0 && f & yt == 0 { continue; }
            if goal == EQ && (yp == VAL && top_plain(top) == VV || yp == VV && top_plain(top) == VAL) || goal == DIFF && y == N1I { self.split(st, st.push(y | PU).mode(CONS), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); } } }
        if mode == FREE || mode == POP {
            if self.two && top == JUNK && f & F2 != 0 { let s = State { f: f & !F2, al: 0, ..st.drop(1) }; self.split(st, s, REDM, 33, bound, &mut o, |a, v| Tm::App(cell(Tm::Case(v, vec![cell(Tm::Lam(JUNK, cell(Tm::S("#chooseList"))))])), a)); }
            if n == 2 { for (y, t, bit) in [(RT, F2, 1), (EQ, F6, 2)] { if self.picks & bit != 0 && (plain(goal).1 == t && plain(goal).0 == top || f & t != 0 && top == UNIT && goal == UNIT) {
                self.split(st, st.push(y | PU).mode(CONS), y, 4, bound, &mut o, |a, v| Tm::App(a, v));
                if y == RT { self.split(st, st.push(RT).push(JUNK).mode(POP), REDM, 6, bound, &mut o, |a, v| Tm::Case(v, vec![a])); } } } }
        }
        let mut near = 0; for r in Self::roots(f, goal) { near |= self.anc[r as usize]; } if f & F8 != 0 { near |= m(plain(st.kv).0); }
        if mode == FREE { for y in 1..NV { if y == JUNK || y == CTX { continue; }
            let (yp, yt) = plain(y); if near & m(yp) == 0 && y != UNIT { continue; } if yt != 0 && f & yt == 0 { continue; }
            // [M y]
            let ok = rec(yp).is_some() && yp != CTX || n == 0 && (list(y).map_or(false, |(h, t)| (h == goal || t == goal) && goal != JUNK) || y >= TF0 && y <= TF3 && goal > y && goal <= TF8 || y == C0 && goal == C2
                || un(yp).map_or(false, |u| u.0 == goal) || rec(yp).map_or(false, |r| r.2 == goal) || rec(goal_rec(goal)).map_or(false, |r| r.2 == y && r.1 == goal));
            if ok { self.split(st, st.push(y | PU).mode(CONS), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); }
            if n == 0 && (goal == EQ && (yp == VAL || yp == VV) || goal == DIFF && y == NI) { self.split(st, st.push(y | PU).mode(SEC), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); }
            if y == INSL || y == OUTSL || y == T2 && f & F5 != 0 { self.split(st, st.push(y | PU).mode(NEEDK), y, 4, bound, &mut o, |a, v| Tm::App(a, v)); }
            // (case y M)
            if yt == 0 && list(y).is_some() { let (h, t) = list(y).unwrap(); self.split(st, st.push(t).push(h).mode(POP), y, 6, bound, &mut o, |a, v| Tm::Case(v, vec![a])); }
            for r in [CTX, T, INFO, SOME, OUT, DAT] { let (tg, fl, pr) = rec(r).unwrap(); if y == pr { self.split(st, st.push(fl).push(tg).mode(POP), y, 6, bound, &mut o, |a, v| Tm::Case(v, vec![a])); } }
            if st.al != 0 {
                let fa = match y { EQ if st.al & 2 != 0 => F6, DIFF if st.al & 4 != 0 => F7, RT if st.al & 1 != 0 => F2, _ => 0 };
                if fa & f != 0 { self.split(st, State { f: f & !fa, ..st }, y, 11, bound, &mut o, |a, v| Tm::Case(v, vec![cell(Tm::S("error")), a])); }
                if st.al & 8 != 0 && st.g & m(y) == 0 && [FO, T, TF0, TF1, TF2, C0, C1, R1, OUT, NF1, NF2, OF0, OF1].contains(&y) { self.split(st, State { g: st.g | m(y), ..st }, y, 8, bound, &mut o, |a, v| Tm::App(cell(Tm::Lam(0, a)), v)); }
            }
        } }
        o.sort_by_key(|x| x.b);
        if let Some(x) = o.iter().map(|x| x.lin()).min() { if x < lb { self.bad += 1; if self.bad < 12 { println!("BOUND TOO HIGH by {:.2}: {} costs {:.2}: {}", (lb - x) as f64 / 1e4, st.show(), x as f64 / 1e4, show(&o.iter().min_by_key(|x| x.lin()).unwrap().t)); } } }
        let o = Rc::new(o); self.memo.insert(st, (bound, o.clone())); o
    }
    /// own cost b bits and as many steps as nodes (one; two for a let), a value y proving some facts, then the rest
    fn split(&mut self, st: State, rest: State, y: V, b: i64, bound: i64, o: &mut Vec<R>, mk: impl Fn(Tp, Tp) -> Tm) {
        let own = b * BIT + if b == 8 || b == 18 { (b as i64 / 4 - if b == 18 { 1 } else { 0 }) * ST } else if b == 33 { 6 * ST + CHO } else { ST }; let left = bound - own; if left < 0 { return; }
        let g0 = st.g; let mut f1 = rest.f; let last = rest.goal == UNIT && b != 11 && b != 33 && y != UNIT;
        // facts only add to a bound, so with none on one side the bound is lowest: most pairs stop here
        if rest.f != 0 { let v = self.norm(State { g: g0 & !m(KN), s: 0, k: [0, 0], f: 0, goal: y, al: 0, kv: st.kv }); let a = self.lbc(&v); if a > left { return; } let r = self.norm(State { f: 0, ..rest }); if a + self.lbc(&r) > left { return; } }
        loop { // every subset of the facts
            let v = self.norm(State { g: g0 & !m(KN), s: 0, k: [0, 0], f: f1, goal: y, al: 0, kv: st.kv }); let lv = self.lbc(&v);
            if lv <= left && !(last && rest.f & !f1 == 0 && f1 & F8 == 0) { let r = State { f: rest.f & !f1, ..rest }; let r = self.norm(r); let lr = self.lbc(&r);
                if lv + lr <= left {
                    let (vs, rs) = if lv <= lr { let vs = self.solve(v, left - lr); if vs.is_empty() { (vs.clone(), vs) } else { let mv = vs.iter().map(|x| x.lin()).min().unwrap(); (vs, self.solve(r, left - mv)) } }
                        else { let rs = self.solve(r, left - lv); if rs.is_empty() { (rs.clone(), rs) } else { let mr = rs.iter().map(|x| x.lin()).min().unwrap(); (self.solve(v, left - mr), rs) } };
                    for a in vs.iter() { for z in rs.iter() { add(o, b + a.b + z.b, own - b * BIT + a.r + z.r, bound, || match mk(z.t.clone(), a.t.clone()) { Tm::App(l, x) if b == 8 => { let body = if let Tm::Lam(_, t) = &*l { t.clone() } else { unreachable!() }; Tm::App(cell(Tm::Lam(y, body)), x) } t => t }); } } } }
            if f1 == 0 { break; } f1 = (f1 - 1) & rest.f;
        }
    }
    /// a finder with k and the list waiting
    fn walk(&mut self, fin: V, st: State, b: i64, r: i64, bound: i64, nm: &'static str, o: &mut Vec<R>) {
        if st.len() < 2 { return; } let k = st.at(0) & 0x7f; let l = st.at(1) & 0x7f;
        if (fin == FI && l == INSL || fin == FO && l == OUTSL) && k == CONT && st.f & F8 == 0 {
            let r = r + if fin == FI { self.w.h1 } else { self.w.h2 }; let mut s = self.hit(&st, st.drop(2), fin == FI); s.al = POP << 4; let s = self.norm(s);
            for x in self.solve(s, bound - b * BIT - r).iter() { let t = x.t.clone(); add(o, b + x.b, r + x.r, bound, || Tm::Lam(0, cell(Tm::App(cell(Tm::S(nm)), t)))); } }
        if fin == FO && l == OUTSL && k == FO { let s = self.hit(&st, st.drop(2), false); let r = r + self.w.h2; self.walk(FO, State { g: st.g, al: 0, ..s }, b, r, bound, nm, o); return; }
        if fin == FO && l == T2 && st.f & F5 != 0 && self.never { let r = r + self.w.nv; let rest = State { f: st.f & !F5, al: 0, ..st.drop(2) };
            if self.w.end { if k == CONT && !self.kend { return; }
                if k == CONT { let i = (0..rest.len()).filter(|&i| rest.at(i) & 0x7f == CONT).count(); if i > 1 { self.kfull += 1; return; } let mut s = rest; s.k = if i == 0 { [st.k[0], 0] } else { [st.k[1], st.k[0]] };
                    s.g = st.g & (G0 | m(REDM) | m(RT)) | m(if self.w.vnamed { VAL } else { OF1 }) | m(KN); s.al = 14; let s = self.norm(s);
                    for x in self.solve(s, bound - b * BIT - r).iter() { let t = x.t.clone(); add(o, b + x.b, r + x.r, bound, || Tm::End(cell(Tm::S(nm)), KN, t)); } return; }
                // the end of the list may hold any program: it sees the record's second list and k, and what had a name before the first walk
                if k == JUNK { let mut s = rest; s.g = st.g & (G0 | m(REDM) | m(RT)) | m(if self.w.vnamed { VAL } else { OF1 }); s.al = 14; let s = self.norm(s); let w = c(26, 4); // k is of no use, but has to be read: (case k (\ _ _ N))
                    for x in self.solve(s, bound - b * BIT - r - w).iter() { let t = x.t.clone(); add(o, b + 26 + x.b, r + 4 * ST + x.r, bound, || Tm::End(cell(Tm::S(nm)), k, cell(Tm::Case(cell(Tm::Var(JUNK)), vec![cell(Tm::Lam(JUNK, cell(Tm::Lam(JUNK, t))))])))); } return; }
                let mut s = rest; s.g = st.g & (G0 | m(REDM) | m(RT)) | m(if self.w.vnamed { VAL } else { OF1 }) | m(k); s.f |= F8; s.kv = k; s.al = 14; let s = self.norm(s);
                for x in self.solve(s, bound - b * BIT - r).iter() { let t = x.t.clone(); add(o, b + x.b, r + x.r, bound, || Tm::End(cell(Tm::S(nm)), k, t)); } return; }
            if rest.len() == 0 && k == st.goal && rest.f == 0 && (self.retnever || k == UNIT) { add(o, b, r, bound, || Tm::S(nm)); }
            if k == CONT && rest.len() > 0 { let mut s = rest; s.g = st.k[0] & !1; let s = self.norm(s); for x in self.solve(s, bound - b * BIT - r).iter() { let t = x.t.clone(); add(o, b + x.b, r + x.r, bound, || Tm::Lam(0, cell(Tm::App(cell(Tm::S(nm)), t)))); } }
            if k == FO { self.walk(FO, rest, b, r, bound, nm, o); } }
    }
}
fn top_plain(t: V) -> V { if t == 0 || t == CONT { 0 } else { plain(t).0 } }
fn goal_rec(g: V) -> V { match g { C0 => CTX, TF0 => T, IF0 => INFO, SF0 => SOME, OF0 => OUT, DF0 => DAT, _ => 0 } }
/// Lam(0, App(head, K)) deep inside a term is a head whose waiting continuation K must move out to where it was pushed: take the first one out and give (term without it) K
fn lift(t: &Tp) -> Option<Tm> {
    fn go(t: &Tp, found: &mut Option<Tp>) -> Tp {
        if found.is_some() { return t.clone(); }
        match &**t { Tm::Lam(0, b) => if let Tm::App(h, k) = &**b { *found = Some(k.clone()); h.clone() } else { unreachable!() },
            Tm::Lam(v, b) => { let b = go(b, found); cell(Tm::Lam(*v, b)) } Tm::App(f, a) => { let f = go(f, found); let a = go(a, found); cell(Tm::App(f, a)) }
            Tm::End(f, x, b) => { let b = go(b, found); cell(Tm::End(f.clone(), *x, b)) }
            Tm::Case(s, bs) => { let mut bs = bs.clone(); let l = bs.len() - 1; bs[l] = go(&bs[l], found); cell(Tm::Case(s.clone(), bs)) } _ => t.clone() } }
    let mut k = None; let r = go(t, &mut k); k.map(|k| Tm::App(r, k))
}
const H2: u64 = 1; const OCTX: u64 = 2; const OT: u64 = 4; const H1: u64 = 8; const CNF1: u64 = 16; const UT: u64 = 32;
/// the bound's bookkeeping: g named, s waiting, p waiting because pushed, a any of them; ev: what's been paid for already; fr: names already read
struct Lb<'a> { g: u128, s: u128, p: u128, a: u128, sum: i64, ev: u64, w: &'a Form, fr: u128, goal: V, both: bool, five: bool, used: u128 }
const OPEN: i64 = 1_600_000;
/// everything above our own input
const G0: u128 = 1 << CTX | 1 << C0 | 1 << C1 | 1 << C2 | 1 << T | TFS | 1 << TF8 | 1 << INFO | 1 << INSD | 1 << OUTSD | 1 << REDD | 1 << IF0 | 1 << IF1 | 1 << PCTX | 1 << PT | 1 << PINFO;
/// what may come next: anything; what takes the top argument; a continuation; a finder; a second operand; anything that uses the top
const FREE: u8 = 0; const CONS: u8 = 1; const NEEDK: u8 = 2; const FIND: u8 = 3; const SEC: u8 = 4; const POP: u8 = 5; const ARGS: u8 = 6;
const NAMED: i64 = c(16, 2); // to give a waiting value a name and read it once
const TFO: u128 = 1 << TF0 | 1 << TF1 | 1 << TF2; const TFS: u128 = TFO | 1 << TF3;
impl<'a> Lb<'a> {
    fn once(&mut self, e: u64) -> bool { let r = self.ev & e == 0; self.ev |= e; r }
    /// a waiting list that a builtin can take as it is, because its head, its tail or itself is the result wanted
    fn direct(&self, v: V) -> bool { v == self.goal || list(v).map_or(true, |(h, t)| h == self.goal || t == self.goal) || v >= TF0 && v <= TF8 && self.goal >= TF0 && self.goal <= TF8 || v == C0 && self.goal == C2 }
    fn var(&mut self, v: V) { if self.fr & m(v) != 0 { return; } if self.s & m(v) == 0 { self.fr |= m(v); self.sum += c(12, 1); } else if self.p & m(v) == 0 && !self.direct(v) { self.fr |= m(v); self.sum += NAMED; } }
    fn has(&mut self, v: V) -> bool { if self.a & m(v) != 0 { self.used |= m(v); self.var(v); true } else { false } }
    /// a value that's opened by a builtin: named and read (or taken by #headList, a little dearer)
    fn arr(&mut self, v: V) -> bool { self.used |= m(v); if self.p & m(v) != 0 { true } else if self.s & m(v) != 0 && un(v).map_or(false, |u| u.0 == self.goal) { self.sum -= c(4, 1); true } else if self.g & m(v) != 0 { self.sum += c(12, 1); true } else { if v != self.goal { self.sum += NAMED; } else if self.s & m(v) == 0 { self.sum += c(15, 2) } self.s & m(v) != 0 } }
    fn octx(&mut self) { if self.once(OCTX) { if self.s & m(CTX) != 0 { self.used |= m(CTX); self.sum += c(16, 2) + self.w.j; if self.goal == UNIT { self.sum += NAMED; } } else { self.sum += OPEN; self.has(CTX); } } }
    fn t(&mut self) { if self.has(T) || self.has(C0) { return; } self.octx(); }
    fn opent(&mut self, of: u128) -> bool { if self.a & m(PT) != 0 { return true; } if self.a & of != 0 { self.used |= of; return true; } if self.once(OT) { if self.g & m(T) != 0 { self.sum += OPEN; } else { self.sum += c(16, 2) + self.w.j; } self.t(); } false }
    /// one use of the transaction's rest
    fn tl(&mut self, of: u128) { let have = self.opent(of); if self.goal != UNIT && (TF0..=TF3).any(|v| of & self.s & m(v) != 0 && self.direct(v)) { return; } if self.g & of != 0 { self.sum += c(12, 1); } else if !self.once(UT) { self.sum += c(12, 1); } else if (have || self.g & m(T) == 0) && self.goal == UNIT { self.sum += NAMED; } }
    fn info(&mut self) { if self.has(INFO) { return; } if self.has(C2) { self.sum += c(6, 1); return; } self.sum += c(25, 4); if self.has(C1) || self.has(C0) { return; } self.octx(); }
    fn insl(&mut self) { if self.has(INSL) { return; } self.sum += c(19, 3) + 37162; if self.arr(INSD) { return; } if self.has(TF0) { return; } if self.once(OT) { self.sum += OPEN; self.t(); } }
    fn outsl(&mut self) { if self.has(OUTSL) { return; } self.sum += c(19, 3) + 37162; self.outsd(); }
    fn outsd(&mut self) { if self.arr(OUTSD) { return; } if self.a & m(TF2) == 0 { self.sum += c(10, 2); } self.tl(TFO); }
    fn redm(&mut self) { if self.a & m(RT) != 0 || self.has(REDM) { return; } self.sum += c(15, 2) + 36217; self.redd(); }
    fn redd(&mut self) { if self.arr(REDD) { return; } if self.has(TF8) { return; } self.sum += if self.a & TFS == 0 && self.g & m(T) != 0 { c(40, 5) } else { c(44, 6) } + DROP + 5 * DROPK + HEAD; self.tl(TFS); }
    fn hit1(&mut self) { if self.once(H1) { self.sum += self.w.h1 + c(4, 1) + self.w.hit.iter().filter(|x| *x != "V0" && *x != "V" && *x != "r" && *x != "r0").count() as i64 * c(4, 1); if self.a & m(FI) != 0 { self.var(FI); } else { self.sum += c(12, 1) + self.w.fi; self.info(); } self.insl(); } }
    fn out(&mut self) { if self.has(OUT) || self.has(R1) { return; } self.hit1(); if self.goal == UNIT { self.sum += NAMED; } }
    /// Some n to n's record opened: from the stack J is best and leaves a [] to drop, otherwise written out
    fn some(&mut self) { if self.has(SOME) || self.has(IF0) { return; } if self.has(IF1) { self.sum += c(6, 1); return; } if self.ev & H1 != 0 && !self.w.hit.iter().any(|x| x.starts_with('V')) { self.sum += OPEN + c(12, 1); return; } if self.ev & H1 != 0 { if self.w.hit.iter().any(|x| x == "V") { self.sum += if self.goal == UNIT { c(22, 3) } else { c(15, 2) + HEAD }; } return; } self.info(); self.sum += OPEN; }
    fn n(&mut self) { if self.arr(N) { return; } if self.has(SF0) { return; } self.sum += if self.g & m(SOME) != 0 || self.goal != UNIT { c(24, 4) + 114607 } else { c(20, 3) + self.w.j }; self.some(); }
    fn ni(&mut self) { if self.has(NI) { return; } self.sum += c(15, 2) + 33420; self.n(); }
    fn n1i(&mut self) { if self.has(N1I) { return; } self.sum += c(15, 2) + 33420; self.n1(); }
    fn n1(&mut self) { if self.arr(N1) { return; } if self.has(DF0) || self.has(PDAT) { return; } self.sum += c(24, 4) + 114607; self.dat(); }
    fn nf1(&mut self) { if !self.once(CNF1) { return; } if self.ev & H2 != 0 { if self.w.hit.iter().any(|x| x == "r") { self.sum += c(6, 1); if self.both { self.sum += if self.w.end && self.five { c(12, 1) } else { NAMED }; } } } else { self.has(NF1); self.sum += c(6, 1); } }
    fn dat(&mut self) { if self.has(DAT) { return; } self.sum += if self.goal == DAT { 0 } else if self.five && !self.w.end || self.a & m(NF2) != 0 { c(6, 1) } else { c(15, 2) + HEAD }; if self.a & m(NF2) != 0 { self.used |= m(NF2); if self.a & m(NF1) == 0 { self.var(NF2); } return; } self.nf1(); }
    fn vv(&mut self) { if self.arr(VV) { return; } let new = self.ev & CNF1 == 0; self.nf1(); if new && self.ev & CNF1 != 0 && !self.both { self.sum -= if self.goal == VV { c(6, 1) } else { c(3, 0) - HEAD }; } }
    fn val(&mut self) { if self.w.end && self.five { if self.p & m(VAL) == 0 { self.sum += if self.goal == VAL { c(12, 1) } else if self.ev & H2 != 0 { if self.w.hit.iter().any(|x| x == "V") { c(22, 3) } else if self.w.hit.iter().any(|x| x == "V0") { NAMED } else if self.w.vnamed { c(12, 1) } else { c(18, 2) } }
            else if self.s & m(VAL) != 0 { NAMED } else if self.g & m(VAL) != 0 || self.w.vnamed { c(12, 1) } else { c(18, 2) }; } self.used |= m(VAL) | m(OF1); return; } if self.arr(VAL) { return; } if self.ev & H2 != 0 && self.w.hit.iter().any(|x| x.starts_with('V')) { return; } if self.has(OF1) || self.has(OF0) { return; } self.sum += OPEN; self.out(); }
}
// ---- following a written program: what it costs, and how far under that the bound is at every state
fn tokens(s: &str) -> Vec<String> { s.replace('(', " ( ").replace(')', " ) ").replace('[', " [ ").replace(']', " ] ").split_whitespace().map(|x| x.into()).collect() }
fn read(t: &[String], i: &mut usize) -> Tp {
    let x = t[*i].clone(); *i += 1;
    if x == "[" { let mut f = read(t, i); while t[*i] != "]" { let a = read(t, i); f = cell(Tm::App(f, a)); } *i += 1; return f; }
    if x == "(" { if t[*i] == "\\" { *i += 1; let mut ns = vec![]; loop { ns.push(t[*i].clone()); *i += 1; let nx = &t[*i]; if nx == "(" || nx == "[" || t[*i + 1] == ")" { break; } } let b = read(t, i); *i += 1; return ns.iter().rev().fold(b, |b, n| cell(Tm::Lam(id(n), b))); }
        *i += 1; let s = read(t, i); let mut bs = vec![]; while t[*i] != ")" { bs.push(read(t, i)); } *i += 1; return cell(Tm::Case(s, bs)); }
    if let Ok(n) = x.parse() { return cell(Tm::K(n)); } if let Some(v) = NAMES.iter().position(|n| n.to_lowercase() == x) { if x != "unit" && !x.is_empty() { return cell(Tm::Var(v as V)); } }
    cell(Tm::S(Box::leak(x.into_boxed_str())))
}
fn id(n: &str) -> V { if n == "_" { JUNK } else { NAMES.iter().position(|x| x.to_lowercase() == n).unwrap_or_else(|| panic!("name {n}")) as V } }
#[derive(Clone)] enum It { V(V), K(Tp, u128) }
type Out = (Option<V>, i64, i64, u8); // the value (None: a function), bits, run, facts
struct Tr<'a> { end: Option<Tp>, e: &'a mut Eng, log: Vec<(String, i64, i64)> }
impl<'a> Tr<'a> {
    fn st(&mut self, g: u128, s: &[It]) -> State { let mut t = State { g, s: 0, k: [0, 0], f: 0, goal: UNIT, al: 0, kv: 0 }; for x in s.iter().rev() { match x { It::V(v) => t = t.push(*v), It::K(_, g) => { t = t.push(CONT); t.k = [*g | 1, t.k[0]]; } } } t }
    fn go(&mut self, t: &Tp, g: u128, s: Vec<It>) -> Out {
        let o = self.step(t, g, &s); if let Some(v) = o.0 { let mut st = self.st(g, &s); st.f = o.3; st.goal = v; let st = self.e.norm(st); let l = self.e.lb(&st); let c = o.1 * BIT + o.2; if l > c || s.len() > 0 || true { self.log.push((st.show(), l, c)); } } o }
    fn add(o: Out, b: i64, r: i64, f: u8) -> Out { assert!(o.3 & f == 0); (o.0, o.1 + b, o.2 + r, o.3 | f) }
    fn arg(&mut self, a: &Tp, g: u128) -> (It, Out) { if matches!(**a, Tm::Lam(..)) || matches!(&**a, Tm::App(f, _) if matches!(**f, Tm::S("J"))) { return (It::K(a.clone(), g), (None, 0, 0, 0)); } let o = self.go(a, g, vec![]); (It::V(o.0.expect("a value") | PU), o) }
    fn step(&mut self, t: &Tp, g: u128, s: &[It]) -> Out {
        let v = |i: usize| if let It::V(v) = &s[i] { *v & 0x7f } else { panic!("a function where a value is needed") };
        match &**t {
            Tm::Lam(x, b) => { let y = v(0); assert!(*x == JUNK || *x == y, "{} is {}", NAMES[*x as usize], NAMES[y as usize]); let o = self.go(b, if *x == JUNK { g } else { g | m(y) }, s[1..].to_vec()); Self::add(o, 4, ST, 0) }
            Tm::App(f, a) if matches!(**f, Tm::S("J")) => { let (p, tn) = plain(v(0)); let (h, r) = list(rec(p).unwrap().1).unwrap(); let mut n = vec![It::V(h), It::V(r)]; n.extend_from_slice(&s[1..]); let j = self.e.w.j; let o = self.go(a, g, n); Self::add(o, 16, 2 * ST + j, tn) }
            Tm::App(f, a) if matches!(**f, Tm::S("#dropList")) && matches!(**a, Tm::K(_)) => { let k = if let Tm::K(k) = **a { k } else { 0 }; assert!(s.len() == 1); let to = v(0) + k as V; (Some(if to == TF8 + 1 { TF8 } else { assert!(to < TF8); to }), 37, 4 * ST + DROP + k * DROPK, 0) }
            Tm::App(f, a) => { let (x, o) = self.arg(a, g); let mut n = vec![x]; n.extend_from_slice(s); let r = self.go(f, g, n); Self::add(r, o.1 + 4, o.2 + ST, o.3) }
            Tm::Case(x, bs) => { let o = self.go(x, g, vec![]); let y = o.0.unwrap(); let own = if bs.len() == 1 { 6 } else { 11 }; let mut n = vec![]; let mut f = 0;
                if let Some((h, r)) = list(y) { n = vec![It::V(h), It::V(r)]; } else if y == EQ { f = F6 } else if y == DIFF { f = F7 } else if y == RT { f = F2 } else { let r = [CTX, T, INFO, SOME, OUT, DAT].into_iter().map(|r| rec(r).unwrap()).find(|r| r.2 == y).expect("case on what?"); n = vec![It::V(r.0), It::V(r.1)]; }
                n.extend_from_slice(s); let r = self.go(&bs[bs.len() - 1], g, n); Self::add(r, o.1 + own, o.2 + ST, o.3 | f) }
            Tm::Var(x) if (*x == FO || *x == FI) && s.len() >= 2 => { assert!(g & m(*x) != 0); self.fin(g, *x, 12, ST, s) }
            Tm::Var(x) => { assert!(g & m(*x) != 0 && s.is_empty(), "{}", NAMES[*x as usize]); (Some(*x), 12, ST, 0) }
            Tm::S("unit") => (Some(UNIT), 10, ST, 0),
            Tm::S("W") => { let k = if self.e.w.junk { 2 } else { 1 }; let (fin, c) = if v(0) == INFO { (FI, self.e.w.fi) } else { assert!(v(0) == OUT); (FO, self.e.w.fo) }; if s.len() == k { (Some(fin), 12, ST + c, 0) } else { self.fin(g, fin, 12, ST + c, &s[k..]) } }
            Tm::S(b) => { let q = v(0); let (p, tn) = plain(q); let u = s.len() == 1; match *b {
                "#headList" => { assert!(u); (Some(list(q).unwrap().0), 15, 2 * ST + HEAD, 0) } "#tailList" => { assert!(u); (Some(list(q).unwrap().1), 15, 2 * ST + TAIL, 0) }
                "#unConstrData" => { assert!(u); (Some(rec(p).unwrap().2), 11, ST + UNC, tn) } "#sndPair" => { let r = [CTX, T, INFO, SOME, OUT, DAT].into_iter().map(|r| rec(r).unwrap()).find(|r| r.2 == q).unwrap(); (Some(r.1), 19, 3 * ST + SND, 0) }
                "#equalsData" => { let (p2, t2) = plain(v(1)); assert!(p == VV && p2 == VAL || p == VAL && p2 == VV); (Some(EQ), 11, ST + EQU, tn | t2) } "#subtractInteger" => { assert!(q == N1I && v(1) == NI); (Some(DIFF), 11, ST + SUB, 0) }
                "#chooseList" => { assert!(q == RT && s.len() == 3); (Some(taint(v(1), F2).unwrap()), 19, 3 * ST + CHO, 0) } "#ifThenElse" => { assert!(q == EQ && s.len() == 3); (Some(taint(v(1), F6).unwrap()), 15, 2 * ST + ITE, 0) }
                _ => { let (r, n, e) = un(p).unwrap_or_else(|| panic!("{b} on {}", NAMES[p as usize])); assert!(n == *b && u); (Some(r), 11, ST + e, tn) } } }
            _ => panic!("{t:?}") }
    }
    fn fin(&mut self, g: u128, f: V, b: i64, r: i64, s: &[It]) -> Out {
        let l = if let It::V(v) = &s[1] { v & 0x7f } else { panic!() };
        if l == T2 { assert!(f == FO); let k = if let It::V(v) = &s[0] { v & 0x7f } else { panic!() }; if let (true, Some(n)) = (self.e.w.end, self.end.clone()) { let g = g & (G0 | m(REDM) | m(RT)) | m(if self.e.w.vnamed { VAL } else { OF1 }) | m(k); let o = self.go(&n, g, s[2..].to_vec()); assert!(show(&n).split(|c: char| !c.is_alphanumeric()).any(|x| x == NAMES[k as usize].to_lowercase()), "the end does not read k"); return Self::add(o, b, r + self.e.w.nv, F5); }
            assert!(s.len() == 2); let e = self.e.w.end as i64; return (Some(k), b + 12 * e, r + self.e.w.nv + ST * e, F5); }
        assert!(l == if f == FI { INSL } else { OUTSL }); let It::K(k, g) = &s[0] else { panic!() }; let st = self.st(0, &s[2..]); let h = self.e.hit(&State { k: [1, 0], ..st }, State { s: 0, ..st }, f == FI); let mut n: Vec<It> = (0..h.len()).map(|i| It::V(h.at(i))).collect(); n.extend_from_slice(&s[2..]);
        let o = self.go(k, *g, n); Self::add(o, b, r + if f == FI { self.e.w.h1 } else { self.e.w.h2 }, 0)
    }
}
fn main() { std::thread::Builder::new().stack_size(8 << 30).spawn(run).unwrap().join().unwrap(); }
fn run() {
    let a: Vec<String> = std::env::args().skip(1).collect(); let get = |k: &str| a.iter().position(|x| x == k).map(|i| a[i + 1].clone()); let has = |k: &str| a.iter().any(|x| x == k);
    let line = std::fs::read_to_string(get("--forms").unwrap_or("forms.txt".into())).unwrap(); let want = get("--w").unwrap_or("rs".into());
    let l = line.lines().find(|l| l.split(" | ").next() == Some(&want)).expect("no such form"); let p: Vec<&str> = l.split(" | ").collect(); let u = |i: usize| (p[i].parse::<f64>().unwrap() * 1e4).round() as i64;
    let w = Form { end: !has("--end-k"), vnamed: p[4].ends_with('x'), name: p[0].into(), jbits: p[1].parse().unwrap(), wbits: p[2].parse().unwrap(), whole: u(3), junk: p[4].contains('_'), hit: p[5].split(' ').map(|x| x.into()).collect(), j: u(6), fi: u(7), fo: u(8), h1: u(9), h2: u(10), nv: u(11) }; let mut w = w; if w.end { w.wbits -= 12; w.nv -= ST; }
    let beat: f64 = get("--beat").map_or(7755.0, |x| x.parse().unwrap());
    // 24 bits of version; bytes = (bits / 8 | 0) + 3; so a price is at least 5.5 (bits - 7) + 132 + run
    let fixb = 24 + w.jbits + w.wbits + 16; let fixr = w.whole; let price = |b: i64, r: i64| 44.0 * ((b + fixb) / 8 + 3) as f64 + (r + fixr) as f64 / 1e4;
    let mut e = Eng::new(w); e.scale = get("--scale").map_or(1.0, |x| x.parse().unwrap()); e.round = get("--round").map_or(0, |x| (x.parse::<f64>().unwrap() * 1e4) as i64); e.retnever = !has("--no-return"); e.never = !has("--no-never"); e.kend = !has("--no-kend"); e.two = !has("--no-kpick");
    if let Some(x) = get("--picks") { e.picks = x.parse().unwrap(); } if let Some(x) = get("--limit") { e.limit = x.parse().unwrap(); }
    let bound = ((beat - 132.0 - 5.5 * (fixb as f64 - 7.0)) * 1e4) as i64 - fixr;
    if let Some(k) = get("--follow") { let src = std::fs::read_to_string("known.txt").unwrap(); let l = src.lines().find(|l| l.starts_with(&(k.clone() + " "))).expect("not in known.txt"); let mut end = None; let mut l = l.to_string(); if let Some(p) = l.find(" @ ") { end = Some(read(&tokens(&l[p + 3..]), &mut 0)); l.truncate(p); }
        let t = read(&tokens(&l[k.len()..]), &mut 0);
        let mut tr = Tr { end, e: &mut e, log: vec![] }; let o = tr.go(&t, 0, vec![It::V(CTX)]); let log = std::mem::take(&mut tr.log);
        for (s, l, c) in log.iter().rev() { println!("{:8.1} under {:8.1}: {:7.1} {}", *l as f64 / 1e4, *c as f64 / 1e4, (c - l) as f64 / 1e4, s); }
        println!("{k}: price {:.3}, {} bits, value {}, facts {}", price(o.1, o.2), o.1 + fixb, NAMES[o.0.unwrap() as usize], o.3); return; }
    if has("--probe") { for (g, s) in [(vec![CTX], vec![]), (vec![CTX], vec![C0]), (vec![CTX, C0], vec![]), (vec![CTX], vec![T, C1]), (vec![CTX, C0], vec![T, C1])] { let mut st = State { g: g.iter().fold(0, |a, &v| a | m(v)), s: 0, k: [0, 0], f: 15, goal: UNIT, al: 0, kv: 0 }; for &v in s.iter().rev() { st = st.push(v); } println!("{:.1} {}", e.lb(&st) as f64 / 1e4, st.show()); } return; }
    let start = State { g: 0, s: CTX as u128, k: [0, 0], f: F2 | F5 | F6 | F7, goal: UNIT, al: 0, kv: 0 };
    println!("form {}: {} bits fixed, bound for the rest {:.2}, lower bound at the start {:.2}", e.w.name, fixb, bound as f64 / 1e4, e.lb(&start) as f64 / 1e4);
    let t0 = std::time::Instant::now(); e.stop = Some(t0 + std::time::Duration::from_secs_f64(get("--secs").map_or(480.0, |x| x.parse().unwrap()))); let mut res = Rc::new(vec![]); let step = get("--step").map_or(60.0, |x| x.parse().unwrap()) * 1e4;
    let mut b = e.lb(&start).max(0) + step as i64;
    loop { let bb = b.min(bound); res = e.solve(start, bb); println!("bound {:.1}: {} states, {} solved, {} answers, {:.1}s{}", bb as f64 / 1e4, e.memo.len(), e.n, res.len(), t0.elapsed().as_secs_f64(), if e.over { " OVER THE LIMIT" } else { "" });
        if bb >= bound || e.over || (!res.is_empty() && has("--first")) || t0.elapsed().as_secs_f64() > 400.0 { break; } b += step as i64; }
    let mut v: Vec<&R> = res.iter().collect(); v.sort_by(|x, y| price(x.b, x.r).partial_cmp(&price(y.b, y.r)).unwrap());
    for x in v.iter().take(get("--show").map_or(5, |x| x.parse().unwrap())) { println!("{:.2} {} bits linear {:.2} {}", price(x.b, x.r), x.b + fixb, x.lin() as f64 / 1e4, show(&x.t)); }
    if has("--hist") { let mut h: Vec<_> = e.hist.values().collect(); h.sort_by_key(|x| Reverse(x.0)); for (n, s) in h.iter().take(25) { println!("{n:8} {:.1} {}", e.lb(s) as f64 / 1e4, s.show()); } }
    if e.bad > 0 { println!("{} states where the bound was too high", e.bad); } if e.kfull > 0 { println!("{} times a third continuation was refused", e.kfull); }
}
