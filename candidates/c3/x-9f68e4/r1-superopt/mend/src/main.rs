//! mend CASES PROGRAM.tok [options]: break one place of a program, find by angelic execution which other places could
//! make up for it, and refill those from pieces of the deleted code. See ../memo.md.
//! --w 26      largest weight of a mend (new nodes; a kept or deleted piece counts as one small node)
//! --secs 60   processor time    --slack 0   how much dearer than the start a find may be    --part k/n   every n-th break
//! --guard     only breaks that keep every right answer and accept more (a dropped check)
//! --list      only the breaks and how many places could mend each
#[allow(dead_code)] mod m; #[allow(dead_code)] mod t;
use m::*; use t::{*, T}; use std::collections::{HashMap, HashSet};
extern "C" { fn clock() -> u64; }
fn cpu() -> f64 { unsafe { clock() as f64 / 1e6 } }
const IGNORE: u8 = 255; const X: u8 = 240;
const NONE: u32 = u32::MAX;

/// every binder gets its own symbol, so a piece can be moved wherever its free symbols are in scope
fn unique(t: &T, m: &mut Vec<(u8, u8)>, c: &mut u8) -> T {
    match t {
        T::V(s) => T::V(m.iter().rev().find(|p| p.0 == *s).unwrap().1),
        T::L(s, b) => { let n = *c; *c += 1; assert!(n < X); m.push((*s, n)); let b = unique(b, m, c); m.pop(); T::L(n, Box::new(b)) }
        T::A(f, x) => { let f = unique(f, m, c); T::A(Box::new(f), Box::new(unique(x, m, c))) }
        T::C(s, b) => { let s = unique(s, m, c); T::C(Box::new(s), b.iter().map(|x| unique(x, m, c)).collect()) }
        T::S(i, b) => T::S(*i, b.iter().map(|x| unique(x, m, c)).collect()),
        _ => t.clone(),
    }
}
fn scope(t: &T, p: &[usize]) -> Vec<u8> { let mut o = vec![]; let mut t = t; for &i in p { if let T::L(s, _) = t { o.push(*s) } t = kids(t)[i] } o }
fn sub(t: &T, x: u8, e: &T) -> T {
    match t { T::V(s) => if *s == x { e.clone() } else { t.clone() }, T::L(s, b) => T::L(*s, Box::new(sub(b, x, e))), T::A(f, a) => T::A(Box::new(sub(f, x, e)), Box::new(sub(a, x, e))),
        T::C(s, b) => T::C(Box::new(sub(s, x, e)), b.iter().map(|k| sub(k, x, e)).collect()), T::S(i, b) => T::S(*i, b.iter().map(|k| sub(k, x, e)).collect()), _ => t.clone() }
}
fn fv(t: &T) -> Vec<u8> { let mut o = vec![]; free(t, &mut vec![], &mut o); o }
fn size(t: &T) -> i32 { bits(t, 0) as i32 }
fn all_paths(t: &T) -> Vec<Vec<usize>> { let mut o = vec![]; paths(t, &mut vec![], &mut o); o }

struct Break { t: T, at: Vec<usize>, what: String, saved: i32, lost: Vec<T> }
/// ways to make a program shorter without asking whether it stays right
fn breaks(p: &T, min: i32) -> Vec<Break> {
    let mut out: Vec<Break> = vec![]; let mut seen = HashSet::new(); let whole = size(p);
    for at in all_paths(p) {
        let n = t::at(p, &at).clone(); let sc = scope(p, &at);
        let mut add = |e: T, what: String| {
            let q = put(p, &at, e.clone()); let saved = whole - size(&q); if saved < min { return }
            if !seen.insert(show(&norm(&q, &mut vec![]))) { return }
            // the pieces that are gone: parts of the old node that the new one doesn't hold
            let mut lost: Vec<T> = vec![]; for r in all_paths(&n) { let u = t::at(&n, &r); if size(u) > 12 && !lost.contains(u) { lost.push(u.clone()) } }
            out.push(Break { t: q, at: at.clone(), what, saved, lost });
        };
        // a node becomes a part of itself; at most one binder above that part is still used, and then another value takes its place
        for r in all_paths(&n) { if r.is_empty() { continue }
            let d = t::at(&n, &r).clone(); let inner = scope(&n, &r); let cap: Vec<u8> = fv(&d).into_iter().filter(|s| inner.contains(s)).collect();
            match cap.len() { 0 => add(d.clone(), format!("{} -> {}", cut(&show(&n)), cut(&show(&d)))),
                1 => for &v in &sc { add(sub(&d, cap[0], &T::V(v)), format!("{} -> {} with v{}=v{v}", cut(&show(&n)), cut(&show(&d)), cap[0])) }, _ => {} }
        }
        // a value does a second job
        if size(&n) >= 23 { for &v in &sc { add(T::V(v), format!("{} -> v{v}", cut(&show(&n)))) } add(T::U, format!("{} -> unit", cut(&show(&n)))) }
        if let T::C(s, b) = &n { if b.len() == 2 { add(T::C(s.clone(), vec![b[0].clone()]), format!("second branch of {}", cut(&show(&n)))) } }
    }
    out
}
fn cut(s: &str) -> String { if s.len() > 70 { format!("{}..", s.chars().take(68).collect::<String>()) } else { s.to_string() } }

