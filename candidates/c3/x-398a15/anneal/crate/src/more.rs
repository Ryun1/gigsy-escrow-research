//! Cheap moves for small programs: name what repeats, take work out of a loop, turn one use of a builtin into another. All deterministic.
use crate::term::{*, N::*, K as Kc}; use crate::{gen::Cx, moves}; use std::collections::HashMap;
type Em<'a> = &'a mut dyn FnMut(T, &'static str);
fn nodes(root: &T) -> Vec<T> { fn go(t: &T, o: &mut Vec<T>) { o.push(t.clone()); for k in kids(t) { go(&k, o) } } let mut o = Vec::with_capacity(root.sz as usize); go(root, &mut o); o }
/// `let x = e` at every place that holds all of x's uses and has e's variables, innermost first
fn places(root: &T, x: u32, e: &T, cap: usize) -> Vec<T> {
    let tot = occurs(x, root); if tot == 0 { return vec![] } let need = free(e); let mut sc: Vec<u32> = vec![]; let mut t = root.clone(); let mut i = 0u32; let mut ok = vec![];
    loop { if i > 0 && need.iter().all(|n| sc.contains(n)) && !matches!(t.n, V(_)) { ok.push((i, t.clone())) } if let L(y, _) = &t.n { sc.push(*y) }
        i += 1; let mut nx = None; for k in kids(&t) { if occurs(x, &k) == tot { nx = Some(k); break } i += k.sz } match nx { Some(k) => t = k, None => break } }
    ok.reverse(); if ok.len() > cap { let l = ok.pop().unwrap(); ok.truncate(cap - 1); ok.push(l) } ok.iter().map(|(i, t)| put(root, *i, &let_(x, e.clone(), t.clone()))).collect()
}
/// a repeated part gets a name
fn share(root: &T, ns: &[T], em: Em) {
    let mut by: HashMap<u64, Vec<&T>> = HashMap::new(); for t in ns { if matches!(t.n, V(_) | E | K(Kc::U | Kc::B(_))) { continue } by.entry(hash(t, &mut vec![])).or_default().push(t) }
    for g in by.values() { let mut done: Vec<&T> = vec![]; for t in g { if done.iter().any(|d| eq(d, t)) { continue } done.push(t); let n = g.iter().filter(|u| eq(u, t)).count(); if n < 2 { continue }
        let x = fresh(base("c")); let u = moves::repl(root, &mut |z| if eq(z, t) { Some(v(x)) } else { None }); for p in places(&u, x, t, 5) { em(p, "share") } } }
}
fn loops(ns: &[T]) -> Vec<(u32, T)> { let mut o = vec![]; for (i, t) in ns.iter().enumerate() { if let L(x, b) = &t.n { let mut f = false; moves::each(b, &mut |u| if let A(g, a) = &u.n { f |= matches!((&g.n, &a.n), (V(p), V(q)) if p == q && p == x) }); if f { o.push((i as u32, t.clone())) } } } o }
/// work that is the same every time round moves out of the loop
fn unloop(root: &T, ns: &[T], em: Em) {
    for (i, l) in loops(ns) { let mut sc = vec![]; at(root, i, &mut sc); let mut done: Vec<T> = vec![];
        for t in &ns[i as usize + 1..(i + l.sz) as usize] { if t.sz < 2 || matches!(t.n, V(_) | E) || !free(t).iter().all(|x| sc.contains(x)) || done.iter().any(|d| eq(d, t)) { continue } done.push(t.clone());
            let x = fresh(base("c")); let u = put(root, i, &moves::repl(&l, &mut |z| if eq(z, t) { Some(v(x)) } else { None })); em(put(root, i, &let_(x, t.clone(), at(&u, i, &mut vec![]))), "unloop"); for p in places(&u, x, t, 60).into_iter().rev().take(2) { em(p, "unloop") } } }
}
/// one function for two similar parts, with what differs passed in (two searches become one with the test as an argument)
fn helpers(root: &T, ns: &[T], em: Em) {
    let c: Vec<&T> = ns.iter().skip(1).filter(|t| t.sz >= 4 && t.sz <= 80 && matches!(t.n, A(..) | C(..) | L(..))).collect(); let mut o: Vec<(i64, u32, T, T)> = vec![]; let b0 = rbits(root) as i64;
    for (i, a) in c.iter().enumerate() { for b in &c[i + 1..] { if std::mem::discriminant(&a.n) != std::mem::discriminant(&b.n) || eq(a, b) || a.sz > 3 * b.sz || b.sz > 3 * a.sz { continue } for rev in [false, true] { if let Some((f, e, u)) = moves::helper(root, a, b, 2, rev) { let d = (rbits(&u) + rbits(&e)) as i64 - 24 - b0; if d < 24 && !o.iter().any(|z| eq(&z.2, &e)) { o.push((d, f, e, u)) } } } } }
    o.sort_by_key(|z| z.0); for (_, f, e, u) in o.into_iter().take(24) { for p in places(&u, f, &e, 60).into_iter().rev().take(2) { em(p, "helper2") } }
}
fn un(t: &T, b: u8) -> Option<T> { if let A(f, a) = &t.n { if matches!(f.n, B(x) if x == b) { return Some(a.clone()) } } None }
fn bin(t: &T) -> Option<(u8, T, T)> { if let A(f, b) = &t.n { if let A(g, a) = &f.n { if let B(x) = g.n { return Some((x, a.clone(), b.clone())) } } } None }
fn int(t: &T) -> Option<i64> { if let K(Kc::I(n)) = t.n { Some(n) } else { None } }
fn ci(n: i64) -> T { mk(K(Kc::I(n))) }
/// the same thing said another way; some of these only mean the same on the values that turn up
fn idioms(t: &T, cx: &Cx) -> Vec<T> {
    let mut o = vec![]; let two = || (fresh(0), fresh(0)); let snd = |b: T| lam(fresh(0), b);
    if let A(g, a) = &t.n { // [g [tail x]] = case x (\_ g), and so on
        if let Some(x) = un(a, 1).or(un(a, 19)) { o.push(case(x, vec![snd(g.clone())])) } if let Some(x) = un(a, 0).or(un(a, 18)) { let (h, r) = two(); o.push(case(x, vec![lams(&[h, r], app(g.clone(), v(h)))])) }
        if let Some((7, n, x)) = bin(a) { if let Some(n) = int(&n) { if n == 1 { o.push(case(x, vec![snd(g.clone())])) } else if n > 1 { let r = fresh(0); o.push(case(x, vec![snd(lam(r, app(g.clone(), apps(bi(7), &[ci(n - 1), v(r)]))))])) } } } }
    if let Some(x) = un(t, 19) { let (h, r) = two(); o.push(case(x, vec![lams(&[h, r], v(r))])) } if let Some(x) = un(t, 18) { let (h, r) = two(); o.push(case(x, vec![lams(&[h, r], v(h))])) }
    if let C(s, bs) = &t.n { if bs.len() == 1 { if let L(x, b) = &bs[0].n { if occurs(*x, b) == 0 { let k = cx.ek(s); if matches!(k, 2 | 3) { o.push(app(b.clone(), app(bi(1), s.clone()))); if let A(d, n) = &b.n { if let (B(7), Some(n)) = (&d.n, int(n)) { o.push(apps(bi(7), &[ci(n + 1), s.clone()])) } } } if matches!(k, 4 | 5) { o.push(app(b.clone(), app(bi(19), s.clone()))) } } } } }
    if let Some((b, x, y)) = bin(t) { let f = |b: u8, x: &T, y: &T| apps(bi(b), &[x.clone(), y.clone()]);
        if b == 7 { if let Some(n) = int(&x) { if n == 0 { o.push(y.clone()) } if n == 1 { o.push(app(bi(1), y.clone())) } if n > 1 { o.push(case(y.clone(), vec![snd(app(bi(7), ci(n - 1)))])); o.push(f(7, &ci(n - 1), &app(bi(1), y.clone()))) } } if let Some(z) = un(&y, 1) { if let Some(n) = int(&x) { o.push(f(7, &ci(n + 1), &z)) } } }
        for (e, d, w) in [(21u8, 5u8, 15u8), (12, 4, 14)] { if b == e { if let (Some(p), Some(q)) = (un(&x, d), un(&y, d)) { o.push(f(6, &p, &q)) } if let Some(p) = un(&x, d) { o.push(f(6, &p, &app(bi(w), y.clone()))) } if let Some(q) = un(&y, d) { o.push(f(6, &app(bi(w), x.clone()), &q)) } }
            if b == 6 { o.push(f(e, &app(bi(d), x.clone()), &app(bi(d), y.clone()))); if let Some(q) = un(&y, w) { o.push(f(e, &app(bi(d), x.clone()), &q)) } if let Some(p) = un(&x, w) { o.push(f(e, &p, &app(bi(d), y.clone()))) } } }
        if b == 10 { if let Some(n) = int(&x) { o.push(f(11, &ci(n - 1), &y)) } if let Some(n) = int(&y) { o.push(f(11, &x, &ci(n + 1))) } } if b == 11 { if let Some(n) = int(&x) { o.push(f(10, &ci(n + 1), &y)) } if let Some(n) = int(&y) { o.push(f(10, &x, &ci(n - 1))) } } }
    // (anneal) b = a + 1 as a difference that picks a branch, and back; a record compared whole against one built with a single field
    if let C(s, bs) = &t.n { if bs.len() == 2 { if let Some((12, x, y)) = bin(s) { for (x, y) in [(&x, &y), (&y, &x)] { if let Some((26, p, q)) = bin(x) { for (p, q) in [(&p, &q), (&q, &p)] { if int(p) == Some(1) { o.push(case(apps(bi(27), &[y.clone(), q.clone()]), bs.clone())) } } } } } if let Some((27, x, y)) = bin(s) { o.push(case(apps(bi(12), &[x, apps(bi(26), &[ci(1), y])]), bs.clone())) } } }
    if let Some((6, x, y)) = bin(t) { for (x, y) in [(&x, &y), (&y, &x)] { if let Some((16, k, l)) = bin(y) { if let (Some(k), Some((17, a, _))) = (int(&k), bin(&l)) { if k >= 0 { let f = |b: T| app(bi(0), case(app(bi(2), x.clone()), vec![b])); let z = fresh(0); o.push(apps(bi(6), &[f(bi(7)), a.clone()])); o.push(apps(bi(6), &[case(app(bi(2), x.clone()), vec![lam(fresh(0), bi(0))]), a.clone()])); o.push(apps(bi(6), &[f(lam(fresh(0), lam(z, v(z)))), a.clone()])) } } } } }
    // a test the other way round, with the branches changed over
    if let C(s, bs) = &t.n { if bs.len() == 2 { if let Some((b, x, y)) = bin(s) { let w = match b { 10 => 11, 11 => 10, 28 => 29, 29 => 28, _ => 99 }; if w < 99 { o.push(case(apps(bi(w), &[y, x]), vec![bs[1].clone(), bs[0].clone()])) } } }
        // the scrutinee of an inner case on the same value is known
        if bs.len() == 2 { for j in 0..2 { let r = moves::repl(&bs[j], &mut |u| if let C(q, cs) = &u.n { if eq(q, s) && cx.ek(s) == 7 && cs.len() > j { return Some(cs[j].clone()) } None } else { None }); if !std::rc::Rc::ptr_eq(&r, &bs[j]) { let mut q = bs.clone(); q[j] = r; o.push(case(s.clone(), q)) } } } }
    // let x = e in case s ..: the branches take x as one more argument
    if let Some((x, e, b)) = moves::un_let(t) { if let C(s, bs) = &b.n { if occurs(x, s) == 0 { let mut q = vec![]; for (j, c) in bs.iter().enumerate() { if is_err(c) { q.push(c.clone()); continue } let Some(n) = cx.binds(s, j) else { return o }; let mut ns = vec![]; let mut u = c.clone(); while ns.len() < n { let L(y, d) = &u.clone().n else { break }; ns.push(*y); u = d.clone() } if ns.len() < n { return o } let z = fresh(x); q.push(lams(&ns, lam(z, sub(&u, x, &v(z))))) } o.push(app(case(s.clone(), q), e.clone())) } } }
    // a loop started where its function is bound: [(\s [s s a]) F] with the argument outside, and back
    if let Some((x, e, b)) = moves::un_let(t) { if let A(g, a) = &b.n { if occurs(x, a) == 0 { o.push(app(let_(x, e.clone(), g.clone()), a.clone())) } } } if let A(g, a) = &t.n { if let Some((x, e, b)) = moves::un_let(g) { o.push(let_(x, e, app(b, a.clone()))) } }
    o
}
/// how many names branch j of a case binds; where the kind of its value isn't known, the lambdas that are there (the tests decide)
fn names(cx: &Cx, s: &T, j: usize, bs: &[T]) -> Option<usize> { cx.binds(s, j).or_else(|| if bs.len() == 1 { let mut n = 0; let mut u = bs[0].clone(); while let (L(_, b), true) = (&u.clone().n, n < 2) { n += 1; u = b.clone() } if n == 2 { Some(2) } else { None } } else { None }) }
/// \r. T with r named only to be passed on at the ends: every end becomes a function of it instead (case L (\a r. case T [f r] u)  ->  case L (\a. case T f (\_ u)))
fn give(t: &T, r: u32, cx: &Cx, d: u32) -> Option<T> {
    if is_err(t) { return Some(t.clone()) } if d > 12 { return None }
    match &t.n {
        A(f, a) if matches!(a.n, V(y) if y == r) && occurs(r, f) == 0 => Some(f.clone()),
        C(s, bs) if occurs(r, s) == 0 => { let mut q = vec![]; for (j, b) in bs.iter().enumerate() { let n = names(cx, s, j, bs)?; let mut ns = vec![]; let mut u = b.clone(); while ns.len() < n { let L(y, c) = &u.clone().n else { break }; ns.push(*y); u = c.clone() }
            if ns.len() < n { if is_err(&u) { q.push(err()); continue } if occurs(r, &u) > 0 { return None } while ns.len() < n { let y = fresh(0); ns.push(y); u = app(u, v(y)) } } q.push(lams(&ns, give(&u, r, cx, d + 1)?)) } Some(case(s.clone(), q)) }
        A(f, e) => { if let L(x, b) = &f.n { if occurs(r, e) == 0 { return Some(app(lam(*x, give(b, r, cx, d + 1)?), e.clone())) } } let z = fresh(r); Some(lam(z, sub(t, r, &v(z)))) }
        _ => { let z = fresh(r); Some(lam(z, sub(t, r, &v(z)))) }
    }
}
fn pass(ns: &[T], root: &T, cx: &Cx, em: Em) { for (i, t) in ns.iter().enumerate() { if let L(r, b) = &t.n { let n = occurs(*r, b); if n > 0 && n < 5 && (matches!(b.n, C(..)) || matches!(&b.n, A(f, _) if matches!(f.n, L(..)))) { if let Some(u) = give(b, *r, cx, 0) { em(put(root, i as u32, &u), "pass") } } } } }
/// every call [f a.. LIST] with n arguments becomes (case LIST [f a..]); None if f is used in another way
fn recall(t: &T, f: u32, n: usize, own: bool) -> Option<T> {
    if occurs(f, t) == 0 { return Some(t.clone()) } let (h, a) = crate::gen::spine(t);
    if matches!(h.n, V(y) if y == f) { if a.len() < n - 1 || a.len() == n - 1 && a.is_empty() { return None } let mut g = h.clone(); let mut q = vec![]; for (j, x) in a.iter().enumerate() { q.push(if j == 0 && matches!(x.n, V(y) if y == f) { x.clone() } else { recall(x, f, n, own)? }) }
        for x in &q[..n - 1] { g = app(g, x.clone()) } if q.len() < n { let z = fresh(0); return Some(lam(z, case(v(z), vec![g]))) } g = case(q[n - 1].clone(), vec![g]); for x in &q[n..] { g = app(g, x.clone()) } return Some(g) }
    match &t.n { V(_) => None, _ => { let mut k = vec![]; for x in kids(t) { k.push(recall(&x, f, n, own)?) } Some(with(t, k)) } }
}
/// a loop that opens its list first, (\s l. case l B), is called by case itself: (\s. B), with case LIST [s s] for [s s LIST]
fn caseloop(ns: &[T], root: &T, em: Em) {
    for (i, t) in ns.iter().enumerate() { if let Some((x, e, b)) = moves::un_let(t) { let mut ps = vec![]; let mut u = e.clone(); while let L(y, c) = &u.clone().n { ps.push(*y); u = c.clone() } if ps.len() < 2 { continue }
        let l = ps.pop().unwrap(); if let C(s, bs) = &u.n { if bs.len() != 1 || !matches!(s.n, V(y) if y == l) || occurs(l, &bs[0]) > 0 { continue } let n = ps.len() + 1;
            if let (Some(f), Some(b)) = (recall(&bs[0], ps[0], n, true), recall(&b, x, n, false)) { em(put(root, i as u32, &let_(x, lams(&ps, f), b)), "caseloop") } } } }
}
/// the loop's own name as its last argument: (case L [s s]) with s = (\\s a r. B)  ->  [(case L s) s] with s = (\\a r s. B), and back. None if s is used in another way
fn turn(t: &T, f: u32, last: bool) -> Option<T> {
    if occurs(f, t) == 0 { return Some(t.clone()) } let me = |x: &T| matches!(x.n, V(y) if y == f); let own = |x: &T| if let A(g, a) = &x.n { me(g) && me(a) } else { false };
    if last { if let C(s, bs) = &t.n { if bs.len() == 1 && own(&bs[0]) { return Some(app(case(turn(s, f, last)?, vec![v(f)]), v(f))) } } }
    else if let A(g, a) = &t.n { if me(a) { if let C(s, bs) = &g.n { if bs.len() == 1 && me(&bs[0]) { return Some(case(turn(s, f, last)?, vec![app(v(f), v(f))])) } } } }
    if me(t) { return None } let mut k = vec![]; for x in kids(t) { k.push(turn(&x, f, last)?) } Some(with(t, k))
}
fn selflast(ns: &[T], root: &T, em: Em) {
    for (i, t) in ns.iter().enumerate() { if let Some((x, e, b)) = moves::un_let(t) { let mut ps = vec![]; let mut u = e.clone(); while ps.len() < 3 { let L(y, c) = &u.clone().n else { break }; ps.push(*y); u = c.clone() } if ps.is_empty() { continue }
        let mut q = ps.clone(); let mut w = u.clone(); while q.len() < 3 { let y = fresh(0); q.push(y); w = app(w, v(y)) }
        if let (Some(f), Some(b)) = (turn(&w, q[0], true), turn(&b, x, true)) { em(put(root, i as u32, &let_(x, lams(&[q[1], q[2], q[0]], f), b)), "selflast") }
        if ps.len() == 3 { if let (Some(f), Some(b)) = (turn(&u, ps[2], false), turn(&b, x, false)) { em(put(root, i as u32, &let_(x, lams(&[ps[2], ps[0], ps[1]], f), b)), "selffirst") } } } }
}
/// a chain of openings and checks with one way out, CHAIN[K[u]], where only u reads what the chain names: K goes outside, K[CHAIN[u]], so that the chain hands u's value over by itself
fn lift(ns: &[T], root: &T, cx: &Cx, em: Em) {
    for (i, t) in ns.iter().enumerate() { if !matches!(t.n, C(..)) { continue }
        let mut path = 0u32; let mut cur = t.clone(); let mut bound: Vec<u32> = vec![];
        for _ in 0..8 { // one link further along the chain
            let nx = match &cur.n { C(s, bs) => { let live: Vec<usize> = (0..bs.len()).filter(|&j| !is_err(&bs[j])).collect(); if live.len() != 1 { None } else { let j = live[0]; let mut o = 1 + s.sz + bs[..j].iter().map(|b| b.sz).sum::<u32>(); let mut u = bs[j].clone(); let n = names(cx, s, j, bs); let Some(n) = n else { break }; let mut k = 0; while k < n { let L(y, c) = &u.clone().n else { break }; bound.push(*y); u = c.clone(); o += 1; k += 1 } if k < n { None } else { Some((o, u)) } } }
                A(f, _) => if let L(x, b) = &f.n { bound.push(*x); Some((2, b.clone())) } else { None }, _ => None };
            let Some((o, u)) = nx else { break }; path += o; cur = u;
            // the smallest part of the end that holds everything that reads the chain's names, and the parts round it
            let reads = |z: &T| bound.iter().map(|x| occurs(*x, z)).sum::<u32>(); let tot = reads(&cur); if tot == 0 { continue } let mut at_ = vec![(0u32, cur.clone())];
            loop { let (o, z) = at_.last().unwrap().clone(); let mut j = o + 1; let mut nx = None; for k in kids(&z) { if reads(&k) == tot { nx = Some((j, k)); break } j += k.sz } match nx { Some(x) => at_.push(x), None => break } }
            for (o, u) in at_.iter().skip(1).rev().take(5) { let w = put(root, i as u32, &put(&cur, *o, &put(t, path, u))); em(w.clone(), "lift");
                // and the last name is handed on at once
                let j0 = i as u32 + *o; for j in j0..j0 + path { if let L(r, b) = &at(&w, j, &mut vec![]).n { let n = occurs(*r, b); if n == 0 || n > 3 { continue } if let Some(q) = give(b, *r, cx, 0) { em(put(&w, j, &q), "liftpass") } } } }
        } }
}
/// two variables of one scope that always held the same value: one stands for the other (values seen in the traces)
fn alias(root: &T, cx: &Cx, em: Em) { for (x, y) in cx.same.iter() { em(sub_in(root, *x, *y), "alias"); em(sub_in(root, *y, *x), "alias") } }
/// y written for x wherever y is in scope
fn sub_in(t: &T, x: u32, y: u32) -> T { fn go(t: &T, x: u32, y: u32, on: bool) -> T { match &t.n { V(z) if on && *z == x => v(y), L(z, b) => { let r = go(b, x, y, on || *z == y); if std::rc::Rc::ptr_eq(&r, b) { t.clone() } else { lam(*z, r) } } _ => map(t, &mut |k| go(k, x, y, on)) } } go(t, x, y, false) }
pub fn all(root: &T, cx: &Cx, em: Em) {
    let ns = nodes(root); share(root, &ns, em); unloop(root, &ns, em); helpers(root, &ns, em); alias(root, cx, em); pass(&ns, root, cx, em); caseloop(&ns, root, em); selflast(&ns, root, em); lift(&ns, root, cx, em);
    for (i, t) in ns.iter().enumerate().skip(1) { for u in idioms(t, cx) { em(put(root, i as u32, &u), "idiom") } }
}

/// one group of these, picked by g
pub fn part(root: &T, cx: &Cx, r: &mut moves::Rng, em: Em, g: usize) {
    let ns = nodes(root);
    match g { 0 => share(root, &ns, em), 1 => unloop(root, &ns, em), 2 => helpers(root, &ns, em), 3 => alias(root, cx, em), 4 => pass(&ns, root, cx, em), 5 => caseloop(&ns, root, em), 6 => selflast(&ns, root, em), 7 | 8 => lift(&ns, root, cx, em),
        _ => { let lo = 1 + r.n(ns.len() - 1); for i in lo..(lo + 25).min(ns.len()) { for u in idioms(&ns[i], cx) { em(put(root, i as u32, &u), "idiom") } } } }
}
