//! Whole restructuring moves, made for every place in a program. Nothing here knows a particular program: helpers, tails and kinds are worked out from the term and from traces.
use crate::term::{*, N::*, K as Kc}; use crate::moves; use std::collections::HashMap;
/// a quick hasher for addresses
#[derive(Default, Clone)] pub struct Fh(u64); impl std::hash::Hasher for Fh { fn finish(&self) -> u64 { self.0 ^ self.0 >> 32 } fn write(&mut self, b: &[u8]) { for c in b { self.write_u64(*c as u64) } } fn write_u8(&mut self, x: u8) { self.write_u64(x as u64) } fn write_usize(&mut self, x: usize) { self.write_u64(x as u64) } fn write_u64(&mut self, x: u64) { self.0 = (self.0.rotate_left(20) ^ x).wrapping_mul(0x9E3779B97F4A7C15) } }
pub type Fast = std::hash::BuildHasherDefault<Fh>;
/// kinds: 1 Data, 2 list, 3 map, 4 constr pair, 5 map entry, 6 int, 7 bool, 8 bytes, 9 unit, 12 function
#[derive(Default)] pub struct Cx { pub k: HashMap<u32, u8>, pub cont: HashMap<u32, (usize, usize, usize)>, pub open: Option<u32>, pub stop: std::cell::RefCell<Option<T>>, pub nosink: std::cell::Cell<bool>, pub same: Vec<(u32, u32)>, memo: std::cell::RefCell<HashMap<(usize, bool, bool), (T, T), Fast>>, fill: std::cell::Cell<bool> }
impl Cx { /// the parts of the program itself are tidied once and looked up from then on
    pub fn learn(&self, root: &T) { self.fill.set(true); for s in [false, true] { self.nosink.set(s); let _ = norm(root, self); } self.nosink.set(false); self.fill.set(false) } }
#[derive(Clone)] pub struct Cn { pub i: u32, pub p: usize, pub leaf: bool, pub sc: Vec<u32> }
fn has(t: &T, a: &T) -> bool { let mut n = false; moves::each(t, &mut |u| n |= eq(u, a)); n }
pub fn spine(t: &T) -> (T, Vec<T>) { let mut a = vec![]; let mut h = t.clone(); while let A(f, x) = &h.clone().n { a.push(x.clone()); h = f.clone() } a.reverse(); (h, a) }
fn strip(t: &T, n: usize) -> (Vec<u32>, T) { let mut ns = vec![]; let mut t = t.clone(); while ns.len() < n { let L(x, b) = &t.clone().n else { break }; ns.push(*x); t = b.clone() } (ns, t) }
fn is_open(t: &T) -> bool { let (ns, b) = strip(t, 2); if ns.len() < 2 { return false }
    // (anneal) the opener that drops by the tag is one too
    if let C(s, bs) = &b.n { if let (C(u, d), 1) = (&s.n, bs.len()) { if let A(f, x) = &u.n { if d.len() == 1 && matches!(d[0].n, B(DROP)) && matches!(f.n, B(UNC)) && matches!(x.n, V(y) if y == ns[1]) && matches!(bs[0].n, V(y) if y == ns[0]) { return true } } } } if let C(s, bs) = &b.n { let (h, a) = spine(s); if !matches!(h.n, B(UNC)) || a.len() != 1 || !matches!(a[0].n, V(x) if x == ns[1]) || bs.len() != 1 { return false } let (ms, c) = strip(&bs[0], 2); if ms.len() < 2 { return false } if let C(s, bs) = &c.n { return matches!(s.n, V(x) if x == ms[1]) && bs.len() == 1 && matches!(bs[0].n, V(x) if x == ns[0]) } } false }
