//! Random rewrites. `local`, `cse`, `outline`, `params` keep the meaning (up to evaluation order); `wild` does not.
use crate::term::{*, N::*};
fn bs(s: &str) -> u32 { base(s) }
pub struct Rng(pub u64);
impl Rng {
    pub fn u(&mut self) -> u64 { self.0 ^= self.0 << 13; self.0 ^= self.0 >> 7; self.0 ^= self.0 << 17; self.0.wrapping_mul(0x2545F4914F6CDD1D) }
    pub fn n(&mut self, n: usize) -> usize { ((self.u() >> 32) as usize * n) >> 32 }
    pub fn f(&mut self) -> f64 { (self.u() >> 11) as f64 / (1u64 << 53) as f64 }
    pub fn p(&mut self, p: f64) -> bool { self.f() < p }
}
fn strip(t: &T, n: usize) -> Option<(Vec<u32>, T)> { let mut ns = vec![]; let mut t = t.clone(); while ns.len() < n { let L(x, b) = &t.clone().n else { return None }; ns.push(*x); t = b.clone() } Some((ns, t)) }
fn un_let(t: &T) -> Option<(u32, T, T)> { if let A(f, e) = &t.n { if let L(x, b) = &f.n { return Some((*x, e.clone(), b.clone())) } } None }
fn un_letc(t: &T) -> Option<(Vec<T>, Vec<u32>, T)> { if let C(s, bs) = &t.n { if let S(0, es) = &s.n { if bs.len() == 1 { let (ns, b) = strip(&bs[0], es.len())?; return Some((es.clone(), ns, b)) } } } None }
fn isb(t: &T, k: u8) -> bool { matches!(&t.n, B(b) if *b == k) }
fn no(ns: &[u32], t: &T) -> bool { ns.iter().all(|x| occurs(*x, t) == 0) }
/// replace the k-th free occurrence of x
fn sub_nth(t: &T, x: u32, e: &T, k: &mut i32) -> T { match &t.n { V(y) if *y == x => { *k -= 1; if *k == -1 { e.clone() } else { t.clone() } } L(y, _) if *y == x => t.clone(), _ => map(t, &mut |s| sub_nth(s, x, e, k)) } }
pub fn local(t: &T, r: &mut Rng) -> Vec<T> {
    let mut o = vec![];
    if let Some((x, e, b)) = un_let(t) {
        let n = occurs(x, &b); o.push(sub(&b, x, &e)); if n >= 2 { let mut k = r.n(n as usize) as i32; o.push(let_(x, e.clone(), sub_nth(&b, x, &e, &mut k))) }
        if let Some((y, f, c)) = un_let(&b) {
            if occurs(x, &f) == 0 { o.push(let_(y, f.clone(), let_(x, e.clone(), c.clone()))); o.push(letc(vec![e.clone(), f.clone()], &[x, y], c.clone())); o.push(apps(lams(&[x, y], c.clone()), &[e.clone(), f.clone()])) }
            else { o.push(let_(x, e.clone(), let_(y, f.clone(), c.clone()))); let z = fresh(x); o.push(let_(y, sub(&f, x, &e), let_(z, e.clone(), sub(&c, x, &v(z))))) }
        }
        if let Some((es, ns, c)) = un_letc(&b) { if es.iter().all(|y| occurs(x, y) == 0) { let mut q = vec![e.clone()]; q.extend(es); let mut m = vec![x]; m.extend(ns); o.push(letc(q, &m, c)) } }
        match &b.n {
            L(y, c) => o.push(lam(*y, let_(x, e.clone(), c.clone()))),
            A(f, a) => { if occurs(x, f) == 0 { o.push(app(f.clone(), let_(x, e.clone(), a.clone()))) } if occurs(x, a) == 0 { o.push(app(let_(x, e.clone(), f.clone()), a.clone())) } }
            C(s, bs) => {
                if bs.iter().all(|y| occurs(x, y) == 0) { o.push(case(let_(x, e.clone(), s.clone()), bs.clone())) }
                if occurs(x, s) == 0 {
                    let us: Vec<usize> = (0..bs.len()).filter(|&i| occurs(x, &bs[i]) > 0).collect();
                    if us.len() == 1 { let i = us[0]; let mut q = bs.clone(); q[i] = let_(x, e.clone(), bs[i].clone()); o.push(case(s.clone(), q)); for m in 1..3 { if let Some((ns, c)) = strip(&bs[i], m) { let mut q = bs.clone(); q[i] = lams(&ns, let_(x, e.clone(), c)); o.push(case(s.clone(), q)) } } }
                }
            }
            _ => {}
        }
        if let Some((y, f, g)) = un_let(&e) { o.push(let_(y, f, let_(x, g, b.clone()))) }
        if let C(s, bs) = &e.n { if bs.len() == 1 { if let Some((ns, c)) = strip(&bs[0], 2) { o.push(case(s.clone(), vec![lams(&ns, let_(x, c, b.clone()))])) } } }
        // a one-shot function applied through a case: [(\x B) e] <-> (case e' ...)
    }
    if let Some((es, ns, b)) = un_letc(t) {
        for i in 0..es.len() { let mut q = es.clone(); let e = q.remove(i); let mut m = ns.clone(); let x = m.remove(i);
            if !q.is_empty() { o.push(let_(x, e.clone(), letc(q.clone(), &m, b.clone()))); o.push(letc(q.clone(), &m, let_(x, e.clone(), b.clone()))) }
            if i > 0 { q.insert(0, e); m.insert(0, x); o.push(letc(q, &m, b.clone())) } }
        let mut u = b.clone(); for i in (0..es.len()).rev() { u = let_(ns[i], es[i].clone(), u) } o.push(u); o.push(apps(lams(&ns, b.clone()), &es));
        if let Some((y, f, c)) = un_let(&b) { if no(&ns, &f) { let mut q = es.clone(); q.push(f); let mut m = ns.clone(); m.push(y); o.push(letc(q, &m, c)) } }
    }
    match &t.n {
        A(f, e) => {
            if let Some((x, g, b)) = un_let(f) { o.push(let_(x, g, app(b, e.clone()))) }
            if let Some((x, g, b)) = un_let(e) { o.push(let_(x, g, app(f.clone(), b))) }
            if let A(g, a) = &f.n {
                if let L(x, b) = &g.n { if let L(y, c) = &b.n { o.push(let_(*x, a.clone(), let_(*y, e.clone(), c.clone()))) } }
                if isb(g, EQD) || isb(g, 12) || isb(g, 21) { o.push(app(app(g.clone(), e.clone()), a.clone())) }
                // flip: abstract the first argument out
                let z = fresh(0); o.push(app(lam(z, app(app(g.clone(), v(z)), e.clone())), a.clone()));
            }
            if let C(s, bs) = &f.n { if bs.len() == 1 { if let Some((ns, b)) = strip(&bs[0], 2) { o.push(case(s.clone(), vec![lams(&ns, app(b, e.clone()))])) } } o.push(case(s.clone(), bs.iter().map(|b| if is_err(b) { err() } else { app(b.clone(), e.clone()) }).collect())) }
            if let C(s, bs) = &e.n { if bs.len() == 1 { if let Some((ns, b)) = strip(&bs[0], 2) { o.push(case(s.clone(), vec![lams(&ns, app(f.clone(), b))])) } } o.push(case(s.clone(), bs.iter().map(|b| if is_err(b) { err() } else { app(f.clone(), b.clone()) }).collect())) }
            if isb(f, HEAD) { let (a, b) = (fresh(bs("h")), fresh(bs("t"))); o.push(case(e.clone(), vec![lams(&[a, b], v(a))])) }
            if isb(f, TAIL) { let (a, b) = (fresh(bs("h")), fresh(bs("t"))); o.push(case(e.clone(), vec![lams(&[a, b], v(b))]));
                if let A(g, q) = &e.n { if isb(g, TAIL) { o.push(case(q.clone(), vec![lam(a, bi(TAIL))])); o.push(apps(bi(DROP), &[mk(K(crate::term::K::I(2))), q.clone()])) } } }
        }
        L(x, b) => {
            if let A(f, a) = &b.n { if matches!(&a.n, V(y) if y == x) && occurs(*x, f) == 0 { o.push(f.clone()) } }
            if let Some((y, e, c)) = un_let(b) { if occurs(*x, &e) == 0 { o.push(let_(y, e, lam(*x, c))) } }
        }
        C(s, bs) => {
            if let Some((x, e, b)) = un_let(s) { o.push(let_(x, e, case(b, bs.clone()))) }
            if let C(q, cs) = &s.n { if cs.len() == 1 { if let Some((ns, b)) = strip(&cs[0], 2) { o.push(case(q.clone(), vec![lams(&ns, case(b, bs.clone()))])) } } o.push(case(q.clone(), cs.iter().map(|b| if is_err(b) { err() } else { case(b.clone(), bs.clone()) }).collect())) }
            // common head or argument out of every branch
            if bs.len() == 2 { if let (A(f, a), A(g, b)) = (&bs[0].n, &bs[1].n) { if eq(f, g) { o.push(app(f.clone(), case(s.clone(), vec![a.clone(), b.clone()]))) } if eq(a, b) { o.push(app(case(s.clone(), vec![f.clone(), g.clone()]), a.clone())) } }
                for (i, j) in [(0, 1), (1, 0)] { if let A(f, a) = &bs[i].n { if is_err(&bs[j]) { let mk2 = |x: T| { let mut q = vec![err(), err()]; q[i] = x; q }; o.push(app(case(s.clone(), mk2(f.clone())), a.clone())); o.push(app(f.clone(), case(s.clone(), mk2(a.clone())))) } }
                    // f a | b  =>  f a | f' ... when branch j is a variable z and f is a wrapper: skipped
                    let _ = j; }
                if is_err(&bs[1]) { o.push(case(s.clone(), vec![bs[0].clone()])) } }
            if bs.len() == 1 {
                if let Some((ns, b)) = strip(&bs[0], 2) {
                    let (x, y) = (ns[0], ns[1]); let w = |b: T| case(s.clone(), vec![lams(&ns, b)]);
                    match &b.n {
                        A(f, a) => { if no(&ns, a) { o.push(app(w(f.clone()), a.clone())) } if no(&ns, f) { o.push(app(f.clone(), w(a.clone()))) } if matches!(&a.n, V(z) if *z == y) && occurs(y, f) == 0 { o.push(case(s.clone(), vec![lam(x, f.clone())])) } }
                        C(q, cs) => {
                            if cs.iter().all(|c| no(&ns, c)) { o.push(case(w(q.clone()), cs.clone())); if matches!(&q.n, V(z) if *z == y) { o.push(case(app(bi(TAIL), s.clone()), cs.clone())) } if matches!(&q.n, V(z) if *z == x) { o.push(case(app(bi(HEAD), s.clone()), cs.clone())) } }
                            if no(&ns, q) && cs.len() == 1 { if let Some((ms, c)) = strip(&cs[0], 2) { o.push(case(q.clone(), vec![lams(&ms, w(c))])) } }
                        }
                        _ => {}
                    }
                    if let Some((z, e, c)) = un_let(&b) { if no(&ns, &e) { o.push(let_(z, e, w(c))) } }
                }
                if let L(x, b) = &bs[0].n { if occurs(*x, b) == 0 && isb(b, TAIL) { o.push(app(bi(TAIL), app(bi(TAIL), s.clone()))) } }
            }
            // case s (case a K) K  <=>  case (case s a false|unit) K, and the mirror image
            if bs.len() == 2 { use crate::term::K as Kc; for (i, j) in [(0, 1), (1, 0)] { if let C(a, ks) = &bs[i].n { for (n, k) in ks.iter().enumerate() { if eq(k, &bs[j]) { let mut q = vec![err(), err()]; q[i] = a.clone(); q[j] = mk(K(if ks.len() == 1 && r.p(0.5) { Kc::U } else { Kc::B(n == 1) })); o.push(case(case(s.clone(), q), ks.clone())) } } } } }
            if bs.len() == 2 { // sink into / hoist: x case with constant test
                if let K(crate::term::K::B(b)) = &s.n { o.push(bs[*b as usize].clone()) } } if let K(crate::term::K::B(false) | crate::term::K::U) = &s.n { o.push(bs[0].clone()) }
        }
        _ => {}
    }
    if !matches!(t.n, V(_)) && r.p(0.15) { let x = fresh(0); o.push(lam(x, app(t.clone(), v(x)))) }
    o
}
/// put `let x = e` somewhere between the root and the lowest node holding every x, where e's variables are in scope
fn bind(root: &T, x: u32, e: &T, r: &mut Rng) -> Option<T> {
    let tot = occurs(x, root); if tot == 0 { return None } let need = free(e); let mut sc: Vec<u32> = vec![]; let mut t = root.clone(); let mut i = 0u32; let mut ok = vec![];
    loop {
        if need.iter().all(|n| sc.contains(n)) && i > 0 { ok.push((i, t.clone())) }
        if let L(y, _) = &t.n { sc.push(*y) }
        i += 1; let mut nx = None; for k in kids(&t) { if occurs(x, &k) == tot { nx = Some(k); break } i += k.sz } match nx { Some(k) => t = k, None => break }
    }
    if ok.is_empty() { return None }
    let j = match r.n(4) { 0 => 0, 1 => ok.len() - 1, 2 => r.n(ok.len().min(8)), _ => r.n(ok.len()) }; let (i, t) = &ok[j]; Some(put(root, *i, &let_(x, e.clone(), t.clone())))
}
fn each(t: &T, f: &mut dyn FnMut(&T)) { f(t); for k in kids(t) { each(&k, f) } }
fn repl(t: &T, f: &mut dyn FnMut(&T) -> Option<T>) -> T { if let Some(x) = f(t) { return x } map(t, &mut |k| repl(k, f)) }
pub fn cse(root: &T, r: &mut Rng) -> Option<T> {
    let e = at(root, r.n(root.sz as usize) as u32, &mut vec![]); if matches!(e.n, V(_) | E | K(crate::term::K::U)) { return None }
    let x = fresh(bs("c")); let all = r.p(0.75); let mut n = 0; let mut tot = 0; each(root, &mut |t| tot += eq(t, &e) as u32); if tot < 2 && !r.p(0.05) { return None }
    let u = repl(root, &mut |t| if eq(t, &e) && (all || r.p(0.6)) { n += 1; Some(v(x)) } else { None }); if n == 0 { return None } bind(&u, x, &e, r)
}
fn bound(t: &T, b: &[u32]) -> bool { free(t).iter().any(|x| b.contains(x)) }
fn anti(a: &T, b: &T, m: &mut Vec<(u32, u32)>, h: &mut Vec<(u32, T, T)>, max: usize) -> Option<T> {
    match (&a.n, &b.n) {
        (V(x), V(y)) => { let mut same = x == y; for p in m.iter().rev() { if p.0 == *x || p.1 == *y { same = p.0 == *x && p.1 == *y; break } } if same { return Some(a.clone()) } }
        (L(x, p), L(y, q)) => { m.push((*x, *y)); let r = anti(p, q, m, h, max); m.pop(); return r.map(|r| lam(*x, r)) }
        (S(i, _), S(j, _)) if i != j => {}
        (A(..), A(..)) | (C(..), C(..)) | (S(..), S(..)) => { let (p, q) = (kids(a), kids(b)); if p.len() == q.len() { let mut o = vec![]; for (x, y) in p.iter().zip(&q) { o.push(anti(x, y, m, h, max)?) } return Some(with(a, o)) } }
        (B(x), B(y)) if x == y => return Some(a.clone()), (E, E) => return Some(a.clone()), (K(x), K(y)) if x == y => return Some(a.clone()), _ => {}
    }
    let (ma, mb): (Vec<u32>, Vec<u32>) = m.iter().copied().unzip(); if bound(a, &ma) || bound(b, &mb) { return None }
    for (n, x, y) in h.iter() { if eq(x, a) && eq(y, b) { return Some(v(*n)) } }
    if h.len() >= max { return None } let n = fresh(bs("p")); h.push((n, a.clone(), b.clone())); Some(v(n))
}
fn pmatch(p: &T, t: &T, m: &mut Vec<(u32, u32)>, hs: &[u32], got: &mut Vec<Option<T>>) -> bool {
    if let V(x) = &p.n { if let Some(i) = hs.iter().position(|h| h == x) { let ms: Vec<u32> = m.iter().map(|p| p.1).collect(); if bound(t, &ms) { return false } if let Some(g) = &got[i] { return eq(g, t) } got[i] = Some(t.clone()); return true }
        if let V(y) = &t.n { for q in m.iter().rev() { if q.0 == *x || q.1 == *y { return q.0 == *x && q.1 == *y } } return x == y } return false }
    match (&p.n, &t.n) { (L(x, a), L(y, b)) => { m.push((*x, *y)); let r = pmatch(a, b, m, hs, got); m.pop(); r } (S(i, _), S(j, _)) if i != j => false, (A(..), A(..)) | (C(..), C(..)) | (S(..), S(..)) => { let (a, b) = (kids(p), kids(t)); a.len() == b.len() && a.iter().zip(&b).all(|(x, y)| pmatch(x, y, m, hs, got)) }
        (B(a), B(b)) => a == b, (E, E) => true, (K(a), K(b)) => a == b, _ => false }
}
fn eta(t: T) -> T { if let L(x, b) = &t.n { if let A(f, a) = &b.n { if matches!(&a.n, V(y) if y == x) && occurs(*x, f) == 0 { return eta(f.clone()) } } } t }
pub fn outline(root: &T, r: &mut Rng) -> Option<T> {
    let a = at(root, r.n(root.sz as usize) as u32, &mut vec![]); if a.sz < 3 || a.sz > 60 { return None }
    let mut c = vec![]; each(root, &mut |t| if t.sz >= 3 && t.sz <= 60 && !std::rc::Rc::ptr_eq(t, &a) && std::mem::discriminant(&t.n) == std::mem::discriminant(&a.n) { c.push(t.clone()) }); if c.is_empty() { return None }
    let max = 1 + r.n(3);
    for _ in 0..6 {
        let b = &c[r.n(c.len())]; let mut h = vec![]; let Some(p) = anti(&a, b, &mut vec![], &mut h, max) else { continue }; if matches!(p.n, V(_)) || p.sz < h.len() as u32 * 2 + 1 { continue }
        for i in (1..h.len()).rev() { let j = r.n(i + 1); h.swap(i, j) }
        let hs: Vec<u32> = h.iter().map(|x| x.0).collect(); let f = fresh(bs("g")); let mut n = 0;
        fn go(t: &T, p: &T, hs: &[u32], f: u32, n: &mut u32) -> T { let mut g = vec![None; hs.len()]; if pmatch(p, t, &mut vec![], hs, &mut g) && g.iter().all(|x| x.is_some()) { *n += 1; let xs: Vec<T> = g.into_iter().map(|x| go(&x.unwrap(), p, hs, f, n)).collect(); return apps(v(f), &xs) } let q = map(t, &mut |k| go(k, p, hs, f, n)); if std::rc::Rc::ptr_eq(&q, t) { q } else { eta(q) } }
        let u = go(root, &p, &hs, f, &mut n); if n < 2 { continue } return bind(&u, f, &eta(lams(&hs, p)), r);
    }
    None
}
/// apply g to every maximal spine headed by x (innermost first)
fn spines(t: &T, x: u32, g: &mut dyn FnMut(Vec<T>) -> Option<T>, ok: &mut bool) -> T {
    let mut args = vec![]; let mut h = t.clone(); while let A(f, a) = &h.clone().n { args.push(a.clone()); h = f.clone() }
    if matches!(&h.n, V(y) if *y == x) { args.reverse(); let a = args.iter().map(|a| spines(a, x, g, ok)).collect(); return match g(a) { Some(t) => t, None => { *ok = false; t.clone() } } }
    map(t, &mut |k| spines(k, x, g, ok))
}
pub fn params(root: &T, r: &mut Rng) -> Option<T> {
    // a let-bound (or letc-bound) function
    let mut c = vec![]; let mut i = 0; each(root, &mut |t| { if un_let(t).map_or(false, |(_, e, _)| matches!(e.n, L(..))) || un_letc(t).is_some() { c.push((i, t.clone())) } i += 1 }); if c.is_empty() { return None }
    let (i, t) = c[r.n(c.len())].clone();
    let (x, f, body, re): (u32, T, T, Box<dyn Fn(T, T) -> T>) = if let Some((x, e, b)) = un_let(&t) { (x, e, b, Box::new(move |f, b| let_(x, f, b))) } else { let (es, ns, b) = un_letc(&t)?; let k = r.n(es.len()); (ns[k], es[k].clone(), b, Box::new(move |f, b| { let mut q = es.clone(); q[k] = f; letc(q, &ns, b) })) };
    let mut us: Vec<Vec<T>> = vec![]; let mut ok = true; spines(&body, x, &mut |a| { us.push(a.clone()); Some(apps(v(x), &a)) }, &mut ok); if us.is_empty() { return None }
    let m = us.iter().map(|u| u.len()).min().unwrap(); let mut ns = vec![]; let mut b = f.clone(); while let L(y, c) = &b.clone().n { if ns.len() == m { break } ns.push(*y); b = c.clone() } let m = ns.len(); if m == 0 { return None }
    let i1 = r.n(m); let mut done = |nf: T, g: &mut dyn FnMut(Vec<T>) -> Option<T>| { let mut ok = true; let nb = spines(&body, x, g, &mut ok); if ok { Some(put(root, i, &re(nf, nb))) } else { None } };
    let drop1 = |a: Vec<T>| { let mut a = a; a.remove(i1); apps(v(x), &a) };
    match r.n(12) {
        0 | 1 if m > 1 => { let j = r.n(m); if i1 == j { return None } ns.swap(i1, j); done(lams(&ns, b), &mut |mut a| { a.swap(i1, j); Some(apps(v(x), &a)) }) }
        2 if m > 2 => { let y = ns.remove(i1); let j = r.n(m); ns.insert(j, y); done(lams(&ns, b), &mut |mut a| { let q = a.remove(i1); a.insert(j, q); Some(apps(v(x), &a)) }) }
        3 | 4 => { let y = ns.remove(i1); if occurs(y, &b) == 0 && m > 1 { return done(lams(&ns, b), &mut |a| Some(drop1(a))) }
            if us.iter().all(|u| eq(&u[i1], &us[0][i1])) { return done(lams(&ns, sub(&b, y, &us[0][i1])), &mut |a| Some(drop1(a))) }
            // most uses share this argument: give the function a partial version? inline instead when another parameter equals it
            for j in 0..m { if j != i1 && us.iter().all(|u| eq(&u[j], &us[0][j]) && false || eq(&u[j], &u[i1])) { let z = if j < i1 { ns[j] } else { ns[j - 1] }; return done(lams(&ns, sub(&b, y, &v(z))), &mut |a| Some(drop1(a))) } } None }
        5 => { // common wrapper of the argument goes inside
            let w = if let A(w, _) = &us[0][i1].n { w.clone() } else { return None }; let y = ns[i1]; done(lams(&ns, sub(&b, y, &app(w.clone(), v(y)))), &mut |mut a| { let q = if let A(g, q) = &a[i1].n { if !eq(g, &w) { return None } q.clone() } else { return None }; a[i1] = q; Some(apps(v(x), &a)) }) }
        6 | 7 => { // a wrapper used on the parameter goes outside (every use must have it)
            let y = ns[i1]; let mut w = None; each(&b, &mut |t| if let A(g, a) = &t.n { if matches!(&a.n, V(z) if *z == y) { w = Some(g.clone()) } }); let w = w?; if bound(&w, &ns) || !free(&w).iter().all(|q| free(&f).contains(q)) { return None }
            let nb = repl(&b, &mut |t| if let A(g, a) = &t.n { if matches!(&a.n, V(z) if *z == y) && eq(g, &w) { return Some(lam(0, v(y))) } None } else { None });
            let mut left = 0; let nb = repl(&nb, &mut |t| match &t.n { L(0, q) => Some(q.clone()), V(z) if *z == y => { left += 1; None } _ => None }); if left > 0 && !r.p(0.3) { return None }
            done(lams(&ns, nb), &mut |mut a| { a[i1] = app(w.clone(), a[i1].clone()); Some(apps(v(x), &a)) }) }
        8 => { // result wrapper out to the call sites
            let A(w, q) = &b.n else { return None }; if bound(w, &ns) { return None } let (w, q) = (w.clone(), q.clone()); done(lams(&ns, q), &mut |a| { let rest = a[m..].to_vec(); Some(apps(app(w.clone(), apps(v(x), &a[..m])), &rest)) }) }
        9 => { // a wrapper around every call goes inside
            let mut w = None; let mut n = 0; let nb = repl(&body, &mut |t| { if let A(g, q) = &t.n { let mut h = q.clone(); let mut k = 0; while let A(p, _) = &h.clone().n { h = p.clone(); k += 1 } if matches!(&h.n, V(z) if *z == x) && k == m { if w.is_none() { w = Some(g.clone()) } if eq(w.as_ref().unwrap(), g) { n += 1; return Some(q.clone()) } } } None });
            let w = w?; if n != us.len() || occurs(x, &w) > 0 { return None } Some(put(root, i, &re(lams(&ns, app(w, b)), nb))) }
        10 => { // turn a free variable or small subterm of the body into a parameter
            let e = at(&b, r.n(b.sz as usize) as u32, &mut vec![]); if e.sz > 8 || is_err(&e) || !free(&e).iter().all(|q| free(&f).contains(q)) { return None } let z = fresh(bs("q")); let nb = repl(&b, &mut |t| if eq(t, &e) { Some(v(z)) } else { None }); ns.insert(i1, z); done(lams(&ns, nb), &mut |mut a| { a.insert(i1, e.clone()); Some(apps(v(x), &a)) }) }
        _ => { // specialise: replace the function by itself applied to one common first argument
            let y = ns[i1]; let z = us[r.n(us.len())][i1].clone(); let _ = y; let g = fresh(bs("g")); let mut a0: Vec<T> = (0..m).map(|k| v(ns[k])).collect(); a0[i1] = z.clone(); let mut ms = ns.clone(); ms.remove(i1); let h = eta(lams(&ms, apps(v(x), &a0)));
            let mut n = 0; let nb = spines(&body, x, &mut |mut a| { if eq(&a[i1], &z) { n += 1; a.remove(i1); Some(apps(v(g), &a)) } else { Some(apps(v(x), &a)) } }, &mut true); if n == 0 { return None } let nb = bind(&nb, g, &uniq(&h, &mut vec![]), r)?; Some(put(root, i, &re(f.clone(), nb))) }
    }
}
const COMMON: [u8; 26] = [0, 1, 0, 1, 2, 3, 4, 5, 6, 6, 7, 10, 9, 8, 13, 14, 15, 16, 17, 21, 20, 22, 18, 19, 25, 11];
fn atom(sc: &[u32], r: &mut Rng) -> T {
    use crate::term::K as Kc;
    if !sc.is_empty() && r.p(0.62) { // nearer binders a little more often
        return v(sc[r.n(sc.len())]) }
    match r.n(10) { 0 => mk(K(Kc::U)), 1 => mk(K(Kc::B(false))), 2 => mk(K(Kc::B(true))), 3 => mk(K(Kc::I(r.n(3) as i64))), 4 => err(), _ => bi(COMMON[r.n(COMMON.len())]) }
}
fn small(sc: &[u32], r: &mut Rng) -> T {
    match r.n(10) { 0..=3 => atom(sc, r), 4..=6 => app(atom(sc, r), atom(sc, r)), 7 => app(atom(sc, r), app(atom(sc, r), atom(sc, r))), 8 => { let x = fresh(0); lam(x, atom(sc, r)) } _ => { let (x, y) = (fresh(0), fresh(0)); let mut s = sc.to_vec(); s.push(x); s.push(y); case(atom(sc, r), if r.p(0.5) { vec![atom(sc, r), atom(sc, r)] } else { vec![lams(&[x, y], atom(&s, r))] }) } }
}
fn fix(t: &T, sc: &[u32], r: &mut Rng) -> T { let mut t = t.clone(); for x in free(&t) { if !sc.contains(&x) { if sc.is_empty() { return err() } t = sub(&t, x, &v(sc[r.n(sc.len())])) } } t }
pub fn wild(root: &T, r: &mut Rng) -> Option<T> {
    let i = 1 + r.n(root.sz as usize - 1) as u32; let mut sc = vec![]; let t = at(root, i, &mut sc);
    let e = match r.n(24) {
        // constr with several fields: add, drop or swap a field, change the index, or wrap a term together with others
        20..=21 => { let f = if r.p(0.7) { atom(&sc, r) } else if r.p(0.5) { small(&sc, r) } else { let e = at(root, r.n(root.sz as usize) as u32, &mut vec![]); if e.sz > 12 { return None } fix(&e, &sc, r) };
            if let S(i, es) = &t.n { let mut es = es.clone(); let k = r.n(es.len() + 1); match r.n(5) { 0 if !es.is_empty() => { es.remove(k.min(es.len() - 1)); mk(S(*i, es)) } 1 => mk(S(1 - (*i).min(1), es)), 2 if es.len() > 1 => { es.swap(0, 1); mk(S(*i, es)) } _ => { es.insert(k, f); mk(S(*i, es)) } } }
            else { let i = r.n(2) as u32; mk(S(i, match r.n(4) { 0 => vec![t.clone(), f], 1 => vec![f, t.clone()], 2 => vec![t.clone()], _ => { let g = atom(&sc, r); vec![f, t.clone(), g] } })) } }
        // a branch that takes one field more
        22 => if let C(q, bs) = &t.n { let mut b = bs.clone(); let k = r.n(b.len()); b[k] = lam(fresh(0), b[k].clone()); case(q.clone(), b) } else { return None },
        23 => match &t.n { C(q, bs) => { let mut b = bs.clone(); let k = r.n(b.len()); b[k] = app(b[k].clone(), atom(&sc, r)); case(q.clone(), b) } _ => return None },
        0..=3 => atom(&sc, r), 4..=5 => small(&sc, r),
        6..=8 => { let e = at(root, r.n(root.sz as usize) as u32, &mut vec![]); if e.sz > t.sz + 12 { return None } fix(&e, &sc, r) }
        9..=11 => { if t.sz < 2 { return None } let e = at(&t, 1 + r.n(t.sz as usize - 1) as u32, &mut vec![]); fix(&e, &sc, r) }
        12 => app(small(&sc, r), t.clone()), 13 => app(t.clone(), atom(&sc, r)), 14 => lam(fresh(0), t.clone()),
        15 => match r.n(4) { 0 => case(small(&sc, r), vec![t.clone(), atom(&sc, r)]), 1 => case(small(&sc, r), vec![atom(&sc, r), t.clone()]), 2 => case(small(&sc, r), vec![t.clone()]), _ => case(t.clone(), vec![atom(&sc, r), atom(&sc, r)]) },
        16..=17 => match &t.n { C(s, bs) => { let mut b = bs.clone(); match r.n(4) { 0 if b.len() == 2 => b.swap(0, 1), 1 if b.len() == 2 => { b.pop(); } 2 => { b.truncate(1); b.push(small(&sc, r)) } _ => { if b.len() == 2 { let k = r.n(2); b[k] = err() } else { b.insert(0, err()) } } } case(s.clone(), b) } A(f, x) => app(x.clone(), f.clone()), L(x, b) => { if let L(y, c) = &b.n { lams(&[*y, *x], c.clone()) } else { sub(b, *x, &small(&sc, r)) } } _ => return None },
        18 => { // swap two subterms
            let j = 1 + r.n(root.sz as usize - 1) as u32; let mut s2 = vec![]; let u = at(root, j, &mut s2); if (j >= i && j < i + t.sz) || (i >= j && i < j + u.sz) || !free(&t).iter().all(|x| s2.contains(x)) || !free(&u).iter().all(|x| sc.contains(x)) { return None }
            let (i, t, j, u) = if i < j { (i, t, j, u) } else { (j, u, i, t) }; return Some(put(&put(root, j, &t), i, &u)) }
        _ => { // one variable for another across a whole subterm
            let f = free(&t); if f.is_empty() { return None } let x = f[r.n(f.len())]; sub(&t, x, &atom(&sc, r)) }
    };
    Some(put(root, i, &e))
}
pub fn step(root: &T, r: &mut Rng, w: f64, oth: &[T]) -> Option<T> {
    if root.sz < 40 { return None } if r.p(w) { return if r.p(0.2) && !oth.is_empty() { cross(root, &oth[r.n(oth.len())], r) } else if r.p(0.06) { retag(root, r) } else { wild(root, r) } }
    match r.n(10) { 0..=5 => { let i = r.n(root.sz as usize) as u32; let t = at(root, i, &mut vec![]); let o = local(&t, r); if o.is_empty() { return None } Some(put(root, i, &o[r.n(o.len())])) } 6 => cse(root, r), 7 => outline(root, r), _ => params(root, r) }
}