struct Smp { mc: Mc, en: u32, k: u32, want: bool, first: bool }
struct Ent { id: u32, b: i32, fun: bool, /** holds a deleted piece */ has: bool }
fn isfun(v: V) -> bool { matches!(v, V::Clo(..) | V::Bi(..) | V::Unk(_)) }
/// run a sample on from the hole with a fill, and put the machine back
fn resume(s: &mut Smp, p: &P, db: &Db, id: u32) -> Out { let (c, st, cp, me) = (s.mc.ck(), s.mc.steps, s.mc.cpu, s.mc.mem); let o = s.mc.run(p, db, &[id], 1, S::Ev(id, s.en, s.k)); s.mc.back(c); s.mc.steps = st; s.mc.cpu = cp; s.mc.mem = me; o }

struct Tab<'a> { p: P, db: &'a Db, s: Vec<Smp>, e: Vec<Ent>, v: Vec<V>, st: Vec<usize>, seen: HashMap<u64, i32>, buf: Vec<V>, ck: Vec<Ck>, budget: i32, made: u64, /** the term being made holds a deleted piece */ has: bool, /** terms heavier than this must hold one */ free: i32 }
impl<'a> Tab<'a> {
    fn begin(&mut self) { self.ck.clear(); for s in &self.s { self.ck.push(s.mc.ck()) } self.made += 1 }
    /// keep the value in buf if no term so far gives the same everywhere for as few bits
    fn keep(&mut self, b: i32, op: Op) {
        let n = self.s.len(); let mut h = 5 + self.has as u64;
        // a part that fails on an allowed transaction is no use where it's evaluated; `error` itself is kept for branches not taken
        let any = matches!(op, Op::Err) || (0..n).all(|i| self.buf[i] != V::Err || !self.s[i].want);
        if any { for i in 0..n { let v = self.buf[i]; h = mix(h, self.s[i].mc.sig(self.db, v)) } }
        if any && self.seen.get(&h).map_or(true, |&o| b < o) { self.seen.insert(h, b); self.p.o.push(op); let id = self.p.o.len() as u32 - 1; let fun = self.buf.iter().any(|&v| isfun(v)); let has = self.has; self.e.push(Ent { id, b, fun, has }); self.v.extend(&self.buf) }
        else { for i in 0..n { self.s[i].mc.back(self.ck[i]) } }
    }
    fn go(&mut self, i: usize, st: S, nid: u32) -> V { let s = &mut self.s[i]; s.mc.steps = 0; match s.mc.run(&self.p, self.db, &[NONE], 0, st) { Out::Done(v) => v, Out::Fail => V::Err, Out::Hole(..) => V::Unk(nid) } }
    fn atom(&mut self, t: &T) { let b = size(t); if b > self.budget { return } self.begin(); let id = add(&mut self.p, t); for i in 0..self.s.len() { let e = self.s[i].en; self.buf[i] = self.go(i, S::Ev(id, e, 0), id) } let op = self.p.o[id as usize]; self.keep(b, op); }
    /// a term holds at most one deleted piece, and a heavy one holds exactly one
    fn fits(&mut self, w: i32, k: &[usize]) -> bool { let n = k.iter().filter(|&&x| self.e[x].has).count(); self.has = n == 1; n == 1 || n == 0 && w <= self.free }
    fn val(&self, e: usize, i: usize) -> V { self.v[e * self.s.len() + i] }
    fn upto(&self, w: i32) -> std::ops::Range<usize> { if w < 1 || w as usize >= self.st.len() { 0..0 } else { self.st[w as usize - 1]..self.st[w as usize] } }
    /// all terms of weight w: atoms were put in `at` beforehand
    fn level(&mut self, w: i32, atoms: &[(i32, T, bool)], end: f64) -> bool {
        let n = self.s.len();
        for (aw, t, lost) in atoms { if *aw == w { self.has = *lost; self.atom(t) } }
        for wf in 4..w - 6 { let wx = w - 3 - wf; if wx < 4 { continue } for f in self.upto(wf) { if !self.e[f].fun { continue } if cpu() > end { return false }
            for x in self.upto(wx) { let b = 4 + self.e[f].b + self.e[x].b; if b > self.budget || !self.fits(w, &[f, x]) { continue } self.begin(); let nid = self.p.o.len() as u32; let mut any = false;
                for i in 0..n { let (fv, xv) = (self.val(f, i), self.val(x, i)); self.buf[i] = if fv == V::Err || xv == V::Err || !isfun(fv) { V::Err } else if matches!(fv, V::Unk(_)) || matches!(xv, V::Unk(_)) { V::Unk(nid) } else { let k = self.s[i].mc.frame(Fr::Fun(fv, 0)); self.go(i, S::Ret(xv, k), nid) }; any |= self.buf[i] != V::Err; if i == 0 && self.s[0].want && !any && n < 3 { break } }
                if any { let o = Op::App(self.e[f].id, self.e[x].id); self.keep(b, o); } else { for i in 0..n { self.s[i].mc.back(self.ck[i]) } } } } }
        // case with one branch, or two short ones
        for ws in 5..w - 8 { for s in self.upto(ws) { if cpu() > end { return false } let mut args = false; let mut use_ = [false; 2]; let mut one = false;
            for i in 0..n { match self.val(s, i) { V::Unk(_) => { args = true; one = true } v => { if let Some((_, a, _, _)) = self.s[i].mc.pick(self.db, v, 1) { one = true; args |= a > 0 } if let Some((j, _, _, _)) = self.s[i].mc.pick(self.db, v, 2) { use_[j] = true } } } }
            if one { for x in self.upto(w - 5 - ws) { if args && !self.e[x].fun { continue } self.cased(w, s, &[x]) } }
            if use_ == [true; 2] { let rest = w - 6 - ws; for a in 4..rest - 3 { if a > 12 || rest - a > 12 { continue } for x in self.upto(a) { for y in self.upto(rest - a) { if x != y { self.cased(w, s, &[x, y]) } } } } } } }
        // functions: constant ones, the first of two, and what hands its argument on
        let mk = |t: &mut Self, b: i32, body: Op, s: u8, two: bool| { if b > t.budget { return } t.begin(); t.p.o.push(body); let mut id = t.p.o.len() as u32 - 1; if two { t.p.o.push(Op::Lam(IGNORE, id)); id += 1 } let nid = t.p.o.len() as u32; for i in 0..n { let e = t.s[i].en; t.buf[i] = V::Clo(nid, e) } t.keep(b, Op::Lam(s, id)); };
        for x in self.upto(w - 3) { let (id, b) = (self.e[x].id, self.e[x].b); if b + 4 > self.budget || !self.fits(w, &[x]) { continue } self.begin(); let nid = self.p.o.len() as u32; for i in 0..n { let e = self.s[i].en; self.buf[i] = V::Clo(nid, e) } self.keep(b + 4, Op::Lam(IGNORE, id)); }
        self.has = false; if w == 12 { mk(self, 20, Op::Var(X), X, true); }
        if w == 9 { mk(self, 16, Op::Var(X), X, false); }
        for x in self.upto(w - 12) { let (id, b, fun) = (self.e[x].id, self.e[x].b, self.e[x].fun); if !self.fits(w, &[x]) { continue } self.p.o.push(Op::Var(X)); let v = self.p.o.len() as u32 - 1; mk(self, b + 20, Op::App(v, id), X, false); if fun { let st = self.p.bl.len() as u32; self.p.bl.push(id); mk(self, b + 22, Op::Case(v, st, 1), X, false); } }
        self.st.push(self.e.len()); true
    }
    fn cased(&mut self, w: i32, s: usize, br: &[usize]) {
        let b = 5 + br.len() as i32 + self.e[s].b + br.iter().map(|&x| self.e[x].b).sum::<i32>(); if b > self.budget { return } let mut all = vec![s]; all.extend(br); if !self.fits(w, &all) { return } self.begin(); let nid = self.p.o.len() as u32; let mut any = false;
        for i in 0..self.s.len() { let sv = self.val(s, i); self.buf[i] = if let V::Unk(_) = sv { V::Unk(nid) } else { match self.s[i].mc.pick(self.db, sv, br.len() as u8) { None => V::Err, Some((j, a, x, y)) => { let bv = self.val(br[j], i); if bv == V::Err { V::Err } else if a == 0 { bv } else if let V::Unk(_) = bv { V::Unk(nid) } else { let m = &mut self.s[i].mc; let k = if a == 1 { m.frame(Fr::A1(x, 0)) } else { m.frame(Fr::A2(x, y, 0)) }; self.go(i, S::Ret(bv, k), nid) } } } }; any |= self.buf[i] != V::Err }
        if any { let st = self.p.bl.len() as u32; for &x in br { let id = self.e[x].id; self.p.bl.push(id) } let o = Op::Case(self.e[s].id, st, br.len() as u8); self.keep(b, o); } else { for i in 0..self.s.len() { self.s[i].mc.back(self.ck[i]) } }
    }
}

