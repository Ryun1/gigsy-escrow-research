//! Moves over the whole program at once: the opener's convention, guards that move anywhere, one-entry checks in every form, loops back to taking their list as an argument.
use crate::term::{*, N::*, K as Kc}; use crate::{gen::{Cx, spine}, moves::{self, Rng}};
const SND: u8 = 19; const CHOOSE: u8 = 24; const NUL: u8 = 20;
type Em<'a> = &'a mut dyn FnMut(T, &'static str);
fn isv(t: &T, x: u32) -> bool { matches!(t.n, V(y) if y == x) }
fn isb(t: &T, b: u8) -> bool { matches!(t.n, B(y) if y == b) }
/// x opened, its first field and the rest handed to k, in one of three ways
fn opened(k: T, x: T, form: usize) -> T { let u = app(bi(UNC), x); match form { 0 => case(case(u, vec![bi(DROP)]), vec![k]), 1 => { let f = fresh(0); case(u, vec![lams(&[fresh(0), f], case(v(f), vec![k]))]) } _ => case(app(bi(SND), u), vec![k]) } }
/// Some(k, x) if t is any of these forms
fn open_of(t: &T) -> Option<(T, T)> { let C(s, bs) = &t.n else { return None }; if bs.len() != 1 { return None } let unc = |u: &T| if let A(f, x) = &u.n { if isb(f, UNC) { Some(x.clone()) } else { None } } else { None };
    if let C(u, d) = &s.n { if d.len() == 1 && isb(&d[0], DROP) { return unc(u).map(|x| (bs[0].clone(), x)) } } if let A(p, u) = &s.n { if isb(p, SND) { return unc(u).map(|x| (bs[0].clone(), x)) } }
    let x = unc(s)?; if let L(a, b) = &bs[0].n { if let L(f, c) = &b.n { if let C(z, ks) = &c.n { if isv(z, *f) && ks.len() == 1 && occurs(*f, &ks[0]) == 0 && occurs(*a, &ks[0]) == 0 { return Some((ks[0].clone(), x)) } } } } None }
/// every opener written out, then every opening (or most) folded into one new opener with the chosen convention
fn refold(root: &T, r: &mut Rng) -> Option<T> {
    let mut os: Vec<(u32, bool, T)> = vec![]; for (x, _, e) in crate::join::bindings(root) { if let L(a, b) = &e.n { if let L(c, d) = &b.n { if let Some((k, z)) = open_of(d) { if isv(&k, *a) && isv(&z, *c) { os.push((x, true, e.clone())) } else if isv(&k, *c) && isv(&z, *a) { os.push((x, false, e.clone())) } } } } }
    fn inl(t: &T, os: &[(u32, bool, T)], form: usize) -> T { let (h, a) = spine(t); if let V(y) = h.n { if let Some(o) = os.iter().find(|o| o.0 == y) { let a: Vec<T> = a.iter().map(|u| inl(u, os, form)).collect();
            return match a.len() { 0 => { let (k, x) = (fresh(0), fresh(0)); let b = opened(v(k), v(x), form); lams(&if o.1 { [k, x] } else { [x, k] }, b) } 1 => { let z = fresh(0); lam(z, if o.1 { opened(a[0].clone(), v(z), form) } else { opened(v(z), a[0].clone(), form) }) } _ => apps(if o.1 { opened(a[0].clone(), a[1].clone(), form) } else { opened(a[1].clone(), a[0].clone(), form) }, &a[2..]) } } }
        map(t, &mut |k| inl(k, os, form)) }
    let (form, form0, kx, keep) = (r.n(3).min(r.n(3)), r.n(2), r.p(0.75), if r.p(0.6) { 0.0 } else { 0.3 }); let mut u = root.clone(); if !os.is_empty() { u = inl(&u, &os, form0) }
    let o = fresh(base("o")); let mut n = 0;
    fn fold(t: &T, o: u32, kx: bool, keep: f64, r: &mut Rng, n: &mut u32) -> T {
        if let L(z, b) = &t.n { if let Some((k, x)) = open_of(b) { if kx && isv(&x, *z) && occurs(*z, &k) == 0 && !r.p(keep) { *n += 1; return app(v(o), fold(&k, o, kx, keep, r, n)) } } }
        if let Some((k, x)) = open_of(t) { if !r.p(keep) { *n += 1; let (k, x) = (fold(&k, o, kx, keep, r, n), fold(&x, o, kx, keep, r, n)); return if kx { apps(v(o), &[k, x]) } else { apps(v(o), &[x, k]) } } }
        map(t, &mut |k| fold(k, o, kx, keep, r, n)) }
    let b = fold(&u, o, kx, keep, r, &mut n); if n == 0 { return None } let (k, x) = (fresh(0), fresh(0)); let e = lams(&if kx { [k, x] } else { [x, k] }, opened(v(k), v(x), form)); Some(let_(o, e, b))
}
/// tests with one way on that names nothing: (place, test, branches, which one goes on)
fn guards(root: &T, cx: &Cx) -> Vec<(u32, T, usize, usize)> { let mut o = vec![]; for i in 1..root.sz { if let C(s, bs) = &at(root, i, &mut vec![]).n { let live: Vec<usize> = (0..bs.len()).filter(|&j| !is_err(&bs[j])).collect(); if live.len() == 1 && !matches!(s.n, S(..) | K(_)) && cx.binds(s, live[0]) == Some(0) { o.push((i, s.clone(), bs.len(), live[0])) } } } o }
fn wrap(s: &T, n: usize, j: usize, k: T) -> T { let mut b = vec![err(); n]; b[j] = k; case(s.clone(), b) }
/// the same test in every other form it has, when it asks for a map or a list with one entry
fn one_entry(s: &T, n: usize, j: usize) -> Option<T> { if n == 2 && j == 1 { if let A(f, m) = &s.n { if isb(f, TAIL) { return Some(m.clone()) } if isb(f, NUL) { if let C(m, b) = &m.n { if b.len() == 1 && isb(&b[0], TAIL) { return Some(m.clone()) } } } } if let C(m, b) = &s.n { if b.len() == 1 { if let L(x, c) = &b[0].n { if isb(c, NUL) { return Some(m.clone()) } if let L(y, d) = &c.n { if isv(d, *y) && x != y { return Some(m.clone()) } } } } } } None }
fn one_forms(m: &T, k: T, f: usize) -> T { match f { 0 => case(app(bi(TAIL), m.clone()), vec![err(), k]), 1 => case(m.clone(), vec![lam(fresh(0), app(k_wait(k), unit()))]), _ => case(case(m.clone(), vec![lam(fresh(0), bi(NUL))]), vec![err(), k]) } }
fn unit() -> T { mk(K(Kc::U)) }
fn k_wait(k: T) -> T { let y = fresh(0); lam(y, k) }
/// (case M (\ _ #chooseList)), given a list's head and tail: the head, if M has one entry
fn picker(t: &T) -> Option<T> { if let C(m, c) = &t.n { if c.len() == 1 { if let L(x, d) = &c[0].n { if isb(d, CHOOSE) && occurs(*x, d) == 0 { return Some(m.clone()) } } } } None }
#[allow(dead_code)] fn pick_of(t: &T) -> Option<(T, T)> { if let C(l, b) = &t.n { if b.len() == 1 { if let C(m, c) = &b[0].n { if c.len() == 1 { if let L(x, d) = &c[0].n { if isb(d, CHOOSE) && occurs(*x, d) == 0 { return Some((l.clone(), m.clone())) } } } } } } None }
fn hd(t: &T) -> bool { if let L(h, b) = &t.n { if let L(r, c) = &b.n { return isv(c, *h) && h != r } } false }
/// a test leaves its place and goes anywhere its names reach
fn relocate(root: &T, cx: &Cx, r: &mut Rng, em: Em) {
    let mut gs: Vec<(T, T, usize, usize)> = guards(root, cx).into_iter().map(|(i, s, n, j)| { let t = at(root, i, &mut vec![]); let C(_, b) = &t.n else { unreachable!() }; (put(root, i, &b[j]), s, n, j) }).collect();
    for i in 1..root.sz { if let Some(m) = picker(&at(root, i, &mut vec![])) { let q = app(bi(TAIL), m); for _ in 0..3 { let h = fresh(0); gs.push((crate::gen::norm(&put(root, i, &lams(&[h, fresh(0)], v(h))), cx), q.clone(), 2, 1)) } } }
    if gs.is_empty() { return } let (u, s, n, j) = gs.swap_remove(r.n(gs.len())); let need = free(&s); let one = one_entry(&s, n, j);
    let mut ps = vec![]; let mut hs = vec![]; for i in 1..u.sz { let mut sc = vec![]; let t = at(&u, i, &mut sc); if !need.iter().all(|x| sc.contains(x)) || matches!(t.n, B(_) | L(..)) || is_err(&t) { continue } ps.push(i); if let A(f, _) = &t.n { if isb(f, HEAD) { hs.push(i) } } if let C(_, b) = &t.n { if b.len() == 1 && hd(&b[0]) { hs.push(i) } } }
    if let Some(m) = &one { for &i in &hs { let t = at(&u, i, &mut vec![]); if let C(l, _) = &t.n { em(put(&u, i, &case(l.clone(), vec![case(m.clone(), vec![lam(fresh(0), bi(CHOOSE))])])), "pick") } if let A(_, l) = &t.n { em(put(&u, i, &case(l.clone(), vec![case(m.clone(), vec![lam(fresh(0), bi(CHOOSE))])])), "pick") } } }
    if let Some(m) = &one { for i in 1..u.sz { let mut sc = vec![]; let t = at(&u, i, &mut sc); if hd(&t) && need.iter().all(|x| sc.contains(x)) { em(put(&u, i, &case(m.clone(), vec![lam(fresh(0), bi(CHOOSE))])), "pick") } } }
    for _ in 0..12 { if ps.is_empty() { return } let i = ps.swap_remove(r.n(ps.len())); let t = at(&u, i, &mut vec![]); em(put(&u, i, &match &one { Some(m) if r.p(0.4) => one_forms(m, t, [0, 0, 2][r.n(3)]), _ => wrap(&s, n, j, t) }), "relocate") }
}
/// (\s a.. h t. B) called by (case L [s s a..]) goes back to (\s a.. l. case l (\h t. B)) called by [s s a.. L]
fn uncase(t: &T, f: u32, me: bool, m: &mut Option<usize>) -> Option<T> { if occurs(f, t) == 0 { return Some(t.clone()) }
    if let C(l, bs) = &t.n { if bs.len() == 1 { let (h, a) = spine(&bs[0]); if isv(&h, f) && a.len() >= 1 && isv(&a[0], f) { if *m.get_or_insert(a.len()) != a.len() { return None } let l = uncase(l, f, me, m)?; let mut q = vec![a[0].clone()]; for x in &a[1..] { q.push(uncase(x, f, me, m)?) } q.push(l); return Some(apps(h, &q)) } } }
    if isv(t, f) { return None } let mut k = vec![]; for x in kids(t) { k.push(uncase(&x, f, me, m)?) } Some(with(t, k)) }
fn uncaseloop(root: &T, em: Em) { for i in 0..root.sz { if let Some((x, e, b)) = moves::un_let(&at(root, i, &mut vec![])) { let L(s, _) = &e.n else { continue }; let mut m = None; let Some(b2) = uncase(&b, x, false, &mut m) else { continue }; let Some(k) = m else { continue }; let mut ps = vec![]; let mut u = e.clone(); while ps.len() < k { let L(y, c) = &u.clone().n else { break }; ps.push(*y); u = c.clone() } if ps.len() < k { continue }
    let Some(f) = uncase(&u, *s, true, &mut m) else { continue }; let l = fresh(0); ps.push(l); em(put(root, i, &let_(x, lams(&ps, case(v(l), vec![f])), b2)), "uncaseloop") } } }
/// [f K X] with K = (\ a b. B) goes round an outer part, or down to the smallest part that reads a or b. f is any helper that ends in one of its arguments
fn hoistf(root: &T, cx: &Cx, r: &mut Rng, em: Em) {
    let mut cs = vec![]; for i in 1..root.sz { let t = at(root, i, &mut vec![]); let (h, a) = spine(&t); if let V(f) = h.n { if let Some(&(j, m, p)) = cx.cont.get(&f) { if a.len() == m { cs.push((i, j, p)) } } } } if cs.is_empty() { return }
    for _ in 0..3 { let (i, j, p) = cs[r.n(cs.len())]; let t = at(root, i, &mut vec![]); let (h, a) = spine(&t); let mut ns = vec![]; let mut b = a[j].clone(); while ns.len() < p { if let L(x, c) = &b.clone().n { ns.push(*x); b = c.clone() } else { let y = fresh(0); ns.push(y); b = app(b, v(y)) } }
        let mut need = vec![]; for (z, x) in a.iter().enumerate() { if z != j { need.extend(free(x)) } } need.extend(free(&h)); let call = |b: T| { let mut q = a.clone(); q[j] = lams(&ns, b); apps(h.clone(), &q) };
        let mut anc = vec![]; let mut k = 0u32; let mut u = root.clone(); let mut sc: Vec<u32> = vec![]; while k != i { if k > 0 && need.iter().all(|x| sc.contains(x)) { anc.push((k, u.clone())) } if let L(x, _) = &u.n { sc.push(*x) } let mut z = k + 1; let mut nx = None; for c in kids(&u) { if i < z + c.sz { nx = Some(c); break } z += c.sz } k = z; u = nx.unwrap(); }
        for (k, u) in anc.iter().rev().take(16) { em(put(root, *k, &call(put(u, i - k, &b))), "hoistf") }
        let reads = |t: &T| ns.iter().map(|x| occurs(*x, t)).sum::<u32>(); let tot = reads(&b); if tot == 0 { continue } let mut u = b.clone(); let mut k = 0; loop { let mut z = k + 1; let mut nx = None; for c in kids(&u) { if reads(&c) == tot { nx = Some(c); break } z += c.sz } match nx { Some(c) => { k = z; u = c; if !matches!(u.n, V(_)) { em(put(root, i, &put(&b, k, &call(u.clone()))), "lowerf") } } None => break } }
        // two such calls, one inside the other's continuation, change places
        let (h2, a2) = spine(&b); if let V(f) = h2.n { if let Some(&(j2, m2, p2)) = cx.cont.get(&f) { if a2.len() == m2 && (0..m2).all(|z| z == j2 || reads(&a2[z]) == 0) && reads(&h2) == 0 { let mut ms = vec![]; let mut c = a2[j2].clone(); while ms.len() < p2 { if let L(x, d) = &c.clone().n { ms.push(*x); c = d.clone() } else { let y = fresh(0); ms.push(y); c = app(c, v(y)) } } let mut q = a2.clone(); q[j2] = lams(&ms, call(c)); em(put(root, i, &apps(h2.clone(), &q)), "nestf") } } } }
}
pub fn all(root: &T, cx: &Cx, r: &mut Rng, em: Em) {
    match r.n(11) { 8..=10 => hoistf(root, cx, r, em), 0 | 1 => for _ in 0..3 { if let Some(u) = refold(root, r) { em(u, "refold") } }, 2..=5 => relocate(root, cx, r, em), 6 => uncaseloop(root, em),
        _ => { for i in 1..root.sz { let t = at(root, i, &mut vec![]); let (h, a) = spine(&t); if a.len() >= 3 && !matches!(h.n, L(..)) { em(put(root, i, &case(mk(S(0, a.clone())), vec![h])), "tuple") } if let C(s, b) = &t.n { if let (S(0, es), 1) = (&s.n, b.len()) { em(put(root, i, &apps(b[0].clone(), es)), "untuple") } }
            // one opening said another way
            if let C(s, b) = &t.n { if let A(f, _) = &s.n { if isb(f, UNC) && b.len() == 1 { if isb(&b[0], DROP) { let y = fresh(0); em(put(root, i, &case(s.clone(), vec![lam(fresh(0), lam(y, v(y)))])), "drop") } else if let L(a, c) = &b[0].n { if occurs(*a, c) == 0 { em(put(root, i, &app(c.clone(), case(s.clone(), vec![bi(DROP)]))), "drop") } } } } } } } }
}