/// plant a subterm of another program here, matching free variables by name
pub fn cross(root: &T, other: &T, r: &mut Rng) -> Option<T> {
    let e = at(other, r.n(other.sz as usize) as u32, &mut vec![]); if e.sz < 3 { return None } let fs = free(&e);
    for _ in 0..8 {
        let i = 1 + r.n(root.sz as usize - 1) as u32; let mut sc = vec![]; let t = at(root, i, &mut sc); if t.sz + 25 < e.sz || (t.sz > e.sz + 40) || (r.p(0.7) && std::mem::discriminant(&t.n) != std::mem::discriminant(&e.n)) { continue }
        let mut u = uniq(&e, &mut vec![]); let mut ok = true; for f in &fs { match sc.iter().rev().find(|x| **x >> 24 == *f >> 24) { Some(x) => { u = sub(&u, *f, &v(*x)) } None => { if sc.is_empty() || !r.p(0.15) { ok = false; break } u = sub(&u, *f, &v(sc[r.n(sc.len())])) } } }
        if ok && !eq(&u, &t) { return Some(put(root, i, &u)) }
    }
    None
}
/// change what a flag parameter is: new constants at the call sites, and the branches that read it reshaped to match
pub fn retag(root: &T, r: &mut Rng) -> Option<T> {
    use crate::term::K as Kc;
    let mut c = vec![]; let mut i = 0; each(root, &mut |t| { if un_let(t).map_or(false, |(_, e, _)| matches!(e.n, L(..))) { c.push((i, t.clone())) } i += 1 }); if c.is_empty() { return None }
    let (i, t) = c[r.n(c.len())].clone(); let (x, f, body) = un_let(&t)?; let mut us: Vec<Vec<T>> = vec![]; let mut ok = true; spines(&body, x, &mut |a| { us.push(a.clone()); Some(apps(v(x), &a)) }, &mut ok);
    let m = us.iter().map(|u| u.len()).min()?; let mut ns = vec![]; let mut b = f.clone(); while let L(y, c) = &b.clone().n { if ns.len() == m { break } ns.push(*y); b = c.clone() } if ns.is_empty() { return None }
    let p = r.n(ns.len()); let y = ns[p]; let swap = r.p(0.3); let strip2 = r.p(0.4); let add2 = !strip2 && r.p(0.4); let mut seen = false;
    fn go(t: &T, y: u32, swap: bool, s2: bool, a2: bool, seen: &mut bool) -> T { if let C(s, bs) = &t.n { if matches!(&s.n, V(z) if *z == y) { *seen = true; let mut q: Vec<T> = bs.iter().map(|b| go(b, y, swap, s2, a2, seen)).collect(); if s2 { if let Some((ns, b)) = strip(&q[0], 2) { if no(&ns, &b) { q[0] = b } } } if a2 { q[0] = lams(&[fresh(0), fresh(0)], q[0].clone()) } if swap { if q.len() == 1 { q.push(err()) } q.swap(0, 1); if is_err(&q[1]) { q.pop(); } } return case(s.clone(), q) } } map(t, &mut |k| go(k, y, swap, s2, a2, seen)) }
    let nb = go(&b, y, swap, strip2, add2, &mut seen); if !seen { return None }
    let flip = r.p(0.5); let mut ok = true; let nbody = spines(&body, x, &mut |mut a| { let cst = matches!(a[p].n, K(_)) || matches!(a[p].n, V(_)); if cst && (flip || r.p(0.5)) { a[p] = match &a[p].n { K(Kc::B(b)) if flip => mk(K(Kc::B(!b))), _ => match r.n(5) { 0 => mk(K(Kc::B(false))), 1 => mk(K(Kc::B(true))), 2 => mk(K(Kc::U)), 3 => bi(COMMON[r.n(COMMON.len())]), _ => a[p].clone() } } } Some(apps(v(x), &a)) }, &mut ok);
    Some(put(root, i, &let_(x, lams(&ns, nb), nbody)))
}