struct Judge { db: &'static Db, gs: Vec<G>, scored: usize, kill: Vec<usize>, mc: Mc, checks: u64 }
impl Judge {
    fn ok(&mut self, p: &P, root: u32, g: usize) -> bool { let n = self.gs[g].runs.len(); let mut all = true; for j in 0..n { let c = self.gs[g].runs[j]; let s = self.mc.start(root, c); if !matches!(self.mc.run(p, self.db, &[], 0, s), Out::Done(V::U)) { all = false; break } } all == self.gs[g].want }
    /// average running cost over the scored transactions
    fn price(&mut self, p: &P, root: u32) -> Option<f64> { let mut z = 0.0; for g in 0..self.scored { for j in 0..self.gs[g].runs.len() { let c = self.gs[g].runs[j]; let s = self.mc.start(root, c); if !matches!(self.mc.run(p, self.db, &[], 0, s), Out::Done(V::U)) { return None } z += self.mc.cost() } } Some(z / self.scored as f64) }
    fn right(&mut self, p: &P, root: u32) -> bool { self.checks += 1;
        for i in 0..self.kill.len() { let g = self.kill[i]; if !self.ok(p, root, g) { if i > 8 { self.kill.swap(i, i / 2) } return false } }
        for g in 0..self.gs.len() { if !self.ok(p, root, g) { self.kill.insert(0, g); return false } } true }
}
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
fn compile(t: &T) -> (P, u32) { let mut p = P::default(); let r = add(&mut p, t); (p, r) }

struct Find { t: T, b: u32, rt: f64, sm: f64, how: String }
struct Opt { w: i32, each: f64, min: i32, max: i32, guard: bool, /** finds must be cheaper than this (5.5 a bit + running cost) */ lim: f64, same: u32, end: f64 }
struct Panel { yes: Vec<usize>, no: Vec<usize>, last: usize }
#[derive(Default)] struct Count { breaks: u64, pairs: u64, dead: u64, late: u64, terms: u64 }
/// bits before the first bytestring or Data constant, or all of them when there's none: two programs of one size can differ in what they waste there
fn before(t: &T, a: u32) -> (u32, bool) { match t { T::K(i) if KT.read().unwrap()[*i as usize].1.is_some() => (a, true), T::L(_, b) => before(b, a + 4), T::A(f, x) => { let r = before(f, a + 4); if r.1 { r } else { before(x, r.0) } }
    T::C(s, b) => { let mut r = before(s, a + 4); for x in b { if r.1 { return r } r = before(x, r.0 + 1) } if r.1 { r } else { (r.0 + 1, false) } } T::S(_, b) => { let mut r = (a + 12, false); for x in b { r = before(x, r.0 + 1); if r.1 { return r } } (r.0 + 1, false) } _ => (bits(t, a), false) } }

/// the machines stopped at a place, and which of the samples pass there; None when one goes wrong without passing (nothing there can mend it)
fn stops(j: &Judge, p: &P, root: u32, old: Option<u32>, ss: &[usize]) -> Option<(Vec<Smp>, Vec<usize>)> {
    let mut sm = vec![]; let mut hit = vec![];
    for &g in ss { let want = j.gs[g].want; if j.gs[g].runs.len() > 1 && !want { continue } let mut mc = Mc::new(); mc.lim = 3000; let mut st = mc.start(root, j.gs[g].runs[0]); let mut visit = 0;
        loop { match mc.run(p, j.db, &[NONE], 0, st) { Out::Hole(_, en, k) => { sm.push(Smp { mc: mc.clone(), en, k, want, first: visit == 0 }); visit += 1; let Some(o) = old else { break }; if visit == 3 { break } st = S::Ev(o, en, k) } o => { if visit == 0 && matches!(o, Out::Done(V::U)) != want { return None } break } } }
        if visit > 0 { hit.push(g) } }
    if sm.is_empty() { None } else { Some((sm, hit)) }
}
fn atoms_for(sc: &[u8], pieces: Vec<(T, bool)>) -> Vec<(i32, T, bool)> {
    let mut a: Vec<(i32, T, bool)> = vec![(4, T::E, false)]; for &v in sc { a.push((6, T::V(v), false)) } for (u, l) in pieces { a.push((6, u, l)) }
    for i in 0..34u8 { if ![13, 23, 24, 29, 30, 31, 32, 33, 11, 12, 20, 3].contains(&i) { a.push((8, T::B(i), false)) } } for x in [T::U, T::Bo(true), T::Bo(false), T::I(0), T::I(1)] { a.push((8, x, false)) } a
}
fn table<'a>(p: P, db: &'a Db, sm: Vec<Smp>, budget: i32, free: i32) -> Tab<'a> { let n = sm.len(); let mut t = Tab { p, db, s: sm, e: vec![], v: vec![], st: vec![0; 4], seen: HashMap::new(), buf: vec![V::Err; n], ck: vec![], budget, made: 0, has: false, free }; for s in &mut t.s { s.mc.lim = 1500 } t }
type Had = HashMap<(u32, u32, i64), u32>;
/// a right, cheap enough program, written down; None when it isn't one
fn accept(j: &mut Judge, new: T, lim: f64, same: u32, had: &mut Had, how: &str) -> Option<Find> {
    let (c, r) = compile(&new); let rt = j.price(&c, r)?; let b = bits(&new, 24); let sm = 5.5 * b as f64 + rt; if sm >= lim - 0.005 { return None } let key = (b, before(&new, 24).0, (rt * 100.0) as i64); if had.get(&key).map_or(0, |x| *x) >= same { return None } if !j.right(&c, r) { return None }
    *had.entry(key).or_insert(0) += 1; Some(Find { t: new, b, rt, sm, how: how.to_string() })
}

