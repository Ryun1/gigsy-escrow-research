//! flip CASES START.tok [--secs 60] [--slack 40] [--seed 1] [--only] [--donors FILE.tok] [--target P] [--k 5]
//! Two methods from other contests in one tool.
//!  A (--only): "charbrute" (code golf 2025, 2nd place) on trees: 1 to k blind edits close together, nothing asked about their sense, the tests decide.
//!  B (default): the same edits as a walk over a pool of right programs (flip graphs, XORFlux): level steps are always taken, dearer ones up to a ceiling drawn anew for each walk.
#[allow(dead_code)] mod data; #[allow(dead_code)] mod eval; #[allow(dead_code)] mod term;
use data::*; use eval::*; use term::{*, N::*}; use std::collections::{BTreeMap, HashMap, HashSet}; use std::time::Instant;
struct Rng(u64);
impl Rng { fn next(&mut self) -> u64 { self.0 ^= self.0 << 13; self.0 ^= self.0 >> 7; self.0 ^= self.0 << 17; self.0.wrapping_mul(0x2545F4914F6CDD1D) } fn n(&mut self, n: u32) -> u32 { ((self.next() >> 32) * n as u64 >> 32) as u32 } fn f(&mut self) -> f64 { (self.next() >> 11) as f64 / (1u64 << 53) as f64 } }
fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
fn price(m: &mut M, c: &Code, aw: &[&Group], cap: f64) -> Option<f64> { let n = aw.len() as f64; let mut s = 0.0; for g in aw { for &x in &g.runs { if !m.run(c, x) { return None } s += m.cost(); if s > cap * n { return None } } } Some(s / n) }
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
struct Ctx { bis: Vec<u8>, ks: Vec<term::K>, donors: Vec<T> }
fn leaf(r: &mut Rng, sc: &[u32], cx: &Ctx) -> T {
    let q = r.n(100);
    if q < 52 && !sc.is_empty() { let n = sc.len() as u32; let i = if r.n(2) == 0 { n - 1 - r.n(n.min(4)) } else { r.n(n) }; return v(sc[i as usize]) }
    if q < 80 { return bi(if r.n(4) > 0 { cx.bis[r.n(cx.bis.len() as u32) as usize] } else { r.n(30) as u8 }) }
    match r.n(9) { 0 => err(), 1 => mk(K(term::K::U)), 2 => mk(K(term::K::Nil)), 3 => mk(K(term::K::B(r.n(2) == 0))), 4 | 5 => mk(K(term::K::I(r.n(3) as i64))), 6 => mk(K(term::K::I(r.n(16) as i64))), _ => mk(K(cx.ks[r.n(cx.ks.len() as u32) as usize].clone())) }
}
/// names that are out of reach become some name in reach
fn fix(t: &T, sc: &mut Vec<u32>, r: &mut Rng, to: &mut Vec<(u32, u32)>) -> Option<T> {
    Some(match &t.n {
        V(x) => if sc.contains(x) { t.clone() } else if sc.is_empty() { return None } else { let y = match to.iter().find(|p| p.0 == *x && sc.contains(&p.1)) { Some(p) if r.n(8) > 0 => p.1, _ => { let y = sc[r.n(sc.len() as u32) as usize]; to.push((*x, y)); y } }; v(y) },
        L(x, b) => { sc.push(*x); let u = fix(b, sc, r, to); sc.pop(); lam(*x, u?) }
        B(_) | K(_) | E => t.clone(),
        _ => { let mut k = vec![]; for c in kids(t) { k.push(fix(&c, sc, r, to)?) } with(t, k) }
    })
}
/// a copy whose own binders are new
fn fr(t: &T) -> T { uniq(t, &mut vec![]) }
fn edit(t: &T, i: u32, r: &mut Rng, cx: &Ctx) -> Option<T> {
    let mut sc = vec![]; let u = at(t, i, &mut sc);
    let q = r.n(100);
    Some(match q {
        0..=17 => { let mut k = kids(&u); if k.is_empty() { return Some(put(t, i, &leaf(r, &sc, cx))) } let mut w = k[r.n(k.len() as u32) as usize].clone(); while r.n(3) == 0 { k = kids(&w); if k.is_empty() { break } w = k[r.n(k.len() as u32) as usize].clone() } put(t, i, &w) }
        18..=39 => put(t, i, &leaf(r, &sc, cx)),
        40..=49 => { let src = if !cx.donors.is_empty() && r.n(2) == 0 { cx.donors[r.n(cx.donors.len() as u32) as usize].clone() } else { t.clone() }; let s = at(&src, r.n(src.sz), &mut vec![]); if s.sz > 24 || s.sz < 2 { return None } put(t, i, &fr(&s)) }
        50..=57 => { let j = if r.n(2) == 0 { let lo = i.saturating_sub(12); lo + r.n(24) } else { r.n(t.sz) }; if j >= t.sz { return None } let (a, b) = (i.min(j), i.max(j)); let x = at(t, a, &mut vec![]); if a == b || b < a + x.sz { return None } let y = at(t, b, &mut vec![]); put(&put(t, b, &x), a, &y) }
        58..=69 => { let l = leaf(r, &sc, cx); let e = match r.n(9) { 0 | 1 => app(u, l), 2 | 3 => app(l, u), 4 => lam(fresh(0), u), 5 => case(u, vec![l]), 6 => { let (a, b) = (fresh(0), fresh(0)); let mut s2 = sc.clone(); s2.push(a); s2.push(b); case(u, vec![lam(a, lam(b, leaf(r, &s2, cx)))]) } 7 => { let a = fresh(0); let mut s2 = sc.clone(); s2.push(a); case(u, vec![lam(a, leaf(r, &s2, cx))]) } _ => case(l, vec![u]) }; put(t, i, &e) }
        70..=77 => match &u.n { A(f, b) => { if let A(g, a) = &f.n { if r.n(4) > 0 { return Some(put(t, i, &app(app(g.clone(), b.clone()), a.clone()))) } } put(t, i, &app(b.clone(), f.clone())) } L(x, b) => if let L(y, c) = &b.n { put(t, i, &lam(*y, lam(*x, c.clone()))) } else { return None }, _ => return None },
        78..=84 => { if let A(f, e) = &u.n { if let L(x, b) = &f.n { if r.n(3) > 0 { return Some(put(t, i, &sub(b, *x, e))) } } }
            // name this part at some outer place, and use the name wherever the part stands below it
            let a = if r.n(2) == 0 { i.saturating_sub(r.n(16)) } else { r.n(i + 1) }; let mut s2 = vec![]; let anc = at(t, a, &mut s2); if i >= a + anc.sz { return None } let f = free(&u); if f.iter().any(|x| !s2.contains(x)) { return None }
            let x = fresh(0); fn rep(t: &T, u: &T, x: u32) -> T { if t.sz == u.sz && eq(t, u) { return v(x) } if t.sz <= u.sz { return t.clone() } map(t, &mut |k| rep(k, u, x)) } put(t, a, &app(lam(x, rep(&anc, &u, x)), u.clone())) }
        85..=92 => match &u.n {
            A(f, x) => match (&f.n, &x.n) { (_, A(g, y)) if r.n(2) == 0 => put(t, i, &app(app(f.clone(), g.clone()), y.clone())), (A(g, h), _) if r.n(3) == 0 => put(t, i, &app(g.clone(), app(h.clone(), x.clone()))),
                (C(s, bs), _) => put(t, i, &case(s.clone(), bs.iter().map(|b| inner(b, r.n(3), &mut |b| app(b.clone(), x.clone()))).collect())), (_, C(s, bs)) => put(t, i, &case(s.clone(), bs.iter().map(|b| inner(b, r.n(3), &mut |b| app(f.clone(), b.clone()))).collect())), _ => return None },
            C(s, bs) => { let b = &bs[r.n(bs.len() as u32) as usize]; let mut d = vec![]; let mut b = b.clone(); while let L(x, c) = &b.clone().n { d.push(*x); b = c.clone() } match &b.n { A(f, x) => if r.n(2) == 0 { if d.iter().any(|z| occurs(*z, x) > 0) { return None } put(t, i, &app(case(s.clone(), bs.iter().map(|q| { if let A(g, _) = &body(q).n { rewrap(q, g) } else { q.clone() } }).collect()), x.clone())) } else { if d.iter().any(|z| occurs(*z, f) > 0) { return None } put(t, i, &app(f.clone(), case(s.clone(), bs.iter().map(|q| if let A(_, g) = &body(q).n { rewrap(q, g) } else { q.clone() }).collect()))) }, _ => return None } }
            _ => return None },
        93..=95 => match &u.n { L(x, b) => if let A(f, y) = &b.n { if let V(z) = &y.n { if z == x { return Some(put(t, i, f)) } } return None } else { return None }, _ => { let x = fresh(0); put(t, i, &lam(x, app(u.clone(), v(x)))) } },
        _ => match &u.n { C(s, bs) => { let mut b = bs.clone(); match r.n(3) { 0 if b.len() > 1 => { b.remove(r.n(b.len() as u32) as usize); } 1 if b.len() > 1 => b.swap(0, 1), _ => if b.len() < 3 { b.insert(r.n(b.len() as u32 + 1) as usize, leaf(r, &sc, cx)) } } put(t, i, &case(s.clone(), b)) } _ => return None },
    })
}
/// the shape of a part: names don't count
fn shape(t: &T) -> u64 { let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15); match &t.n { V(_) => 1, L(_, b) => mix(2, shape(b)), B(b) => mix(3, *b as u64), E => 4, K(_) => 5, _ => { let mut h = kind(t); for k in kids(t) { h = mix(h, shape(&k)) } h } } }
fn kind(t: &T) -> u64 { match &t.n { V(_) => 1, L(..) => 2, B(_) => 3, E => 4, K(_) => 5, A(..) => 6, C(_, b) => 70 + b.len() as u64, S(_, b) => 700 + b.len() as u64, F(_) => 8, Z(_) => 9 } }
/// every place, with the place above it (its own number for the root)
fn places(t: &T, i: &mut u32, up: u32, f: &mut dyn FnMut(&T, u32, u32)) { let me = *i; f(t, me, up); *i += 1; for k in kids(t) { places(&k, i, me, f) } }
/// one edit made alike at several places: those that share a part of the same shape, or all the uses of one name
fn tied(t: &T, i: u32, r: &mut Rng, cx: &Ctx) -> Option<T> {
    let u = at(t, i, &mut vec![]); let mut js: Vec<u32> = vec![];
    if r.n(3) == 0 { let x = match &u.n { L(x, _) | V(x) => *x, _ => return None }; let up2 = r.n(3) == 0; let mut ups: HashMap<u32, u32> = HashMap::new(); places(t, &mut 0, 0, &mut |w, j, up| { ups.insert(j, up); if let V(y) = &w.n { if *y == x { let z = if up2 { ups[&up] } else { up }; if !js.contains(&z) { js.push(z) } } } }) }
    else { let k = kids(&u); if k.is_empty() { return None } let c = r.n(k.len() as u32) as usize; let (kd, h) = (kind(&u), shape(&k[c])); places(t, &mut 0, 0, &mut |w, j, _| if kind(w) == kd && shape(&kids(w)[c]) == h { js.push(j) }) }
    if js.len() < 2 || js.len() > 5 { return None } js.sort(); let seed = r.next() | 1; let mut t = t.clone(); for j in js.into_iter().rev() { t = edit(&t, j, &mut Rng(seed), cx)? } Some(t)
}
/// a binder moves down or up, over all its uses
fn slide(t: &T, i: u32, r: &mut Rng) -> Option<T> {
    let u = at(t, i, &mut vec![]);
    if let L(x, b) = &u.n { if r.n(3) > 0 { let w = r.n(b.sz.min(14)); if w == 0 { return None } let q = at(b, w, &mut vec![]); return Some(put(t, i, &put(b, w, &lam(*x, q)))) }
        let a = i.saturating_sub(1 + r.n(8)); let anc = at(t, a, &mut vec![]); if a == i || i >= a + anc.sz { return None } let t2 = put(t, i, b); let anc = at(&t2, a, &mut vec![]); return Some(put(&t2, a, &lam(*x, anc))) } None
}
/// applies f under up to n of a branch's own binders
fn inner(t: &T, n: u32, f: &mut dyn FnMut(&T) -> T) -> T { if n > 0 { if let L(x, b) = &t.n { return lam(*x, inner(b, n - 1, f)) } } f(t) }
fn body(t: &T) -> T { let mut t = t.clone(); while let L(_, b) = &t.clone().n { t = b.clone() } t }
fn rewrap(t: &T, e: &T) -> T { if let L(x, b) = &t.n { lam(*x, rewrap(b, e)) } else { e.clone() } }
fn canon(t: &T, sc: &mut Vec<u32>) -> u64 {
    let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15);
    if let A(f, b) = &t.n { if let A(g, a) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { let (x, y) = (canon(a, sc), canon(b, sc)); return mix(mix(canon(g, sc), x.min(y)), x.max(y)) } } }
    match &t.n { L(x, b) => { sc.push(*x); let h = canon(b, sc); sc.pop(); mix(2, h) } A(..) | C(..) | S(..) | F(_) | Z(_) => { let mut h = match &t.n { A(..) => 6, C(_, b) => 70 + b.len() as u64, S(i, b) => 700 + 10 * *i as u64 + b.len() as u64, F(_) => 8, _ => 9 }; for k in kids(t) { h = mix(h, canon(&k, sc)) } h } _ => hash(t, sc) }
}
struct P { t: T, sm: f64, seen: u32 }
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(real).unwrap().join().unwrap() }
fn real() {
    let a: Vec<String> = std::env::args().collect(); let has = |s: &str| a.iter().any(|x| x == s); let opt = |s: &str, d: f64| a.iter().position(|x| x == s).map_or(d, |i| a[i + 1].parse().unwrap());
    let mut db = Db::default(); db.byte(b""); let mut gs: Vec<Group> = vec![]; db.load(&a[1], &mut gs); base("v");
    let file = |f: &str| -> Vec<T> { std::fs::read_to_string(f).unwrap().lines().filter(|l| !l.is_empty()).map(read).collect() };
    let starts = file(&a[2]); let donors: Vec<T> = a.iter().position(|x| x == "--donors").map_or(vec![], |i| file(&a[i + 1]));
    db.constant(&[0xd8, 0x79, 0x80]); let mut bis = vec![]; let mut ks = vec![term::K::I(0), term::K::I(1), term::K::Y(vec![])];
    fn each(t: &T, f: &mut dyn FnMut(&T)) { f(t); for k in kids(t) { each(&k, f) } }
    for t in starts.iter().chain(&donors) { each(t, &mut |u| match &u.n { K(term::K::Y(y)) => { db.byte(y); } K(term::K::D(y)) => db.constant(y), _ => {} }) }
    for t in &starts { each(t, &mut |u| match &u.n { B(b) => if !bis.contains(b) { bis.push(*b) }, K(k) => if !ks.contains(k) { ks.push(k.clone()) }, _ => {} }) }
    for b in [0u8, 1, 7, 19, 24] { if !bis.contains(&b) { bis.push(b) } } db.hashes(); let db: &'static Db = Box::leak(Box::new(db));
    let seed = opt("--seed", 1.) as u64; let mut r = Rng(seed.wrapping_mul(0x9E3779B97F4A7C15) | 1); let mut q = Rng(12345); for i in (1..gs.len()).rev() { let j = q.n(i as u32 + 1) as usize; gs.swap(i, j) }
    let aw: Vec<&Group> = gs.iter().filter(|g| g.set == 0).collect(); let mut m = M::new(db); let cx = Ctx { bis, ks, donors };
    let (secs, slack, kmax, only, target) = (opt("--secs", 60.), opt("--slack", 40.), opt("--k", 5.) as u32, has("--only"), opt("--target", 0.)); let cap_pool = opt("--pool", 20000.) as usize; let tie = opt("--tie", 15.) as u32; let stall = opt("--stall", 40000.) as u64;
    let mut pool: Vec<P> = vec![]; let mut seen: HashSet<u64> = HashSet::new(); let mut best = 1e9f64; let mut bsm = 1e9f64; let mut st0 = 0; let mut long = 0; let mut minrt = 1e9f64;
    // the tests that wrong programs fail most, most useful first
    let mut kill: Vec<usize> = (0..gs.len()).filter(|&k| gs[k].set != 0).take(60).collect();
    for t in &starts { let t = fr(t); let Some(c) = compile(&t, db) else { println!("a start can't run"); continue }; let Some(rt) = price(&mut m, &c, &aw, 1e9) else { println!("a start refuses a scored transaction"); continue }; st0 = st0.max(m.steps); for g in &gs { for &x in &g.runs { m.run(&c, x); long = long.max(m.steps) } } if let Some(k) = (0..gs.len()).find(|&k| !ok(&mut m, &c, &gs[k])) { println!("a start is wrong at {k}"); continue } let b = bits(&t, 24); let sm = 5.5 * rbits(&t) as f64 + rt; best = best.min(award(b, rt)); bsm = bsm.min(sm); minrt = minrt.min(rt); seen.insert(canon(&t, &mut vec![])); println!("start {:.3} {b} bits, smooth {sm:.2}", award(b, rt)); pool.push(P { t, sm, seen: 0 }) }
    if pool.is_empty() { return } let (best0, bsm0) = (best, bsm); let mut front: BTreeMap<u32, (f64, T)> = BTreeMap::new(); let t0 = Instant::now(); let (mut tries, mut ran, mut scored, mut right, mut news, mut walks) = (0u64, 0u64, 0u64, 0u64, 0u64, 0u64); let (short, long) = (2 * st0 + 300, 2 * long + 300); let mut slip = 0u64; let mut hist: HashMap<u32, u64> = HashMap::new();
    'all: loop {
        walks += 1; let n = pool.len() as u32;
        // a program from the pool: the cheaper and the less visited of a few
        let mut pi = r.n(n) as usize; if !only { for _ in 0..3 { let j = r.n(n) as usize; let w = |p: &P| p.sm + 1.5 * p.seen as f64; if w(&pool[j]) < w(&pool[pi]) { pi = j } } if r.n(12) == 0 { pi = 0; } } pool[pi].seen += 1; let mut cur = pool[pi].t.clone();
        let top = bsm + if only { slack } else { let x = r.f(); slack * x * x }; let top = if only { top } else { top.max(if r.n(3) == 0 { pool[pi].sm } else { top }) }; let mut quiet = 0u64; let mut hot = r.n(cur.sz); let mut left = 0;
        loop {
            quiet += 1; tries += 1; if quiet > stall { break } if tries & 1023 == 0 && t0.elapsed().as_secs_f64() > secs { break 'all }
            if left == 0 { hot = r.n(cur.sz); left = 64 } left -= 1;
            let k = { let mut k = 1; while k < kmax && r.n(100) < 58 { k += 1 } k }; let mut t = cur.clone(); let mut bad = false;
            for _ in 0..k { let w = [2, 5, 12, 30][r.n(4) as usize]; let i = if r.n(10) == 0 { r.n(t.sz) } else { ((hot + r.n(2 * w + 1)).saturating_sub(w)).min(t.sz - 1) }; let e = match r.n(100) { x if x < tie => tied(&t, i, &mut r, &cx), x if x < tie + 8 => slide(&t, i, &mut r), _ => edit(&t, i, &mut r, &cx) }; match e { Some(u) => t = u, None => { bad = true; break } } if t.sz > cur.sz + 40 { bad = true; break } } if bad { continue }
            let mut c = compile(&t, db); if c.is_none() { let Some(u) = fix(&t, &mut vec![], &mut r, &mut vec![]) else { continue }; t = u; c = compile(&t, db) } let Some(c) = c else { continue };
            let rb = 5.5 * rbits(&t) as f64; if rb + 0.7 * minrt > top { continue } ran += 1; m.max = short; let Some(rt) = price(&mut m, &c, &aw, top - rb + 0.001) else { continue }; scored += 1; m.max = long; let sm = rb + rt;
            if let Some(z) = kill.iter().position(|&k| !ok(&mut m, &c, &gs[k])) { if z > 3 { let x = kill.remove(z); kill.insert(z / 2, x) } continue }
            let h = canon(&t, &mut vec![]); if seen.contains(&h) { if !only { if r.n(4) == 0 { cur = t; } } continue }
            // everything new and right on the known hard tests is checked in full
            if let Some(k) = (0..gs.len()).find(|&k| !ok(&mut m, &c, &gs[k])) { slip += 1; kill.insert(0, k); kill.truncate(600); continue }
            seen.insert(h); right += 1; *hist.entry(k).or_insert(0) += 1; let t = fr(&t); let b = bits(&t, 24); let tr = award(b, rt); let rbb = rbits(&t);
            if front.get(&rbb).map_or(true, |f| rt < f.0 - 1e-6) { front.insert(rbb, (rt, t.clone())); }
            if sm < bsm - 1e-6 { bsm = sm; minrt = minrt.min(rt) } if tr < best - 0.002 { best = tr; println!("  FOUND {tr:.3} {b} bits, {k} edits, {:.0} s, {tries} tries: {}", t0.elapsed().as_secs_f64(), show(&t)); if best < target { break 'all } }
            if only { continue } news += 1; quiet = 0; if pool.len() < cap_pool { pool.push(P { t: t.clone(), sm, seen: 0 }) } else { let mut j = r.n(cap_pool as u32) as usize; for _ in 0..6 { let z = r.n(cap_pool as u32) as usize; if pool[z].sm > pool[j].sm { j = z } } if pool[j].sm >= sm { pool[j] = P { t: t.clone(), sm, seen: 0 } } }
            // the cheapest stays first
            let l = pool.len() - 1; if pool[l].sm < pool[0].sm { pool.swap(0, l) } cur = t; if hot >= cur.sz { hot = cur.sz - 1 }
        }
    }
    println!("front, bits run together over the start:"); for (b, (rt, t)) in &front { let s = 5.5 * *b as f64 + rt; if s < bsm0 + slack.min(30.0) { println!("  {b} {rt:.2} {:+.2} real {} {:.2}", s - bsm0, bits(t, 24), award(bits(t, 24), *rt)) } }
    if has("--dump") { let mut p: Vec<&P> = pool.iter().collect(); p.sort_by(|a, b| a.sm.total_cmp(&b.sm)); for x in p.iter().take(opt("--dump", 5.) as usize) { println!("pool {:.2} {}", x.sm, show(&x.t)) } }
    let el = t0.elapsed().as_secs_f64(); println!("end {:.0} s: {tries} tries ({:.0} k a second), {ran} run, {scored} pay, {right} right and new, {slip} slipped past the hard tests, {walks} walks, pool {}; edits {:?}; smooth {bsm0:.2} -> {bsm:.2}; {best0:.3} -> {best:.3}", el, tries as f64 / el / 1000.0, pool.len(), { let mut h: Vec<_> = hist.into_iter().collect(); h.sort(); h }); let _ = news;
}