impl Cx {
    pub fn new(root: &T, k: HashMap<u32, u8>) -> Cx {
        let mut c = Cx { k, ..Default::default() }; let lets: Vec<(u32, T)> = crate::join::bindings(root).into_iter().filter(|b| matches!(b.2.n, L(..))).map(|b| (b.0, b.2)).collect();
        for (x, e) in lets { if is_open(&e) { c.open = Some(x) } let (ns, b) = strip(&e, 9); let mut o = vec![]; c.walk(&b, 0, 0, &mut vec![], &mut o); let lv: Vec<&Cn> = o.iter().filter(|n| n.leaf).collect();
            if lv.len() == 1 { if let V(k) = &at(&b, lv[0].i, &mut vec![]).n { if let Some(j) = ns.iter().position(|n| n == k) { if occurs(*k, &b) == 1 { c.cont.insert(x, (j, ns.len(), lv[0].p)); } } } } }
        c
    }
    pub fn ek(&self, t: &T) -> u8 {
        match &t.n { V(x) => *self.k.get(x).unwrap_or(&0), K(k) => match k { Kc::I(_) => 6, Kc::B(_) => 7, Kc::U => 9, Kc::Y(_) => 8, Kc::Nil => 2, _ => 1 }, B(_) | L(..) => 12,
            A(..) => { let (h, a) = spine(t); if let B(b) = h.n { if a.len() < AR[b as usize] as usize { return 12 } if a.len() > AR[b as usize] as usize { return 0 } return match b { 0 => if self.ek(&a[0]) == 3 { 5 } else { 1 }, 1 => self.ek(&a[0]), 7 => self.ek(&a[1]), 2 => 4, 3 | 17 | 30 => 2, 25 => 3, 4 | 8 | 26 | 27 => 6, 5 | 31 => 8, 6 | 32 | 10 | 11 | 12 | 20 | 21 | 28 | 29 => 7, 13..=16 => 1, _ => 0 } } self.ekt(t) }
            C(..) => self.ekt(t), _ => 0 }
    }
    fn ekt(&self, t: &T) -> u8 { let mut o = vec![]; self.walk(t, 0, 0, &mut vec![], &mut o); for n in o.iter().filter(|n| n.leaf) { if n.i == 0 { return 0 }
        // (clean) a builtin that takes what a case hands it, as in (case PAIR #dropList): lab/c3/moves calls that unknown, so such a list can't be hoisted
        if n.p > 0 { let u = at(t, n.i, &mut vec![]); let (h, a) = spine(&u); if let B(b) = h.n { if a.len() + n.p == AR[b as usize] as usize { match b { 0 => return 1, 24 if a.is_empty() => return 1, 1 | 7 => return 2, _ => {} } } } return 0 } let k = self.ek(&at(t, n.i, &mut vec![])); if k > 0 { return k } } 0 }
    pub fn binds(&self, s: &T, i: usize) -> Option<usize> { if let S(j, es) = &s.n { return if *j as usize == i { Some(es.len()) } else { Some(0) } } match self.ek(s) { 2 | 3 => Some(if i == 0 { 2 } else { 0 }), 4 | 5 => Some(2), 6 | 7 | 9 => Some(0), _ => None } }
    /// every node on the tail chain of t, with the number of arguments waiting there
    pub fn walk(&self, t: &T, p: usize, i: u32, sc: &mut Vec<u32>, o: &mut Vec<Cn>) {
        if is_err(t) { return } let me = o.len(); o.push(Cn { i, p, leaf: false, sc: sc.clone() });
        if let Some(a) = &*self.stop.borrow() { let own = match &t.n { C(s, _) => has(s, a), A(f, x) => { let (h, r) = spine(t); match &h.n { L(..) | C(..) => has(x, a), V(y) => match self.cont.get(y) { Some(&(k, _, _)) => r.iter().enumerate().any(|(j, u)| j != k && has(u, a)), None => false }, _ => false } } _ => false }; if own { o[me].leaf = true; return } }
        match &t.n {
            L(x, b) if p > 0 => { sc.push(*x); self.walk(b, p - 1, i + 1, sc, o); sc.pop(); return }
            C(s, bs) => { if (0..bs.len()).all(|j| self.binds(s, j).is_some()) { let mut k = i + 1 + s.sz; for (j, b) in bs.iter().enumerate() { self.walk(b, p + self.binds(s, j).unwrap(), k, sc, o); k += b.sz } return } }
            A(f, _) => { let (h, a) = spine(t); if matches!(h.n, L(..) | C(..)) { return self.walk(f, p + 1, i + 1, sc, o) }
                if let V(x) = &h.n { if let Some(&(k, m, q)) = self.cont.get(x) { let n = a.len(); if n > k && n + p >= m { // offset of argument k: n apps, head, then arguments in order
                    let j = i + n as u32 + 1 + a[..k].iter().map(|x| x.sz).sum::<u32>(); return self.walk(&a[k], n + p - m + q, j, sc, o) } } } }
            _ => {}
        }
        o[me].leaf = true;
    }
    pub fn leaves(&self, t: &T, p: usize) -> Vec<Cn> { let mut o = vec![]; self.walk(t, p, 0, &mut vec![], &mut o); o.retain(|n| n.leaf); o }
    /// t applied to the variable y, carried into every branch as far as it goes
    pub fn ap(&self, t: &T, y: &T) -> T {
        match &t.n { L(x, b) => return sub(b, *x, y), C(s, bs) => { let mut o = vec![]; for (j, b) in bs.iter().enumerate() { if is_err(b) { o.push(b.clone()); continue } let Some(n) = self.binds(s, j) else { return app(t.clone(), y.clone()) }; let (ns, c) = strip(b, n); if ns.len() < n || !matches!(c.n, L(..) | C(..)) { return app(t.clone(), y.clone()) } let r = self.ap(&c, y); if matches!(&r.n, A(_, z) if eq(z, y)) { return app(t.clone(), y.clone()) } o.push(lams(&ns, r)) } return case(s.clone(), o) } _ => {} }
        app(t.clone(), y.clone())
    }
    /// the places where a has to arrive: tails, or earlier where a is used before the tail
    pub fn arrive(&self, t: &T, a: &T) -> Vec<Cn> { *self.stop.borrow_mut() = Some(a.clone()); let l = self.leaves(t, 0); *self.stop.borrow_mut() = None; l }
    /// E -> E' where E' takes the value of a as one more argument at every tail; leaf j may be replaced by `alt`
    pub fn wait(&self, e: &T, a: &T, alt: Option<(usize, T)>, fold: bool) -> Option<T> {
        // the parameter keeps no name of its own

        let ls = self.arrive(e, a); if ls.is_empty() || ls[0].i == 0 { return None } let mut r = e.clone();
        for (j, l) in ls.iter().enumerate().rev() {
            if let Some((k, q)) = &alt { if *k == j { r = put(&r, l.i, q); continue } }
            let t = at(e, l.i, &mut vec![]); let x = fresh(match &a.n { V(y) => *y, _ => 0 }); let w = |t: &T| moves::repl(t, &mut |u| if eq(u, a) { Some(v(x)) } else { None });
            let n = if l.p == 0 { let b = w(&t); let mut n = lam(x, b.clone()); if fold { if let Some(q) = self.fold_open(&b, x) { n = q } } n } else { let ys: Vec<u32> = (0..l.p).map(|_| fresh(0)).collect(); { let mut b = w(&t); for y in &ys { b = self.ap(&b, &v(*y)) } let mut n = lam(x, b.clone()); if fold { if let Some(q) = self.fold_open(&b, x) { n = q } } lams(&ys, n) } };
            r = put(&r, l.i, &n) }
        Some(r)
    }
    /// \x. T with x read only as "first field of x"  ->  open (\s _. T[s])
    fn fold_open(&self, t: &T, x: u32) -> Option<T> { let o = self.open?; if occurs(x, t) != 1 { return None } let s = fresh(base("s")); let mut n = 0; let u = moves::repl(t, &mut |u| if self.first_of(u).map_or(false, |z| matches!(z.n, V(y) if y == x)) { n += 1; Some(v(s)) } else { None }); if n == 1 { Some(app(v(o), lams(&[s, fresh(0)], u))) } else { None } }
    /// Some(z) if t computes the first field of the record z
    fn first_of(&self, t: &T) -> Option<T> {
        if let C(s, bs) = &t.n { let (h, a) = spine(s); if matches!(h.n, B(UNC)) && a.len() == 1 && bs.len() == 1 { let (ns, b) = strip(&bs[0], 2); if (ns.len() == 1 && matches!(b.n, B(HEAD))) || (ns.len() == 2 && matches!(&b.n, A(f, y) if matches!(f.n, B(HEAD)) && matches!(y.n, V(z) if z == ns[1]))) { return Some(a[0].clone()) } } }
        if let A(..) = &t.n { let (h, a) = spine(t); if matches!(h.n, V(o) if Some(o) == self.open) && a.len() == 2 { let (ns, b) = strip(&a[0], 2); if ns.len() == 2 && matches!(b.n, V(z) if z == ns[0]) { return Some(a[1].clone()) } } } None
    }
}
/// shrink-only clean-up: beta, eta, dead error branches, parameters that can simply wait, cases sunk into the head of what they feed
pub fn norm(t: &T, cx: &Cx) -> T { let mut t = t.clone(); for _ in 0..6 { let u = nm(&t, cx, true); if std::rc::Rc::ptr_eq(&u, &t) { break } t = u } t }
fn value(t: &T) -> bool { matches!(t.n, V(_) | L(..) | B(_) | K(_)) || { let (h, a) = spine(t); matches!(h.n, B(b) if a.len() < AR[b as usize] as usize) && a.iter().all(value) } }
/// `w`: may a parameter be made to wait? Off inside that rule's own clean-up, or a helper's continuation (open with both arguments) qualifies again for ever
fn nm(t: &T, cx: &Cx, w: bool) -> T {
    if t.sz < 2 { return t.clone() } let key = (std::rc::Rc::as_ptr(t) as usize, w, cx.nosink.get()); if let Some(r) = cx.memo.borrow().get(&key) { return r.1.clone() }
    let r = nm_(t, cx, w); if cx.fill.get() { cx.memo.borrow_mut().insert(key, (t.clone(), r.clone())); } r
}
fn nm_(t: &T, cx: &Cx, w: bool) -> T {
    let t = map(t, &mut |k| nm(k, cx, w));
    match &t.n {
        A(f, e) => { if let L(x, b) = &f.n { let n = occurs(*x, b); if (n == 0 && value(e)) || n == 1 || matches!(e.n, V(_)) { return sub(b, *x, e) } } if matches!(f.n, C(..)) && matches!(e.n, V(_)) { let r = cx.ap(f, e); if !matches!(r.n, A(..)) { return r } } }
        L(x, b) => {
            if let A(f, a) = &b.n { if matches!(&a.n, V(y) if y == x) && occurs(*x, f) == 0 { return f.clone() } }
            if w && occurs(*x, b) > 0 && matches!(b.n, C(..) | A(..)) { if let Some(e) = cx.wait(b, &v(*x), None, false) { if occurs(*x, &e) == 0 { let e = nm(&nm(&e, cx, false), cx, false); if rbits(&e) < rbits(&t) { return e } } } }
        }
        C(s, bs) => {
            if bs.len() == 2 && is_err(&bs[1]) { return case(s.clone(), vec![bs[0].clone()]) }
            // folding takes the bound names out of the branches' reach, so the search also keeps the unfolded form
            if !cx.nosink.get() && bs.len() == 1 && cx.binds(s, 0) == Some(2) { let (ns, b) = strip(&bs[0], 2); let free_of = |u: &T| ns.iter().all(|x| occurs(*x, u) == 0);
                if ns.len() == 2 { match &b.n { C(q, cs) if cs.iter().all(|c| free_of(c)) && !matches!(q.n, V(_)) => return case(case(s.clone(), vec![lams(&ns, q.clone())]), cs.clone()),
                    A(f, a) if free_of(a) && matches!(spine(f).0.n, C(..)) => return app(case(s.clone(), vec![lams(&ns, f.clone())]), a.clone()), _ => {} } } }
        }
        _ => {}
    }
    t
}
fn class(k: u8) -> u8 { match k { 6 | 7 | 9 => 6, 2 | 3 => 2, x => x } }
fn ident() -> T { let x = fresh(0); lam(x, v(x)) }
/// things a tail may do with p waiting arguments
fn alts(cx: &Cx, p: usize, sc: &[u32], n: &T) -> Vec<T> {
    let ls: Vec<u32> = sc.iter().cloned().filter(|x| matches!(cx.k.get(x), Some(2 | 3))).collect(); let ends: Vec<u32> = sc.iter().cloned().filter(|x| matches!(cx.k.get(x), Some(2 | 3 | 6 | 7))).collect(); let mut o = vec![];
    match p {
        1 => { o.extend([bi(HEAD), bi(TAIL), ident()]); for x in &ends { o.push(lam(fresh(0), v(*x))) } for a in &ls { for b in &ls { if a != b { o.push(apps(bi(24), &[v(*a), v(*b)])) } } } let r = fresh(0); o.push(lam(r, case(v(r), vec![err(), n.clone()]))) }
        2 => { let a = fresh(0); o.push(lam(fresh(0), ident())); o.push(lams(&[a, fresh(0)], v(a))); o.push(bi(DROP)); o.push(bi(17)); o.push(lam(fresh(0), bi(TAIL))); for x in &ls { o.push(app(bi(24), v(*x))) } for x in &ends { o.push(lams(&[fresh(0), fresh(0)], v(*x))) } }
        3 => { o.push(bi(24)); o.push(bi(23)); for x in &ends { o.push(lams(&[fresh(0), fresh(0), fresh(0)], v(*x))) } let a = fresh(0); o.push(lams(&[a, fresh(0), fresh(0)], v(a))); o.push(lam(fresh(0), bi(DROP))) }
        _ => {}
    } o
}
/// after a binder has lost its last use: use it somewhere of the same kind, let it wait and be eaten by a tail, or check it outright
pub fn reuse(root: &T, cx: &Cx, y: u32, em: &mut dyn FnMut(T, &'static str)) {
    let mut yi = None; for i in 0..root.sz { let mut sc = vec![]; let t = at(root, i, &mut sc); if let L(x, b) = &t.n { if *x == y { yi = Some((i, b.clone())); } }
        if sc.contains(&y) && t.sz <= 3 && matches!(t.n, V(_) | K(_)) { let (a, b) = (class(cx.ek(&t)), class(*cx.k.get(&y).unwrap_or(&0))); if a == b || a == 0 || b == 0 { em(put(root, i, &v(y)), "reuse") } } }
    let Some((i, b)) = yi else { return };
    if let Some(e) = cx.wait(&b, &v(y), None, false) { let u = put(root, i, &e); let mut o = vec![]; cx.walk(&u, 1, 0, &mut vec![], &mut o); for n in &o { if n.i < i || n.i > i + e.sz || n.p == 0 { continue } let t = at(&u, n.i, &mut vec![]); if t.sz > 14 { continue } for a in alts(cx, n.p, &n.sc, &t) { em(put(&u, n.i, &a), "eat") } } }
    let mut o = vec![]; cx.walk(root, 1, 0, &mut vec![], &mut o); let k = class(*cx.k.get(&y).unwrap_or(&0)); for n in &o { if n.sc.contains(&y) { let t = at(root, n.i, &mut vec![]); if k == 6 { em(put(root, n.i, &case(v(y), vec![t.clone()])), "guard") } if k == 2 { em(put(root, n.i, &case(v(y), vec![err(), t.clone()])), "guard") } } }
}
pub fn neighbours(root: &T, cx: &Cx, r: &mut moves::Rng, em: &mut dyn FnMut(T, &'static str)) {
    let mut chain = vec![]; cx.walk(root, 1, 0, &mut vec![], &mut chain);
    // tails and checks
    for n in &chain { let t = at(root, n.i, &mut vec![]); if n.i == 0 { continue }
        if t.sz <= 14 { for a in alts(cx, n.p, &n.sc, &t) { em(put(root, n.i, &a), "tail") } }
        if n.p == 0 && n.leaf { for x in &n.sc { em(put(root, n.i, &v(*x)), "end") } em(put(root, n.i, &mk(K(Kc::B(true)))), "end"); for x in &n.sc { if class(*cx.k.get(x).unwrap_or(&0)) == 6 { em(put(root, n.i, &case(v(*x), vec![mk(K(Kc::U))])), "end") } } }
        for x in &n.sc { match class(*cx.k.get(x).unwrap_or(&0)) { 6 => em(put(root, n.i, &case(v(*x), vec![t.clone()])), "guard"), 2 => em(put(root, n.i, &case(v(*x), vec![err(), t.clone()])), "guard"), _ => {} } } }
    // the same inside every value that is about to be checked or taken apart: its ends are tails too
    for i in 1..root.sz { let mut sc = vec![]; let t = at(root, i, &mut sc); let C(s, bs) = &t.n else { continue };
        // a loop's miss, [s s] with no other branch, may give something instead of failing
        if bs.len() == 1 && matches!(&bs[0].n, A(f, x) if matches!((&f.n, &x.n), (V(p), V(q)) if p == q)) { let mut o = vec![mk(K(Kc::U)), mk(K(Kc::B(true))), mk(K(Kc::B(false))), bi(HEAD), bi(TAIL), ident()]; o.extend(sc.iter().filter(|x| matches!(cx.k.get(x), Some(2 | 3 | 6 | 7))).rev().take(6).map(|x| v(*x))); for z in o { em(put(root, i, &case(s.clone(), vec![bs[0].clone(), z])), "miss") } }
        if !matches!(s.n, C(..) | A(..)) { continue } let mut ch = vec![]; cx.walk(s, 0, 0, &mut vec![], &mut ch); for n in &ch { if n.i == 0 { continue } let q = at(s, n.i, &mut vec![]); if q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&n.sc); if n.p > 0 { for z in alts(cx, n.p, &s2, &q) { em(put(root, i + 1 + n.i, &z), "inner tail") } }
            if n.p == 0 && n.leaf { for x in &s2 { if matches!(cx.k.get(x), Some(2 | 3 | 6 | 7)) { em(put(root, i + 1 + n.i, &v(*x)), "inner end") } } } } }
    for i in 1..root.sz {
        let mut sc = vec![]; let t = at(root, i, &mut sc);
        // 3: swap for an equal value in scope
        if t.sz <= 40 && !matches!(t.n, B(_) | L(..) | E) { let k = class(cx.ek(&t)); for x in &sc { let kx = class(*cx.k.get(x).unwrap_or(&0)); if (k == kx || k == 0) && kx != 12 && kx != 0 { em(put(root, i, &v(*x)), "swap") } } if k == 6 { for c in [Kc::I(0), Kc::I(1), Kc::B(false), Kc::B(true), Kc::U] { em(put(root, i, &mk(K(c))), "swap") } } if k == 1 { em(put(root, i, &mk(K(Kc::D(vec![0xd8, 0x79, 0x80])))), "swap"); } }
        if t.sz <= 3 && class(cx.ek(&t)) == 6 && matches!(t.n, V(_) | K(_)) { for x in &sc { if class(*cx.k.get(x).unwrap_or(&0)) == 6 && !matches!(t.n, V(y) if y == *x) { em(put(root, i, &case(v(*x), vec![t.clone()])), "feed") } } }
        match &t.n {
            C(s, bs) => {
                if matches!(s.n, V(_)) && bs.len() == 1 { em(put(root, i, &bs[0]), "drop") } if bs.len() == 2 && is_err(&bs[0]) { em(put(root, i, &bs[1]), "drop") }
                // the case goes around an outer term, whole or with what is left of its value
                if bs.len() == 1 && cx.binds(s, 0) == Some(2) { let (ns, b) = strip(&bs[0], 2); let need = free(s); let mut rs: Vec<(Vec<u32>, T)> = vec![];
                    match ns.len() { 2 => rs.push((ns.clone(), b.clone())), 1 => { let y = fresh(0); rs.push((vec![ns[0], y], app(b.clone(), v(y)))) } _ => { let (x, y) = (fresh(base("a")), fresh(base("b"))); rs.push((vec![x, y], apps(b.clone(), &[v(x), v(y)]))); rs.push((vec![x, y], v(y))); rs.push((vec![x, y], v(x))) } }
                    let first = cx.first_of(&t);
                    // ancestors: walk from the root down to i, keep those whose scope holds what s needs
                    let mut anc = vec![]; let mut j = 0u32; let mut u = root.clone(); let mut s2: Vec<u32> = vec![]; loop { if j == i { break } if need.iter().all(|x| s2.contains(x)) && j > 0 { anc.push((j, u.clone())) } if let L(x, _) = &u.n { s2.push(*x) } let mut k = j + 1; let mut nx = None; for c in kids(&u) { if i < k + c.sz { nx = Some(c); break } k += c.sz } j = k; u = nx.unwrap(); }
                    for (j, u) in anc.iter().rev().take(14) { for (z, (ms, q)) in rs.iter().enumerate() { em(put(root, *j, &case(s.clone(), vec![lams(ms, put(u, i - j, q))])), if z == 0 { "hoist" } else { "hoistx" }) }
                        if let (Some(z), Some(o)) = (&first, cx.open) { if s2.contains(&o) { let f = fresh(base("s")); em(put(root, *j, &apps(v(o), &[lams(&[f, fresh(0)], put(u, i - j, &v(f))), z.clone()])), "hoist1") } } }
                    // and the reverse: down to the smallest part that uses it
                    if ns.len() == 2 { let mut u = b.clone(); let mut j = 0; let tot: u32 = ns.iter().map(|x| occurs(*x, &b)).sum(); loop { let mut k = j + 1; let mut nx = None; for c in kids(&u) { if tot > 0 && ns.iter().map(|x| occurs(*x, &c)).sum::<u32>() == tot { nx = Some(c); break } k += c.sz } match nx { Some(c) => { j = k; u = c; if j > 0 && !matches!(u.n, V(_)) { em(put(root, i, &put(&b, j, &case(s.clone(), vec![lams(&ns, u.clone())]))), "lower") } } None => break } } }
                    // two independent openings change places
                    let (x, y) = (*ns.get(0).unwrap_or(&fresh(0)), *ns.get(1).unwrap_or(&fresh(0))); if let C(s2, b2) = &b.n { if b2.len() == 1 && cx.binds(s2, 0) == Some(2) && ns.iter().all(|z| occurs(*z, s2) == 0) { let (ms, c) = strip(&b2[0], 2); let (p, q) = (*ms.get(0).unwrap_or(&fresh(0)), *ms.get(1).unwrap_or(&fresh(0))); let mut c = c; if ms.len() < 1 { c = app(c, v(p)) } if ms.len() < 2 { c = app(c, v(q)) } if ns.len() < 1 { c = app(c, v(x)) } if ns.len() < 2 { c = app(c, v(y)) } em(put(root, i, &case(s2.clone(), vec![lams(&[p, q], case(s.clone(), vec![lams(&[x, y], c)]))])), "nest") } }
                    // [E s] for case s (\_ E): an end that passed the rest on now takes the tail itself; one end may change in the same step
                    if ns.len() >= 1 && matches!(cx.ek(s), 2 | 3) { if let L(_, e) = &bs[0].n { if occurs(ns[0], e) == 0 { let mut ch = vec![]; cx.walk(e, 1, 0, &mut vec![], &mut ch); let idt = |q: &T| matches!(&q.n, L(a, b) if matches!(b.n, V(z) if z == *a));
                        let mut u = e.clone(); for l in ch.iter().rev() { let q = at(e, l.i, &mut vec![]); if l.p == 1 && idt(&q) { u = put(&u, l.i, &bi(TAIL)) } } em(put(root, i, &app(u, s.clone())), "unflip");
                        for l in &ch { let q = at(e, l.i, &mut vec![]); if l.p == 0 || l.i == 0 || q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&l.sc); for z in alts(cx, l.p, &s2, &q) { em(put(root, i, &app(put(e, l.i, &z), s.clone())), "unflip") } } } } }
                }
            }
            A(f, a) => {
                let (h, ar) = spine(&t); let fun = matches!(h.n, C(..) | L(..)) || matches!(h.n, V(x) if cx.cont.contains_key(&x));
                if fun && matches!(cx.ek(a), 2 | 3) { let mut u = f.clone(); let h = fresh(0); for l in cx.leaves(f, 1).iter().rev() { let q = at(f, l.i, &mut vec![]); if l.p == 1 { if matches!(q.n, B(TAIL)) { u = put(&u, l.i, &ident()) } if matches!(q.n, B(HEAD)) { u = put(&u, l.i, &lam(fresh(0), v(h))) } } } em(put(root, i, &case(a.clone(), vec![lam(h, u)])), "flip"); em(put(root, i, &case(a.clone(), vec![f.clone()])), "flip2");
                    let mut ch = vec![]; cx.walk(f, 1, 0, &mut vec![], &mut ch); for l in &ch { let q = at(f, l.i, &mut vec![]); if l.p == 0 || l.i == 0 || q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&l.sc); for z in alts(cx, l.p, &s2, &q) { em(put(root, i, &case(a.clone(), vec![lam(fresh(0), put(f, l.i, &z))])), "flip") } } }
                if fun { // push the argument into the tails
                    let ls = cx.leaves(f, 0); if !ls.is_empty() && ls[0].i > 0 && ls.iter().all(|l| l.p == 0) { let mut u = f.clone(); for l in ls.iter().rev() { let q = at(f, l.i, &mut vec![]); u = put(&u, l.i, &app(q, a.clone())) } em(put(root, i, &u), "push") } }
                if ar.len() >= 2 { if let A(g, b) = &f.n { let gf = matches!(spine(g).0.n, C(..) | L(..)) || matches!(spine(g).0.n, V(x) if cx.cont.contains_key(&x)); if gf { let ls = cx.leaves(g, 0); if !ls.is_empty() && ls[0].i > 0 && ls.iter().all(|l| l.p == 0) { let mut u = g.clone(); for l in ls.iter().rev() { let q = at(g, l.i, &mut vec![]); let (x, y) = (fresh(0), fresh(0)); u = put(&u, l.i, &lams(&[x, y], apps(q, &[v(y), v(x)]))) } em(put(root, i, &apps(u, &[a.clone(), b.clone()])), "order") } } } }
            }
            _ => {}
        }
        // 1: a value waits
        if matches!(t.n, C(..) | A(..)) { let ls = cx.leaves(&t, 0); if !ls.is_empty() && ls[0].i > 0 {
            let mut vals: Vec<T> = sc.iter().filter(|x| !matches!(cx.k.get(x), Some(12) | None)).map(|x| v(*x)).collect();
            for l in &ls { let q = at(&t, l.i, &mut vec![]); moves::each(&q, &mut |u| if u.sz > 1 && u.sz <= 12 && !matches!(u.n, L(..)) && free(u).iter().all(|x| sc.contains(x)) && !vals.iter().any(|w| eq(w, u)) && !value(u) { vals.push(u.clone()) }) }
            vals.push(lam(fresh(0), err()));
            for a in &vals { let ls = cx.arrive(&t, a); if ls.is_empty() || ls[0].i == 0 { continue } let used = ls.iter().any(|l| { let q = at(&t, l.i, &mut vec![]); let mut n = 0; moves::each(&q, &mut |u| n += eq(u, a) as u32); n > 0 });
                if used { if let Some(e) = cx.wait(&t, a, None, false) { em(put(root, i, &app(e, a.clone())), "wait") } if let Some(e) = cx.wait(&t, a, None, true) { em(put(root, i, &app(e, a.clone())), "wait") } }
                if !used && !matches!(&a.n, L(_, b) if is_err(b)) { continue }
                for (j, l) in ls.iter().enumerate() { let q = at(&t, l.i, &mut vec![]); if q.sz > 6 || l.p > 2 { continue } let mut s3 = sc.clone(); s3.extend(&l.sc); let als: Vec<T> = match l.p { 2 => vec![bi(24), bi(23)], 1 => alts(cx, 2, &s3, &q).into_iter().filter(|u| matches!(spine(u).0.n, B(_))).collect(), _ => alts(cx, 1, &s3, &q).into_iter().filter(|u| matches!(spine(u).0.n, B(24))).collect() };
                    for z in als { if let Some(e) = cx.wait(&t, a, Some((j, z)), true) { em(put(root, i, &app(e, a.clone())), "wait+eat") } } } } } }
        // 4: helper argument order, with every call
        if let Some((x, f, b)) = moves::un_let(&t) { let (ns, fb) = strip(&f, 4); for q in 0..ns.len().saturating_sub(1) { let mut ms = ns.clone(); ms.swap(q, q + 1); let m = q + 2;
            fn go(t: &T, x: u32, q: usize, m: usize) -> T { let (h, a) = spine(t); if matches!(h.n, V(y) if y == x) { let mut a: Vec<T> = a.iter().map(|u| go(u, x, q, m)).collect(); let mut ex = vec![]; while a.len() < m { let z = fresh(0); ex.push(z); a.push(v(z)) } a.swap(q, q + 1); return lams(&ex, apps(h, &a)) } map(t, &mut |k| go(k, x, q, m)) }
            em(put(root, i, &let_(x, lams(&ms, fb.clone()), go(&b, x, q, m))), "params") } }
        // small meaning-keeping rewrites (Y2's), with 5 and 6
        for u in moves::local(&t, r) { em(put(root, i, &u), "local") }
    }
    crate::join::joins(root, cx, em); crate::join::unparam(root, cx, em); crate::join::merge(root, cx, em); crate::join::endings(root, cx, em); crate::join::derive(root, em); crate::more::all(root, cx, em);
    for _ in 0..40 { if let Some(u) = moves::params(root, r) { em(u, "params2") } } for _ in 0..12 { if let Some(u) = moves::cse(root, r) { em(u, "name") } if let Some(u) = moves::outline(root, r) { em(u, "helper") } }
}