/// one break, one mend: the search of the first version
fn mend(j: &mut Judge, p0: &T, pn: &Panel, o: &Opt, part: (usize, usize), n: &mut Count) -> Vec<Find> {
    let mut out = vec![]; let mut had = Had::new(); let (c, r) = compile(p0); let Some(rt0) = j.price(&c, r) else { return out }; let db = j.db;
    let mut bs = breaks(p0, o.min); bs.retain(|b| b.saved <= o.max); bs.sort_by_key(|b| -b.saved);
    for (bi, b) in bs.iter().enumerate() { if bi % part.1 != part.0 { continue } if cpu() > o.end { break } let (c, r) = compile(&b.t); j.mc.lim = 3000;
        let by: Vec<usize> = if o.guard { if pn.yes.iter().any(|&g| !j.ok(&c, r, g)) { continue } vec![] } else { pn.yes.iter().copied().filter(|&g| !j.ok(&c, r, g)).collect() }; let bn: Vec<usize> = pn.no.iter().copied().filter(|&g| !j.ok(&c, r, g)).collect(); n.breaks += 1; j.mc.lim = 6000;
        // room for a mend: the limit less what the broken program costs to run. When it refuses a scored transaction that's unknown, and 60 less than before is allowed for
        let run = j.price(&c, r).unwrap_or(rt0 - 60.0).min(rt0); let room = ((o.lim - run) / 5.5) as i32 - bits(&b.t, 24) as i32 + 1;
        if by.is_empty() && bn.is_empty() { out.extend(accept(j, b.t.clone(), o.lim, o.same, &mut had, &format!("only broke: {}", b.what))); }
        let mut ss: Vec<usize> = vec![0, j.scored / 2]; ss.extend(by.iter().find(|&&g| g >= j.scored)); ss.push(pn.last); let step = (bn.len() / 5).max(1); ss.extend(bn.iter().step_by(step).take(5)); ss.dedup();
        for at in all_paths(&b.t) { if at.is_empty() || cpu() > o.end { continue } let old = t::at(&b.t, &at).clone(); if size(&old) > 200 { continue } n.pairs += 1;
            let sc = scope(&b.t, &at); let budget = size(&old) + room; if budget < 4 { continue } let mut p = P::default(); let oid = add(&mut p, &old); let root = add(&mut p, &put(&b.t, &at, T::H(0)));
            let Some((sm, hit)) = stops(j, &p, root, Some(oid), &ss) else { n.dead += 1; continue }; if !hit.iter().any(|g| by.contains(g) || bn.contains(g)) { n.dead += 1; continue }
            let mut fr: Vec<(T, bool)> = vec![]; let mut parts = b.lost.clone(); for r in all_paths(&old) { parts.push(t::at(&old, &r).clone()) }
            for (i, u) in parts.into_iter().enumerate() { if size(&u) > 12 && !matches!(u, T::B(_)) && !fr.iter().any(|f| f.0 == u) && fv(&u).iter().all(|s| sc.contains(s)) { fr.push((u, i < b.lost.len())) } }
            let atoms = atoms_for(&sc, fr); let mut tab = table(p, db, sm, budget, if by.is_empty() { 14 } else { 20 }); let end = (cpu() + o.each).min(o.end); let mut tried = 0;
            for w in 4..=o.w { let more = tab.level(w, &atoms, end); if !more { n.late += 1 }
                while tried < tab.e.len() { let id = tab.e[tried].id; let fb = tab.e[tried].b; tried += 1; if fb > budget { continue }
                    if !tab.s.iter_mut().all(|s| !s.first || matches!(resume(s, &tab.p, db, id), Out::Done(V::U)) == s.want) { continue }
                    let f = get(&tab.p, id, &[]); let how = format!("broke {}; mended {} -> {}", b.what, cut(&show(&old)), show(&f)); out.extend(accept(j, put(&b.t, &at, f), o.lim, o.same, &mut had, &how)); }
                if !more { break } }
            n.terms += tab.made; }
    }
    out
}

