//! breed: exchange of parts between right programs. Copied from x-f4d10f/arch/micro/pairs (micro, named, price); cross.rs is new.
//! breed grade CASES LIB.tsv OUT.tsv      LIB: the program is the last tab field. OUT: price bits run wrong steps, then the line. Refusers of a scored transaction are left out.
//! breed breed CASES RECIPIENTS.tsv DONORS.tsv TARGET OUT.tsv [--secs 500] [--slack 40] [--fbits 160] [--loose 0] [--local 1] [--same 3]
#[allow(dead_code)] mod data; #[allow(dead_code)] mod eval; #[allow(dead_code)] mod moves; #[allow(dead_code)] mod term; #[allow(dead_code)] mod gen; #[allow(dead_code)] mod join; #[allow(dead_code)] mod more; mod cross;
use data::*; use eval::*; use gen::*; use term::{*, N::*}; use std::collections::HashMap;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(cross::go).unwrap().join().unwrap() }
pub fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
pub fn bytes(b: u32) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 }
/// the exact price, or None when a scored transaction is refused or it's over the cap
pub fn price(m: &mut M, c: &Code, aw: &[&Group], by: f64, cap: f64) -> Option<f64> { let n = aw.len() as f64; let (mut a, mut z) = (0u64, 0u64); for g in aw { for &x in &g.runs { if !m.run(c, x) { return None } a += 100 + m.mem + 100 * (m.steps as u64 + 2); z += 100 + m.cpu + 16000 * (m.steps as u64 + 2); if by + (a as f64 * 0.0577 + z as f64 * 0.0000721) / n > cap + 0.1 { return None } } } let p = by + (a as f64 / n).round() * 0.0577 + (z as f64 / n).round() * 0.0000721; if p > cap { None } else { Some(p) } }
pub fn kc(k: term::K) -> T { mk(K(k)) }
pub fn leaves(sc: &[u32]) -> Vec<T> { let mut o: Vec<T> = sc.iter().map(|x| v(*x)).collect(); o.extend((0..35u8).map(bi)); o.extend([kc(term::K::U), kc(term::K::B(true)), kc(term::K::B(false)), kc(term::K::Nil), kc(term::K::Y(vec![]))]); o.extend((-1..11).map(|i| kc(term::K::I(i)))); o.push(err()); o }
pub fn cmp2(t: &T) -> Option<(u8, T, T)> { if let A(f, b) = &t.n { if let A(g, a) = &f.n { if let B(o) = g.n { return Some((o, a.clone(), b.clone())) } } } None }
/// every micro change of a program
pub fn micro(root: &T, em: &mut dyn FnMut(T, String)) {
    for i in 0..root.sz { let mut sc = vec![]; let t = at(root, i, &mut sc); let mut e = |u: T, l: &str| em(put(root, i, &u), format!("{l}@{i}"));
        if t.sz == 1 { for l in leaves(&sc) { if !eq(&l, &t) { e(l, "leaf") } } }
        else if t.sz <= 6 { for l in leaves(&sc) { if !matches!(l.n, B(_)) { e(l, "part") } } for b in [0u8, 1, 24, 23, 7] { e(bi(b), "part") } }
        for b in [0u8, 1, 2, 3, 4, 5, 13, 14, 15, 18, 19, 20, 25] { if t.sz > 1 || matches!(t.n, V(_)) { e(app(bi(b), t.clone()), "wrap") } }
        for x in &sc { if t.sz > 1 { e(app(t.clone(), v(*x)), "give") } }
        for k in 0..3 { e(lams(&(0..=k).map(|_| fresh(0)).collect::<Vec<_>>(), t.clone()), "lam") }
        match &t.n {
            A(f, x) => { e(x.clone(), "arg"); e(f.clone(), "fun"); e(case(x.clone(), vec![f.clone()]), "flip"); e(app(x.clone(), f.clone()), "turn");
                if let A(g, y) = &f.n { e(app(app(g.clone(), x.clone()), y.clone()), "swap"); if let A(h, z) = &g.n { e(app(app(app(h.clone(), x.clone()), y.clone()), z.clone()), "swap3"); e(app(app(app(h.clone(), y.clone()), z.clone()), x.clone()), "swap3") } }
                if let B(0) = f.n { let (a, b) = (fresh(0), fresh(0)); e(case(x.clone(), vec![lams(&[a, b], v(a))]), "head"); }
                if let B(1) = f.n { let (a, b) = (fresh(0), fresh(0)); e(case(x.clone(), vec![lams(&[a, b], v(b))]), "tail"); let z = fresh(0); let _ = z; e(app(app(bi(7), kc(term::K::I(1))), x.clone()), "tail") }
                if let Some((7, n, l)) = cmp2(&t) { if let K(term::K::I(k)) = n.n { if k > 0 { let (a, b) = (fresh(0), fresh(0)); let d = |z: T| if k == 1 { z } else { app(app(bi(7), kc(term::K::I(k - 1))), z) }; e(case(l.clone(), vec![lams(&[a, b], d(v(b)))]), "drop"); e(d(app(bi(1), l.clone())), "drop"); e(app(bi(1), d(l.clone())), "drop"); if k > 1 { e(case(l.clone(), vec![lam(a, app(bi(7), kc(term::K::I(k - 1))))]), "drop") } } } }
            }
            L(_, b) => { e(b.clone(), "unlam"); if let L(y, c) = &b.n { if let L(x, _) = &t.n { e(lam(*y, lam(*x, c.clone())), "lamswap") } } }
            C(s, bs) => { for (j, b) in bs.iter().enumerate() { e(b.clone(), "branch"); let mut q = bs.clone(); q.remove(j); if !q.is_empty() { e(case(s.clone(), q), "cut") } } e(s.clone(), "scrut");
                if bs.len() == 2 { e(case(s.clone(), vec![bs[1].clone(), bs[0].clone()]), "branches"); e(app(app(app(bi(23), s.clone()), bs[1].clone()), bs[0].clone()), "ite"); e(app(app(app(bi(24), s.clone()), bs[1].clone()), bs[0].clone()), "choose") }
                if bs.len() == 1 { e(app(bs[0].clone(), s.clone()), "unflip"); e(case(s.clone(), vec![err(), bs[0].clone()]), "second"); e(case(s.clone(), vec![bs[0].clone(), kc(term::K::U)]), "nilunit");
                    // the pair opening against the drop by tag
                    let (h, a) = spine(s); if matches!(h.n, B(2)) && a.len() == 1 && matches!(bs[0].n, B(7)) { let (p, q) = (fresh(0), fresh(0)); e(case(s.clone(), vec![lams(&[p, q], v(q))]), "pair") } }
                // comparisons: both orders, both kinds, both branch orders
                if let Some((o, a, b)) = cmp2(s) { let fam: &[u8] = match o { 10 | 11 | 12 | 27 => &[10, 11, 12, 27], 6 | 21 | 28 | 29 => &[6, 21, 28, 29], _ => &[] };
                    let mut br = vec![bs.clone()]; if bs.len() == 2 { br.push(vec![bs[1].clone(), bs[0].clone()]) } if bs.len() == 1 { br.push(vec![err(), bs[0].clone()]) }
                    for &p in fam { for (x, y) in [(&a, &b), (&b, &a)] { for q in &br { e(case(app(app(bi(p), x.clone()), y.clone()), q.clone()), "compare") } } } }
                // the scrutinee is a case itself: its branches go outside
                if let C(s2, b2) = &s.n { if b2.len() == 1 && bs.len() == 1 { if let L(x, b) = &b2[0].n { if let L(y, c) = &b.n { e(case(s2.clone(), vec![lam(*x, lam(*y, case(c.clone(), bs.clone())))]), "inward") } } }
                    if b2.len() == 1 && matches!(b2[0].n, B(7)) && bs.len() == 1 { let (p, q) = (fresh(0), fresh(0)); e(case(s2.clone(), vec![lams(&[p, q], case(v(q), bs.clone()))]), "pair") } }
            }
            _ => {}
        }
        // three or more arguments at once: (case (constr 0 a b c) f) for [f a b c]
        { let (h, a) = spine(&t); for n in 2..=a.len() { let k = a.len() - n; let q = apps(h.clone(), &a[..k]); e(case(mk(S(0, a[k..].to_vec())), vec![q]), "constr") } }
        if let C(q, bs) = &t.n { if let S(0, xs) = &q.n { if bs.len() == 1 { e(apps(bs[0].clone(), xs), "unconstr") } } }
        // beta and names
        if let Some((x, d, b)) = moves::un_let(&t) { e(sub(&b, x, &d), "inline") }
    }
}
/// every repeated part (a builtin with its forces, a constant, a small term) bound to a name, at every place that holds two or more of it
pub fn named(root: &T, em: &mut dyn FnMut(T, String)) {
    let mut reps: Vec<T> = vec![]; for i in 0..root.sz { let t = at(root, i, &mut vec![]); if t.sz > 10 || matches!(t.n, V(_) | E) { continue } if t.sz == 1 && !matches!(&t.n, B(b) if FO[*b as usize] > 0) && !matches!(&t.n, K(_)) { continue } if reps.iter().any(|r| eq(r, &t)) { continue } let mut n = 0; moves::each(root, &mut |u| n += eq(u, &t) as u32); if n >= 2 { reps.push(t) } }
    for r in &reps { let fvs = free(r); for i in 0..root.sz { let mut sc = vec![]; let t = at(root, i, &mut sc); if t.sz <= 2 * r.sz || !fvs.iter().all(|x| sc.contains(x)) { continue } let mut n = 0; moves::each(&t, &mut |u| n += eq(u, r) as u32); if n < 2 { continue }
        let x = fresh(base("c")); let b = moves::repl(&t, &mut |u| if eq(u, r) { Some(v(x)) } else { None }); em(put(root, i, &app(lam(x, b.clone()), r.clone())), format!("bind@{i}"));
        // the name goes into a function that's bound here already: one application less to write when its argument can carry it
        if let A(f, a) = &t.n { if let L(y, c) = &f.n { let g = |u: &T| moves::repl(u, &mut |u| if eq(u, r) { Some(v(x)) } else { None }); em(put(root, i, &app(app(lam(x, lam(*y, g(c))), r.clone()), a.clone())), format!("bind2@{i}")) } } } }
}
pub fn context(t: &T, c: &Code, m: &mut M, ps: &[u32]) -> Cx {
    let nm: HashMap<u32, u32> = c.nm.iter().cloned().collect(); let mut k = HashMap::new(); let mut vals: HashMap<u32, Vec<(u32, u64)>> = HashMap::new();
    for (z, &x) in ps.iter().enumerate() { m.tr = Some(vec![]); m.run(c, x); for (b, h, kd) in m.tr.take().unwrap() { if let Some(v) = nm.get(&b) { k.entry(*v).or_insert(kd); if kd < 10 { vals.entry(*v).or_default().push((z as u32, h)) } } } } m.tr = None;
    let mut cx = Cx::new(t, k); let mut o: Vec<(&u32, &Vec<(u32, u64)>)> = vals.iter().collect(); o.sort(); for (i, a) in o.iter().enumerate() { for b in &o[i + 1..] { if a.1 == b.1 { cx.same.push((*a.0, *b.0)) } } } cx.same.truncate(40); cx.learn(t); cx
}