/// a random part of the neighbours: one group of moves, at a few places
pub fn sample(root: &T, cx: &Cx, r: &mut moves::Rng, em: &mut dyn FnMut(T, &'static str)) {
    let g = r.n(40); let w = 5; let lo = 1 + r.n((root.sz - 1) as usize) as u32; let hi = (lo + w).min(root.sz);
    match g { 0..=17 => gsome(root, cx, r, em, lo, hi, g < 5), 18 | 19 => crate::join::joins(root, cx, em), 20 => crate::join::unparam(root, cx, em), 21 => crate::join::merge(root, cx, em), 22 | 23 => crate::join::endings(root, cx, em), 24 => crate::join::derive(root, em), 25..=27 => { for _ in 0..12 { if let Some(u) = moves::params(root, r) { em(u, "params2") } } } _ => crate::more::part(root, cx, r, em, g - 28) }
}
fn gsome(root: &T, cx: &Cx, r: &mut moves::Rng, em: &mut dyn FnMut(T, &'static str), lo: u32, hi: u32, tails: bool) {
    if tails { let mut chain = vec![]; cx.walk(root, 1, 0, &mut vec![], &mut chain);
    // tails and checks
    for n in &chain { let t = at(root, n.i, &mut vec![]); if n.i == 0 { continue }
        if t.sz <= 14 { for a in alts(cx, n.p, &n.sc, &t) { em(put(root, n.i, &a), "tail") } }
        if n.p == 0 && n.leaf { for x in &n.sc { em(put(root, n.i, &v(*x)), "end") } em(put(root, n.i, &mk(K(Kc::B(true)))), "end"); for x in &n.sc { if class(*cx.k.get(x).unwrap_or(&0)) == 6 { em(put(root, n.i, &case(v(*x), vec![mk(K(Kc::U))])), "end") } } }
        for x in &n.sc { match class(*cx.k.get(x).unwrap_or(&0)) { 6 => em(put(root, n.i, &case(v(*x), vec![t.clone()])), "guard"), 2 => em(put(root, n.i, &case(v(*x), vec![err(), t.clone()])), "guard"), _ => {} } } }
    }
    // the same inside every value that is about to be checked or taken apart: its ends are tails too
    for i in lo..hi { let mut sc = vec![]; let t = at(root, i, &mut sc); let C(s, bs) = &t.n else { continue };
        // a loop's miss, [s s] with no other branch, may give something instead of failing
        if bs.len() == 1 && matches!(&bs[0].n, A(f, x) if matches!((&f.n, &x.n), (V(p), V(q)) if p == q)) { let mut o = vec![mk(K(Kc::U)), mk(K(Kc::B(true))), mk(K(Kc::B(false))), bi(HEAD), bi(TAIL), ident()]; o.extend(sc.iter().filter(|x| matches!(cx.k.get(x), Some(2 | 3 | 6 | 7))).rev().take(6).map(|x| v(*x))); for z in o { em(put(root, i, &case(s.clone(), vec![bs[0].clone(), z])), "miss") } }
        if !matches!(s.n, C(..) | A(..)) { continue } let mut ch = vec![]; cx.walk(s, 0, 0, &mut vec![], &mut ch); for n in &ch { if n.i == 0 { continue } let q = at(s, n.i, &mut vec![]); if q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&n.sc); if n.p > 0 { for z in alts(cx, n.p, &s2, &q) { em(put(root, i + 1 + n.i, &z), "inner tail") } }
            if n.p == 0 && n.leaf { for x in &s2 { if matches!(cx.k.get(x), Some(2 | 3 | 6 | 7)) { em(put(root, i + 1 + n.i, &v(*x)), "inner end") } } } } }
    for i in lo..hi {
        let mut sc = vec![]; let t = at(root, i, &mut sc);
        // 3: swap for an equal value in scope
        if t.sz <= 40 && !matches!(t.n, B(_) | L(..) | E) { let k = class(cx.ek(&t)); for x in &sc { let kx = class(*cx.k.get(x).unwrap_or(&0)); if (k == kx || k == 0) && kx != 12 && kx != 0 { em(put(root, i, &v(*x)), "swap") } } if k == 6 { for c in [Kc::I(0), Kc::I(1), Kc::B(false), Kc::B(true), Kc::U] { em(put(root, i, &mk(K(c))), "swap") } } if k == 1 { em(put(root, i, &mk(K(Kc::D(vec![0xd8, 0x79, 0x80])))), "swap"); } }
        if t.sz <= 3 && class(cx.ek(&t)) == 6 && matches!(t.n, V(_) | K(_)) { for x in &sc { if class(*cx.k.get(x).unwrap_or(&0)) == 6 && !matches!(t.n, V(y) if y == *x) { em(put(root, i, &case(v(*x), vec![t.clone()])), "feed") } } }
        match &t.n {
            C(s, bs) => {
                if matches!(s.n, V(_)) && bs.len() == 1 { em(put(root, i, &bs[0]), "drop") } if bs.len() == 2 && is_err(&bs[0]) { em(put(root, i, &bs[1]), "drop") }
                // the case goes around an outer term, whole or with what is left of its value
                if bs.len() == 1 && cx.binds(s, 0) == Some(2) { let (ns, b) = strip(&bs[0], 2); let need = free(s); let mut rs: Vec<(Vec<u32>, T)> = vec![];
                    match ns.len() { 2 => rs.push((ns.clone(), b.clone())), 1 => { let y = fresh(0); rs.push((vec![ns[0], y], app(b.clone(), v(y)))) } _ => { let (x, y) = (fresh(base("a")), fresh(base("b"))); rs.push((vec![x, y], apps(b.clone(), &[v(x), v(y)]))); rs.push((vec![x, y], v(y))); rs.push((vec![x, y], v(x))) } }
                    let first = cx.first_of(&t);
                    // ancestors: walk from the root down to i, keep those whose scope holds what s needs
                    let mut anc = vec![]; let mut j = 0u32; let mut u = root.clone(); let mut s2: Vec<u32> = vec![]; loop { if j == i { break } if need.iter().all(|x| s2.contains(x)) && j > 0 { anc.push((j, u.clone())) } if let L(x, _) = &u.n { s2.push(*x) } let mut k = j + 1; let mut nx = None; for c in kids(&u) { if i < k + c.sz { nx = Some(c); break } k += c.sz } j = k; u = nx.unwrap(); }
                    for (j, u) in anc.iter().rev().take(14) { for (z, (ms, q)) in rs.iter().enumerate() { em(put(root, *j, &case(s.clone(), vec![lams(ms, put(u, i - j, q))])), if z == 0 { "hoist" } else { "hoistx" }) }
                        if let (Some(z), Some(o)) = (&first, cx.open) { if s2.contains(&o) { let f = fresh(base("s")); em(put(root, *j, &apps(v(o), &[lams(&[f, fresh(0)], put(u, i - j, &v(f))), z.clone()])), "hoist1") } } }
                    // and the reverse: down to the smallest part that uses it
                    if ns.len() == 2 { let mut u = b.clone(); let mut j = 0; let tot: u32 = ns.iter().map(|x| occurs(*x, &b)).sum(); loop { let mut k = j + 1; let mut nx = None; for c in kids(&u) { if tot > 0 && ns.iter().map(|x| occurs(*x, &c)).sum::<u32>() == tot { nx = Some(c); break } k += c.sz } match nx { Some(c) => { j = k; u = c; if j > 0 && !matches!(u.n, V(_)) { em(put(root, i, &put(&b, j, &case(s.clone(), vec![lams(&ns, u.clone())]))), "lower") } } None => break } } }
                    // two independent openings change places
                    let (x, y) = (*ns.get(0).unwrap_or(&fresh(0)), *ns.get(1).unwrap_or(&fresh(0))); if let C(s2, b2) = &b.n { if b2.len() == 1 && cx.binds(s2, 0) == Some(2) && ns.iter().all(|z| occurs(*z, s2) == 0) { let (ms, c) = strip(&b2[0], 2); let (p, q) = (*ms.get(0).unwrap_or(&fresh(0)), *ms.get(1).unwrap_or(&fresh(0))); let mut c = c; if ms.len() < 1 { c = app(c, v(p)) } if ms.len() < 2 { c = app(c, v(q)) } if ns.len() < 1 { c = app(c, v(x)) } if ns.len() < 2 { c = app(c, v(y)) } em(put(root, i, &case(s2.clone(), vec![lams(&[p, q], case(s.clone(), vec![lams(&[x, y], c)]))])), "nest") } }
                    // [E s] for case s (\_ E): an end that passed the rest on now takes the tail itself; one end may change in the same step
                    if ns.len() >= 1 && matches!(cx.ek(s), 2 | 3) { if let L(_, e) = &bs[0].n { if occurs(ns[0], e) == 0 { let mut ch = vec![]; cx.walk(e, 1, 0, &mut vec![], &mut ch); let idt = |q: &T| matches!(&q.n, L(a, b) if matches!(b.n, V(z) if z == *a));
                        let mut u = e.clone(); for l in ch.iter().rev() { let q = at(e, l.i, &mut vec![]); if l.p == 1 && idt(&q) { u = put(&u, l.i, &bi(TAIL)) } } em(put(root, i, &app(u, s.clone())), "unflip");
                        for l in &ch { let q = at(e, l.i, &mut vec![]); if l.p == 0 || l.i == 0 || q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&l.sc); for z in alts(cx, l.p, &s2, &q) { em(put(root, i, &app(put(e, l.i, &z), s.clone())), "unflip") } } } } }
                }
            }
            A(f, a) => {
                let (h, ar) = spine(&t); let fun = matches!(h.n, C(..) | L(..)) || matches!(h.n, V(x) if cx.cont.contains_key(&x));
                if fun && matches!(cx.ek(a), 2 | 3) { let mut u = f.clone(); let h = fresh(0); for l in cx.leaves(f, 1).iter().rev() { let q = at(f, l.i, &mut vec![]); if l.p == 1 { if matches!(q.n, B(TAIL)) { u = put(&u, l.i, &ident()) } if matches!(q.n, B(HEAD)) { u = put(&u, l.i, &lam(fresh(0), v(h))) } } } em(put(root, i, &case(a.clone(), vec![lam(h, u)])), "flip"); em(put(root, i, &case(a.clone(), vec![f.clone()])), "flip2");
                    let mut ch = vec![]; cx.walk(f, 1, 0, &mut vec![], &mut ch); for l in &ch { let q = at(f, l.i, &mut vec![]); if l.p == 0 || l.i == 0 || q.sz > 14 { continue } let mut s2 = sc.clone(); s2.extend(&l.sc); for z in alts(cx, l.p, &s2, &q) { em(put(root, i, &case(a.clone(), vec![lam(fresh(0), put(f, l.i, &z))])), "flip") } } }
                if fun { // push the argument into the tails
                    let ls = cx.leaves(f, 0); if !ls.is_empty() && ls[0].i > 0 && ls.iter().all(|l| l.p == 0) { let mut u = f.clone(); for l in ls.iter().rev() { let q = at(f, l.i, &mut vec![]); u = put(&u, l.i, &app(q, a.clone())) } em(put(root, i, &u), "push") } }
                if ar.len() >= 2 { if let A(g, b) = &f.n { let gf = matches!(spine(g).0.n, C(..) | L(..)) || matches!(spine(g).0.n, V(x) if cx.cont.contains_key(&x)); if gf { let ls = cx.leaves(g, 0); if !ls.is_empty() && ls[0].i > 0 && ls.iter().all(|l| l.p == 0) { let mut u = g.clone(); for l in ls.iter().rev() { let q = at(g, l.i, &mut vec![]); let (x, y) = (fresh(0), fresh(0)); u = put(&u, l.i, &lams(&[x, y], apps(q, &[v(y), v(x)]))) } em(put(root, i, &apps(u, &[a.clone(), b.clone()])), "order") } } } }
            }
            _ => {}
        }
        // 1: a value waits
        if matches!(t.n, C(..) | A(..)) { let ls = cx.leaves(&t, 0); if !ls.is_empty() && ls[0].i > 0 {
            let mut vals: Vec<T> = sc.iter().filter(|x| !matches!(cx.k.get(x), Some(12) | None)).map(|x| v(*x)).collect();
            for l in &ls { let q = at(&t, l.i, &mut vec![]); moves::each(&q, &mut |u| if u.sz > 1 && u.sz <= 12 && !matches!(u.n, L(..)) && free(u).iter().all(|x| sc.contains(x)) && !vals.iter().any(|w| eq(w, u)) && !value(u) { vals.push(u.clone()) }) }
            vals.push(lam(fresh(0), err()));
            for a in &vals { let ls = cx.arrive(&t, a); if ls.is_empty() || ls[0].i == 0 { continue } let used = ls.iter().any(|l| { let q = at(&t, l.i, &mut vec![]); let mut n = 0; moves::each(&q, &mut |u| n += eq(u, a) as u32); n > 0 });
                if used { if let Some(e) = cx.wait(&t, a, None, false) { em(put(root, i, &app(e, a.clone())), "wait") } if let Some(e) = cx.wait(&t, a, None, true) { em(put(root, i, &app(e, a.clone())), "wait") } }
                if !used && !matches!(&a.n, L(_, b) if is_err(b)) { continue }
                for (j, l) in ls.iter().enumerate() { let q = at(&t, l.i, &mut vec![]); if q.sz > 6 || l.p > 2 { continue } let mut s3 = sc.clone(); s3.extend(&l.sc); let als: Vec<T> = match l.p { 2 => vec![bi(24), bi(23)], 1 => alts(cx, 2, &s3, &q).into_iter().filter(|u| matches!(spine(u).0.n, B(_))).collect(), _ => alts(cx, 1, &s3, &q).into_iter().filter(|u| matches!(spine(u).0.n, B(24))).collect() };
                    for z in als { if let Some(e) = cx.wait(&t, a, Some((j, z)), true) { em(put(root, i, &app(e, a.clone())), "wait+eat") } } } } } }
        // 4: helper argument order, with every call
        if let Some((x, f, b)) = moves::un_let(&t) { let (ns, fb) = strip(&f, 4); for q in 0..ns.len().saturating_sub(1) { let mut ms = ns.clone(); ms.swap(q, q + 1); let m = q + 2;
            fn go(t: &T, x: u32, q: usize, m: usize) -> T { let (h, a) = spine(t); if matches!(h.n, V(y) if y == x) { let mut a: Vec<T> = a.iter().map(|u| go(u, x, q, m)).collect(); let mut ex = vec![]; while a.len() < m { let z = fresh(0); ex.push(z); a.push(v(z)) } a.swap(q, q + 1); return lams(&ex, apps(h, &a)) } map(t, &mut |k| go(k, x, q, m)) }
            em(put(root, i, &let_(x, lams(&ms, fb.clone()), go(&b, x, q, m))), "params") } }
        // small meaning-keeping rewrites (Y2's), with 5 and 6
        for u in moves::local(&t, r) { em(put(root, i, &u), "local") }
    }
}