/// a name goes, and what it stood for is worked out again where it's used. The value wanted is known, so terms are only compared with it:
/// a table up to weight `o.w`, then every application and one-branch case of two entries
fn rederive(j: &mut Judge, p0: &T, pn: &Panel, o: &Opt, n: &mut Count) -> Vec<Find> {
    let mut out = vec![]; let mut had = Had::new(); let (c, r) = compile(p0); let Some(rt0) = j.price(&c, r) else { return out }; let sm0 = 5.5 * bits(p0, 24) as f64 + rt0; let whole = size(p0); let db = j.db; let ss = [0, j.scored / 2, pn.last];
    let mut seen = HashSet::new();
    for at in all_paths(p0) { let node = t::at(p0, &at).clone();
        for r in all_paths(&node) { if r.is_empty() { continue } let d = t::at(&node, &r).clone(); let inner = scope(&node, &r); if inner.is_empty() { continue } let cap: Vec<u8> = fv(&d).into_iter().filter(|s| inner.contains(s)).collect(); if cap.len() != 1 { continue }
            let c = cap[0]; let uses: Vec<Vec<usize>> = all_paths(&d).into_iter().filter(|q| *t::at(&d, q) == T::V(c)).collect(); if uses.len() != 1 { continue }
            let here = [at.clone(), r.clone(), uses[0].clone()].concat(); let place = [at.clone(), uses[0].clone()].concat(); let q = put(p0, &at, d.clone()); if !seen.insert((place.clone(), show(&q))) { continue }
            let budget = whole - size(&q) + 12 + ((o.lim - sm0 + 60.0) / 5.5) as i32; if budget < 12 || cpu() > o.end { continue } n.breaks += 1; n.pairs += 1;
            // what the name held, in the program as it was
            let mut p = P::default(); let root = add(&mut p, &put(p0, &here, T::H(0))); let var = add(&mut p, &T::V(c)); let Some((mut was, h0)) = stops(j, &p, root, Some(var), &ss) else { n.dead += 1; continue }; was.retain(|s| s.first);
            let mut want = vec![]; for s in &mut was { let e = s.en; if let Out::Done(v) = s.mc.run(&p, db, &[NONE], 0, S::Ev(var, e, 0)) { want.push((isfun(v), s.mc.sig(db, v))) } } if want.iter().any(|w| w.0) { n.dead += 1; continue } let want: Vec<u64> = want.into_iter().map(|w| w.1).collect();
            // the machines at the same place once the name is gone
            let mut p = P::default(); let root = add(&mut p, &put(&q, &place, T::H(0))); let Some((sm, h1)) = stops(j, &p, root, None, &ss) else { n.dead += 1; continue }; if h0 != h1 { n.dead += 1; continue } let sc = scope(&q, &place);
            let mut fr: Vec<(T, bool)> = vec![]; for x in all_paths(&node) { let u = t::at(&node, &x).clone(); if size(&u) > 12 && size(&u) < 90 && !matches!(u, T::B(_)) && !fr.iter().any(|f| f.0 == u) && fv(&u).iter().all(|s| sc.contains(s)) { fr.push((u, false)) } }
            let atoms = atoms_for(&sc, fr); let mut tab = table(p, db, sm, budget, 99); let end = (cpu() + o.each).min(o.end); for w in 4..=o.w { if !tab.level(w, &atoms, end) { n.late += 1; break } }
            let k = tab.s.len(); let mut hits: Vec<(i32, Op)> = vec![]; let end2 = (cpu() + o.each * 2.0).min(o.end); let m = tab.e.len();
            for e in 0..m { if (0..k).all(|i| { let v = tab.val(e, i); v != V::Err && tab.s[i].mc.sig(db, v) == want[i] }) { hits.push((tab.e[e].b, tab.p.o[tab.e[e].id as usize])) } }
            // two entries joined; the first sample turns nearly all of them away
            'top: for f in 0..m { if cpu() > end2 { n.late += 1; break } let (ff, fb) = (tab.e[f].fun, tab.e[f].b); let s0 = tab.val(f, 0); let pk = if matches!(s0, V::Unk(_)) { None } else { tab.s[0].mc.pick(db, s0, 1) }; if !ff && pk.is_none() { continue }
                for x in 0..m { let xb = tab.e[x].b; if fb + xb + 4 > budget { continue } n.terms += 1;
                    for case in [false, true] { if case && (pk.is_none() || fb + xb + 6 > budget) || !case && !ff { continue }
                        let good = (0..k).all(|i| { let (a, b) = (tab.val(f, i), tab.val(x, i)); if a == V::Err || b == V::Err || matches!(a, V::Unk(_)) || matches!(b, V::Unk(_)) { return false } let ck = tab.s[i].mc.ck();
                            let v = if case { match tab.s[i].mc.pick(db, a, 1) { None => V::Err, Some((_, 0, _, _)) => b, Some((_, z, y1, y2)) => { let mc = &mut tab.s[i].mc; let fr = if z == 1 { mc.frame(Fr::A1(y1, 0)) } else { mc.frame(Fr::A2(y1, y2, 0)) }; tab.go(i, S::Ret(b, fr), 0) } } } else { let fr = tab.s[i].mc.frame(Fr::Fun(a, 0)); tab.go(i, S::Ret(b, fr), 0) };
                            let same = v != V::Err && !isfun(v) && tab.s[i].mc.sig(db, v) == want[i]; tab.s[i].mc.back(ck); same });
                        if good { if case { let st = tab.p.bl.len() as u32; let id = tab.e[x].id; tab.p.bl.push(id); hits.push((fb + xb + 6, Op::Case(tab.e[f].id, st, 1))) } else { hits.push((fb + xb + 4, Op::App(tab.e[f].id, tab.e[x].id))) } if hits.len() > 4000 { break 'top } } } } }
            hits.sort_by_key(|h| h.0); hits.truncate(400);
            for (_, op) in hits { tab.p.o.push(op); let id = tab.p.o.len() as u32 - 1; let f = get(&tab.p, id, &[]); let how = format!("without the name v{c} of {}, worked out as {}", cut(&show(&node)), show(&f)); out.extend(accept(j, put(&q, &place, f), o.lim, o.same, &mut had, &how)); }
            n.terms += tab.made; }
    }
    out
}

fn main() { std::thread::Builder::new().stack_size(1 << 28).spawn(run).unwrap().join().unwrap() }
fn run() {
    let a: Vec<String> = std::env::args().collect(); let has = |s: &str| a.iter().any(|x| x == s); let opt = |s: &str, d: f64| a.iter().position(|x| x == s).map_or(d, |i| a[i + 1].parse().unwrap());
    let mut db = Db::default(); let gs = db.load(&a[1]); let scored = db.scored; db.hashes(); let src = std::fs::read_to_string(&a[2]).unwrap(); load_constants(&src, &mut db);
    let db: &'static Db = Box::leak(Box::new(db)); let p0 = unique(&read(src.lines().next().unwrap()), &mut vec![], &mut 0);
    let mut j = Judge { db, gs, scored, kill: vec![], mc: Mc::new(), checks: 0 };
    let (c, r) = compile(&p0); let rt0 = j.price(&c, r).expect("the start refuses a scored transaction"); let ok0 = j.right(&c, r); let b0 = bits(&p0, 24); let sm0 = 5.5 * b0 as f64 + rt0;
    println!("start {:.2} {b0} bits ({} before the constant), smooth {sm0:.2}, {}", award(b0, rt0), before(&p0, 24).0, if ok0 { "right" } else { "WRONG somewhere" });
    let all: Vec<usize> = (0..j.gs.len()).filter(|&g| j.gs[g].want).collect(); let no: Vec<usize> = (0..j.gs.len()).filter(|&g| !j.gs[g].want).collect();
    let pn = Panel { yes: all.iter().take(3).copied().chain(all.iter().skip(3).step_by((all.len() / 20).max(1)).copied()).collect(), no: no.iter().step_by((no.len() / opt("--panel", 200.) as usize).max(1)).copied().collect(), last: all[all.len() - 1] };
    let (secs, slack, mid, share) = (opt("--secs", 280.), opt("--slack", 0.), opt("--mid", 130.), opt("--first", 0.4)); let mut n = Count::default(); let mut v: Vec<Find> = vec![];
    // step one: right programs up to `mid` dearer
    v.extend(rederive(&mut j, &p0, &pn, &Opt { w: opt("--wr", 17.) as i32, each: opt("--eachr", 1.), min: 0, max: 999, guard: false, lim: sm0 + mid, same: 2, end: secs * share }, &mut n));
    println!("names worked out again: {} right programs, {:.0} s; {} names, {} ruled out, {} cut short, {} terms", v.len(), cpu(), n.breaks, n.dead, n.late, n.terms); if has("-v") { for f in &v { println!("    {:.2} {} bits, smooth {:.2}: {}", award(f.b, f.rt), f.b, f.sm, f.how) } }
    let mut m1 = Count::default(); if !has("--only-names") { v.extend(mend(&mut j, &p0, &pn, &Opt { w: opt("--w1", 16.) as i32, each: 0.1, min: opt("--min", 1.) as i32, max: 200, guard: false, lim: sm0 + mid, same: 2, end: secs * (share + 0.15) }, (0, 1), &mut m1)); }
    v.sort_by(|a, b| a.sm.total_cmp(&b.sm)); let mut had: HashSet<String> = HashSet::new(); had.insert(show(&norm(&p0, &mut vec![]))); v.retain(|f| had.insert(show(&norm(&f.t, &mut vec![]))));
    println!("one mend: {} breaks, {} pairs, {} cut short; {} right programs in all, {:.0} s", m1.breaks, m1.pairs, m1.late, v.len(), cpu());
    // step two, from each of them, cheapest first: dropped checks deep, then every break while there's time
    let mut best = 1e9; let mut got = Had::new(); let mut done = [0; 2]; let mut n2 = Count::default(); let total = v.len();
    let mut say = |f: &Find, first: &str, best: &mut f64| { let key = (f.b, before(&f.t, 24).0, (f.rt * 100.0) as i64); let e = got.entry(key).or_insert(0); *e += 1; if *e > 2 { return } let aw = award(f.b, f.rt); let w = if aw < *best - 0.005 { *best = aw; "BEST" } else { "find" }; println!("  {w} {aw:.2} {} bits ({} before the constant), smooth {:.2}, {:.0} s: {}\n    first: {first}\n    then: {}", f.b, key.1, f.sm, cpu(), show(&norm(&f.t, &mut vec![])), f.how) };
    for f in &v { if f.sm < sm0 + slack { say(f, "(one step)", &mut best) } }
    let deep0 = mend(&mut j, &p0, &pn, &Opt { w: opt("--wg", 33.) as i32, each: 0.8, min: 4, max: 250, guard: true, lim: sm0 + slack, same: 2, end: cpu() + secs * 0.2 }, (0, 1), &mut n2); for g in &deep0 { say(g, "(one step)", &mut best) }
    println!("dropped checks from the start: {} breaks, {} pairs, {} cut short, {:.0} s", n2.breaks, n2.pairs, n2.late, cpu());
    for deep in [true, false] { if !deep && has("--guard") { break } for f in &v { if cpu() > secs { break } done[!deep as usize] += 1; let t = unique(&norm(&f.t, &mut vec![]), &mut vec![], &mut 0);
        let r = mend(&mut j, &t, &pn, &Opt { w: opt(if deep { "--w2" } else { "--w3" }, if deep { 24. } else { 14. }) as i32, each: opt("--each", 0.1), min: 4, max: 200, guard: deep, lim: sm0 + slack, same: 1, end: secs }, (0, 1), &mut n2); for g in &r { say(g, &f.how, &mut best) } } }
    println!("end: second step from {} (dropped checks) and {} (every break) of {total} programs, {} breaks, {} pairs, {} ruled out by angelic runs, {} cut short, {} terms, {} whole checks, {:.0} s; start {:.2}, best {}", done[0], done[1], n2.breaks, n2.pairs, n2.dead, n2.late, n2.terms, j.checks, cpu(), award(b0, rt0), if best < 1e8 { format!("{best:.2}") } else { "nothing".into() });
}
fn load_constants(src: &str, db: &mut Db) {
    let hx = |x: &str| -> Vec<u8> { (0..x.len() / 2).map(|i| u8::from_str_radix(&x[2 * i..2 * i + 2], 16).unwrap()).collect() }; let mut w = src.split_whitespace(); let mut o: Vec<(String, Option<u32>, V)> = vec![];
    while let Some(k) = w.next() { let e = match k { "kn" => ("kn x".to_string(), None, V::L(0, 0)), "ky" => { let x = w.next().unwrap(); let y = hx(&x[1..]); (format!("ky {x}"), Some(y.len() as u32), V::By(db.bytes(y))) } "kd" => { let x = w.next().unwrap(); let y = hx(x); let i = db.cbor(&y, &mut 0); (format!("kd {x}"), Some(y.len() as u32), V::D(i)) } _ => continue }; if !o.iter().any(|z| z.0 == e.0) { o.push(e) } }
    *KT.write().unwrap() = o; let n = db.by.len(); db.sha.resize(n, NONE);
}
