//! pairs CASES FILE.tok TARGET MODE [--secs 50] [--part k/n] [--slack 14] [--show 30]
//! MODE one: every single change. two: every pair, micro then micro. mix: every whole move (lab's gen.rs), then every micro change or whole move. flat: spread out over all right programs under price + slack.
//! A program counts when it's right on every transaction of the CASES file; the price is the judge's before rounding up (mem and cpu averages rounded, as judge.mjs does).
#[allow(dead_code)] mod data; #[allow(dead_code)] mod eval; #[allow(dead_code)] mod moves; #[allow(dead_code)] mod term; #[allow(dead_code)] mod gen; #[allow(dead_code)] mod join; #[allow(dead_code)] mod more;
use data::*; use eval::*; use gen::*; use term::{*, N::*}; use std::collections::{HashMap, HashSet}; use std::time::Instant;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(go).unwrap().join().unwrap() }
fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
fn bytes(b: u32) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 }
/// the exact price, or None when a scored transaction is refused or it's over the cap
fn price(m: &mut M, c: &Code, aw: &[&Group], by: f64, cap: f64) -> Option<f64> { let n = aw.len() as f64; let (mut a, mut z) = (0u64, 0u64); for g in aw { for &x in &g.runs { if !m.run(c, x) { return None } a += 100 + m.mem + 100 * (m.steps as u64 + 2); z += 100 + m.cpu + 16000 * (m.steps as u64 + 2); if by + (a as f64 * 0.0577 + z as f64 * 0.0000721) / n > cap + 0.1 { return None } } } let p = by + (a as f64 / n).round() * 0.0577 + (z as f64 / n).round() * 0.0000721; if p > cap { None } else { Some(p) } }
fn kc(k: term::K) -> T { mk(K(k)) }
fn leaves(sc: &[u32]) -> Vec<T> { let mut o: Vec<T> = sc.iter().map(|x| v(*x)).collect(); o.extend((0..35u8).map(bi)); o.extend([kc(term::K::U), kc(term::K::B(true)), kc(term::K::B(false)), kc(term::K::Nil), kc(term::K::Y(vec![]))]); o.extend((-1..11).map(|i| kc(term::K::I(i)))); o.push(err()); o }
fn cmp2(t: &T) -> Option<(u8, T, T)> { if let A(f, b) = &t.n { if let A(g, a) = &f.n { if let B(o) = g.n { return Some((o, a.clone(), b.clone())) } } } None }
/// every micro change of a program
fn micro(root: &T, em: &mut dyn FnMut(T, String)) {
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
fn named(root: &T, em: &mut dyn FnMut(T, String)) {
    let mut reps: Vec<T> = vec![]; for i in 0..root.sz { let t = at(root, i, &mut vec![]); if t.sz > 10 || matches!(t.n, V(_) | E) { continue } if t.sz == 1 && !matches!(&t.n, B(b) if FO[*b as usize] > 0) && !matches!(&t.n, K(_)) { continue } if reps.iter().any(|r| eq(r, &t)) { continue } let mut n = 0; moves::each(root, &mut |u| n += eq(u, &t) as u32); if n >= 2 { reps.push(t) } }
    for r in &reps { let fvs = free(r); for i in 0..root.sz { let mut sc = vec![]; let t = at(root, i, &mut sc); if t.sz <= 2 * r.sz || !fvs.iter().all(|x| sc.contains(x)) { continue } let mut n = 0; moves::each(&t, &mut |u| n += eq(u, r) as u32); if n < 2 { continue }
        let x = fresh(base("c")); let b = moves::repl(&t, &mut |u| if eq(u, r) { Some(v(x)) } else { None }); em(put(root, i, &app(lam(x, b.clone()), r.clone())), format!("bind@{i}"));
        // the name goes into a function that's bound here already: one application less to write when its argument can carry it
        if let A(f, a) = &t.n { if let L(y, c) = &f.n { let g = |u: &T| moves::repl(u, &mut |u| if eq(u, r) { Some(v(x)) } else { None }); em(put(root, i, &app(app(lam(x, lam(*y, g(c))), r.clone()), a.clone())), format!("bind2@{i}")) } } } }
}
fn context(t: &T, c: &Code, m: &mut M, ps: &[u32]) -> Cx {
    let nm: HashMap<u32, u32> = c.nm.iter().cloned().collect(); let mut k = HashMap::new(); let mut vals: HashMap<u32, Vec<(u32, u64)>> = HashMap::new();
    for (z, &x) in ps.iter().enumerate() { m.tr = Some(vec![]); m.run(c, x); for (b, h, kd) in m.tr.take().unwrap() { if let Some(v) = nm.get(&b) { k.entry(*v).or_insert(kd); if kd < 10 { vals.entry(*v).or_default().push((z as u32, h)) } } } } m.tr = None;
    let mut cx = Cx::new(t, k); let mut o: Vec<(&u32, &Vec<(u32, u64)>)> = vals.iter().collect(); o.sort(); for (i, a) in o.iter().enumerate() { for b in &o[i + 1..] { if a.1 == b.1 { cx.same.push((*a.0, *b.0)) } } } cx.same.truncate(40); cx.learn(t); cx
}
fn go() {
    let a: Vec<String> = std::env::args().collect(); let opt = |s: &str, d: &str| a.iter().position(|x| x == s).map_or(d.to_string(), |i| a[i + 1].clone());
    let target: f64 = a[3].parse().unwrap(); let mode = a[4].as_str(); let secs: f64 = opt("--secs", "50").parse().unwrap(); let slack: f64 = opt("--slack", "14").parse().unwrap(); let nshow: usize = opt("--show", "30").parse().unwrap(); let part = opt("--part", "0/1"); let (pk, pn): (usize, usize) = { let (x, y) = part.split_once('/').unwrap(); (x.parse().unwrap(), y.parse().unwrap()) };
    let mut db = Db::default(); db.byte(b""); let mut gs: Vec<Group> = vec![]; db.load(&a[1], &mut gs); base("v"); let t = read(std::fs::read_to_string(&a[2]).unwrap().trim());
    moves::each(&t, &mut |u| match &u.n { K(term::K::Y(y)) => { db.byte(y); } K(term::K::D(y)) => db.constant(y), _ => {} }); db.constant(&[0xd8, 0x79, 0x80]); db.hashes(); let db: &'static Db = Box::leak(Box::new(db));
    let mut r = moves::Rng(12345); for i in (1..gs.len()).rev() { let j = r.n(i + 1); gs.swap(i, j) }
    let aw: Vec<&Group> = gs.iter().filter(|g| g.set == 0).collect(); let yes: Vec<usize> = gs.iter().enumerate().filter(|(_, g)| g.set == 1).map(|x| x.0).take(12).collect(); let mut m = M::new(db); let mut kill: Vec<usize> = yes.clone(); kill.extend(0..gs.len().min(300));
    let trace: Vec<u32> = aw.iter().take(3).flat_map(|g| g.runs.clone()).chain(yes.iter().take(4).flat_map(|&k| gs[k].runs.clone())).take(12).collect();
    let t = uniq(&t, &mut vec![]); let c0 = compile(&t, db).unwrap(); let b0 = bits(&t, 24); let p0 = price(&mut m, &c0, &aw, bytes(b0), 1e9).expect("refuses a scored transaction"); let st0 = m.steps; let w0 = gs.iter().filter(|g| !ok(&mut m, &c0, g)).count();
    println!("start {p0:.3}, {b0} bits, {} free, {w0} wrong of {}; target {target}", 7 - b0 % 8, gs.len()); let t0 = Instant::now(); m.max = 3 * st0 + 200;
    let cap = if mode == "flat" { p0 + slack } else if mode == "one" { p0 + slack } else { target }; let mut seen: HashSet<u64> = HashSet::new(); seen.insert(hash(&t, &mut vec![])); let (mut made, mut cheap) = (0u64, 0u64); let mut hits: Vec<(f64, u32, String, T)> = vec![]; let mut full = true;
    macro_rules! test { ($u:expr, $h:expr) => {{ let u: &T = $u; made += 1; let b = bits(u, 24); let mut res: Option<f64> = None; if bytes(b) + 0.35 * (p0 - bytes(b0)) < cap { if let Some(c) = compile(u, db) { if let Some(p) = price(&mut m, &c, &aw, bytes(b), cap) { cheap += 1;
        let mut good = true; for z in 0..kill.len() { let q = kill[z]; if !ok(&mut m, &c, &gs[q]) { good = false; if z > 8 { let x = kill.remove(z); kill.insert(z / 3, x) } break } }
        if good { if let Some(k) = (0..gs.len()).find(|&k| !ok(&mut m, &c, &gs[k])) { good = false; kill.insert(0, k); if kill.len() > 700 { kill.pop(); } } }
        if good { res = Some(p); hits.push((p, b, $h, u.clone())); if p <= target { println!("  HIT {p:.3} {b} bits [{}] {}", hits.last().unwrap().2, show(u)) } } } } } res }} }
    let mut first: Vec<(T, String)> = vec![]; micro(&t, &mut |u, l| first.push((u, l)));
    let cx = context(&t, &c0, &mut m, &trace); let mut whole: Vec<(T, String)> = vec![]; neighbours(&t, &cx, &mut moves::Rng(99), &mut |u, l| { whole.push((norm(&u, &cx), l.to_string())); whole.push((u, format!("{l}~"))); });
    let ded = |l: Vec<(T, String)>, seen: &mut HashSet<u64>| -> Vec<(T, String)> { l.into_iter().filter(|(u, _)| seen.insert(hash(u, &mut vec![]))).collect() }; named(&t, &mut |u, l| first.push((u, l))); let first = ded(first, &mut seen); let whole = ded(whole, &mut seen); println!("{} micro changes, {} whole moves", first.len(), whole.len());
    match mode {
        "one" => { for (u, l) in first.iter().chain(&whole) { test!(u, l.clone()); } }
        "two" | "mix" | "tab" => { let fam = |l: &str| !["leaf", "part", "wrap", "give", "lam"].contains(&l.split('@').next().unwrap()); let tab: Vec<(T, String)> = first.iter().filter(|x| fam(&x.1)).cloned().collect(); let src = if mode == "two" { &first } else if mode == "tab" { &tab } else { &whole }; let n = src.len(); let mut done = 0; for (z, (u, l)) in src.iter().enumerate() { if z % pn != pk { continue } if t0.elapsed().as_secs_f64() > secs { full = false; break } done += 1; let mut nx = vec![]; if bits(u, 24) > b0 + 60 { continue } micro(u, &mut |w, k| nx.push((w, k)));
                if mode == "mix" { if let Some(c) = compile(u, db) { let cx = context(u, &c, &mut m, &trace); neighbours(u, &cx, &mut moves::Rng(99), &mut |w, k| { nx.push((norm(&w, &cx), k.to_string())); nx.push((w, format!("{k}~"))) }) } }
                for (w, k) in nx { if !seen.insert(hash(&w, &mut vec![])) { continue } test!(&w, format!("{l} + {k}")); } } println!("{done} of {} first changes opened", n.div_ceil(pn)) }
        "flat" => { seen.clear(); seen.insert(hash(&t, &mut vec![])); let mut q: std::collections::BinaryHeap<(std::cmp::Reverse<i64>, usize)> = Default::default(); hits.push((p0, b0, String::new(), t.clone())); q.push((std::cmp::Reverse((p0 * 1000.) as i64), 0)); let mut n = 0; while let Some((_, z)) = q.pop() { if t0.elapsed().as_secs_f64() > secs { full = false; break } n += 1; let (u, l) = (uniq(&hits[z].3, &mut vec![]), hits[z].2.clone()); let mut nx = vec![]; micro(&u, &mut |w, k| nx.push((w, k))); let c = compile(&u, db).unwrap(); let cx = context(&u, &c, &mut m, &trace); named(&u, &mut |w, k| nx.push((w, k))); neighbours(&u, &cx, &mut moves::Rng(n), &mut |w, k| { nx.push((norm(&w, &cx), k.to_string())); nx.push((w, format!("{k}~"))) });
                for (w, k) in nx { if t0.elapsed().as_secs_f64() > secs + 5. { break } if !seen.insert(hash(&w, &mut vec![])) { continue } if let Some(p) = test!(&w, format!("{l} {k}")) { q.push((std::cmp::Reverse((p * 1000.) as i64), hits.len() - 1)); } } } println!("{n} programs opened, {} waiting", q.len()) }
        "smooth" => { let same: u32 = opt("--same", "12").parse().unwrap(); let sm = |b: u32| 5.5 * b as f64 + 120.0; let s0 = sm(b0) + p0 - bytes(b0); let cap = s0 + slack; seen.clear(); seen.insert(hash(&t, &mut vec![]));
            let mut q: std::collections::BinaryHeap<(std::cmp::Reverse<(u32, i64)>, usize)> = Default::default(); let mut all: Vec<(T, u32, f64, String)> = vec![(t.clone(), b0, s0, String::new())]; q.push((std::cmp::Reverse((0, 0)), 0)); let mut n = 0u64; let mut cls: HashMap<(u32, i64), u32> = HashMap::new(); let mut best: std::collections::BTreeMap<u32, (f64, usize)> = Default::default(); best.insert(b0, (s0, 0));
            while let Some((_, z)) = q.pop() { if t0.elapsed().as_secs_f64() > secs { full = false; break } n += 1; let u = uniq(&all[z].0, &mut vec![]); let l = all[z].3.clone(); let mut nx = vec![]; micro(&u, &mut |w, k| nx.push((w, k))); let c = compile(&u, db).unwrap(); let cx = context(&u, &c, &mut m, &trace); named(&u, &mut |w, k| nx.push((w, k))); neighbours(&u, &cx, &mut moves::Rng(n), &mut |w, k| { nx.push((norm(&w, &cx), k.to_string())); nx.push((w, format!("{k}~"))) });
                for (w, k) in nx { if t0.elapsed().as_secs_f64() > secs + 5. { break } if !seen.insert(hash(&w, &mut vec![])) { continue } made += 1; let b = bits(&w, 24); if sm(b) + 0.5 * (p0 - bytes(b0)) > cap { continue } let Some(c) = compile(&w, db) else { continue }; let Some(p) = price(&mut m, &c, &aw, sm(b), cap) else { continue }; cheap += 1;
                    let key = (b, (p * 200.) as i64); let e = cls.entry(key).or_insert(0); if *e >= 4 * same { continue }
                    let mut good = true; for z in 0..kill.len() { let q = kill[z]; if !ok(&mut m, &c, &gs[q]) { good = false; if z > 8 { let x = kill.remove(z); kill.insert(z / 3, x) } break } } if !good { continue }
                    if let Some(k) = (0..gs.len()).find(|&k| !ok(&mut m, &c, &gs[k])) { kill.insert(0, k); if kill.len() > 700 { kill.pop(); } continue }
                    *e += 1; let rank = *e; let tr = p - sm(b) + bytes(b); if tr <= target { println!("  HIT {tr:.3} {b} bits [{l} {k}] {}", show(&w)) } hits.push((tr, b, format!("{l} {k}"), w.clone())); let g = best.entry(b).or_insert((1e9, 0)); if p < g.0 { *g = (p, all.len()) } all.push((w, b, p, format!("{l} {k}"))); q.push((std::cmp::Reverse((if rank > same { 1 } else { 0 }, ((p + 1.5 * rank as f64) * 1000.) as i64)), all.len() - 1)); } }
            println!("{n} programs opened, {} waiting", q.len()); println!("bits, run cost, and how far the rounded-up bytes leave it from the target:"); for (b, (p, z)) in &best { println!("  {b}: run {:.3}, price {:.3} ({:+.3})  {}", p - sm(*b), p - sm(*b) + bytes(*b), p - sm(*b) + bytes(*b) - target, show(&all[*z].0)) } }
        _ => panic!("mode"),
    }
    hits.sort_by(|a, b| a.0.total_cmp(&b.0)); println!("made {made}, cheap enough and allowed {cheap}, right {}; {} in {:.0} s", hits.len(), if full { "complete" } else { "OUT OF TIME" }, t0.elapsed().as_secs_f64());
    let mut last = 0.0; let mut n = 0; for (p, b, l, u) in &hits { if n >= nshow { break } if (*p - last).abs() < 0.0005 && mode == "flat" { continue } last = *p; n += 1; println!("{p:.3} ({:+.3}) {b} bits [{l}] {}", p - p0, show(u)) }
}
