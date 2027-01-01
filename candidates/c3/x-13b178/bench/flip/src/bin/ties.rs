//! ties CASES START.tok [--secs 100] [--slack 0] [--part k/n] [--firsts] [--third N]
//! One change of convention made at every place that shares it (all uses of a name, or all places with a part of the same shape), then one more change, tied or single, at a place the failing run passed through.
//! --single: first changes at one place too, so every pair of single changes. --third N: the N programs that pay out rightly, cost less than the best and fail fewest refusals get one more change each.
//! Complete for its class: every tied change, then every second change; "complete" at the end says so.
#[allow(dead_code)] #[path = "../data.rs"] mod data; #[allow(dead_code)] #[path = "../eval.rs"] mod eval; #[allow(dead_code)] #[path = "../term.rs"] mod term;
use data::*; use eval::*; use term::{*, N::*}; use std::collections::{HashMap, HashSet}; use std::time::Instant;
fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
fn price(m: &mut M, c: &Code, aw: &[&Group], cap: f64) -> Option<f64> { let n = aw.len() as f64; let mut s = 0.0; for g in aw { for &x in &g.runs { if !m.run(c, x) { return None } s += m.cost(); if s > cap * n { return None } } } Some(s / n) }
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)]
enum Ch { Kid(u8), Kid2(u8, u8), Args, Args3(bool), Turn, RotL, RotR, OutF(u8), OutX(u8), InF, InX, Beta, Eta, Wrap, Dead, LamSwap, Cut(u8), Flip, ToCase, ToApp, Down(u8), Up(u8), Give(u32), GiveN(u8), Take(u32), TakeN(u8), Leaf(u8), Con(u8), Call(u8) }
use Ch::*;
fn body(t: &T) -> T { let mut t = t.clone(); while let L(_, b) = &t.clone().n { t = b.clone() } t }
fn rewrap(t: &T, e: &T) -> T { if let L(x, b) = &t.n { lam(*x, rewrap(b, e)) } else { e.clone() } }
fn inner(t: &T, n: u8, f: &mut dyn FnMut(&T) -> T) -> Option<T> { if n > 0 { if let L(x, b) = &t.n { return Some(lam(*x, inner(b, n - 1, f)?)) } return None } Some(f(t)) }
fn con(i: u8) -> T { mk(K(match i { 0 => term::K::I(0), 1 => term::K::I(1), 2 => term::K::U, 3 => term::K::Nil, 4 => term::K::B(false), 5 => term::K::B(true), 6 => term::K::Y(vec![]), _ => return err() })) }
/// the changes that might fit a node of this kind, seen from its scope
fn ops(u: &T, sc: &[u32], bis: &[u8], out: &mut Vec<Ch>) {
    let k = kids(u); for (i, c) in k.iter().enumerate() { out.push(Kid(i as u8)); for j in 0..kids(c).len() { out.push(Kid2(i as u8, j as u8)) } }
    match &u.n {
        A(f, x) => { out.extend([Args, Turn, ToCase]); if let A(g, _) = &f.n { out.push(RotR); if let A(..) = g.n { out.extend([Args3(false), Args3(true)]) } } if let A(..) = x.n { out.push(RotL) } if let C(..) = f.n { out.extend([OutF(0), OutF(1), OutF(2)]) } if let C(..) = x.n { out.extend([OutX(0), OutX(1), OutX(2)]) } if let L(..) = f.n { out.push(Beta) } }
        C(_, bs) => { out.extend([InF, InX, ToApp]); if bs.len() > 1 { out.extend([Cut(0), Cut(1), Flip]) } }
        L(_, b) => { for w in 1..b.sz.min(60) { out.push(Down(w as u8)) } for a in 1..7 { out.push(Up(a)) } out.push(Eta); if let L(..) = b.n { out.push(LamSwap) } }
        _ => {}
    }
    out.extend([Wrap, Dead]); for (n, x) in sc.iter().rev().enumerate().take(14) { out.push(Give(*x)); out.push(Take(*x)); out.push(GiveN(n as u8)); out.push(TakeN(n as u8)) }
    for b in bis { out.push(Leaf(*b)); if AR[*b as usize] == 1 { out.push(Call(*b)) } } for c in 0..8 { out.push(Con(c)) }
}
fn apply(t: &T, i: u32, o: Ch) -> Option<T> {
    let mut sc = vec![]; if i >= t.sz { return None } let u = at(t, i, &mut sc);
    let e = match (o, &u.n) {
        (Kid(a), _) => kids(&u).get(a as usize)?.clone(), (Kid2(a, b), _) => kids(kids(&u).get(a as usize)?).get(b as usize)?.clone(),
        (Args, A(f, b)) => { let A(g, a) = &f.n else { return None }; app(app(g.clone(), b.clone()), a.clone()) }
        (Args3(z), A(f, c)) => { let A(g, b) = &f.n else { return None }; let A(h, a) = &g.n else { return None }; if z { app(app(app(h.clone(), c.clone()), a.clone()), b.clone()) } else { app(app(app(h.clone(), b.clone()), c.clone()), a.clone()) } }
        (Turn, A(f, x)) => app(x.clone(), f.clone()), (ToCase, A(f, x)) => case(x.clone(), vec![f.clone()]), (ToApp, C(s, bs)) if bs.len() == 1 => app(bs[0].clone(), s.clone()),
        (RotL, A(f, x)) => { let A(g, y) = &x.n else { return None }; app(app(f.clone(), g.clone()), y.clone()) } (RotR, A(f, x)) => { let A(g, h) = &f.n else { return None }; app(g.clone(), app(h.clone(), x.clone())) }
        (OutF(n), A(f, x)) => { let C(s, bs) = &f.n else { return None }; case(s.clone(), bs.iter().map(|b| inner(b, n, &mut |b| app(b.clone(), x.clone()))).collect::<Option<Vec<_>>>()?) }
        (OutX(n), A(f, x)) => { let C(s, bs) = &x.n else { return None }; case(s.clone(), bs.iter().map(|b| inner(b, n, &mut |b| app(f.clone(), b.clone()))).collect::<Option<Vec<_>>>()?) }
        (InF, C(s, bs)) => { let A(_, x) = &body(&bs[0]).n else { return None }; app(case(s.clone(), bs.iter().map(|q| if let A(g, y) = &body(q).n { if eq(x, y) || bs.len() == 1 { rewrap(q, g) } else { q.clone() } } else { q.clone() }).collect()), x.clone()) }
        (InX, C(s, bs)) => { let A(f, _) = &body(&bs[0]).n else { return None }; app(f.clone(), case(s.clone(), bs.iter().map(|q| if let A(g, y) = &body(q).n { if eq(f, g) || bs.len() == 1 { rewrap(q, y) } else { q.clone() } } else { q.clone() }).collect())) }
        (Beta, A(f, e)) => { let L(x, b) = &f.n else { return None }; sub(b, *x, e) }
        (Eta, L(x, b)) => { let A(f, y) = &b.n else { return None }; if !matches!(&y.n, V(z) if z == x) { return None } f.clone() }
        (Wrap, _) => { let x = fresh(0); lam(x, app(u.clone(), v(x))) } (Dead, _) => lam(fresh(0), u.clone()),
        (LamSwap, L(x, b)) => { let L(y, c) = &b.n else { return None }; lam(*y, lam(*x, c.clone())) }
        (Cut(j), C(s, bs)) if bs.len() > 1 && (j as usize) < bs.len() => { let mut b = bs.clone(); b.remove(j as usize); case(s.clone(), b) } (Flip, C(s, bs)) if bs.len() == 2 => case(s.clone(), vec![bs[1].clone(), bs[0].clone()]),
        (Down(w), L(x, b)) => { if w as u32 >= b.sz { return None } let q = at(b, w as u32, &mut vec![]); put(b, w as u32, &lam(*x, q)) }
        (Up(n), L(x, b)) => { let a = i.checked_sub(n as u32)?; let anc = at(t, a, &mut vec![]); if i >= a + anc.sz { return None } let t2 = put(t, i, b); let anc = at(&t2, a, &mut vec![]); return Some(put(&t2, a, &lam(*x, anc))) }
        (Give(x), _) => { if !sc.contains(&x) { return None } app(u.clone(), v(x)) } (Take(x), _) => { if !sc.contains(&x) || matches!(&u.n, V(y) if *y == x) { return None } v(x) }
        (GiveN(n), _) => app(u.clone(), v(*sc.iter().rev().nth(n as usize)?)), (TakeN(n), _) => v(*sc.iter().rev().nth(n as usize)?),
        (Leaf(b), _) => bi(b), (Con(c), _) => con(c), (Call(b), _) => app(bi(b), u.clone()), _ => return None };
    Some(put(t, i, &e))
}
fn kind(t: &T) -> u64 { match &t.n { V(_) => 1, L(..) => 2, B(_) => 3, E => 4, K(_) => 5, A(..) => 6, C(_, b) => 70 + b.len() as u64, S(_, b) => 700 + b.len() as u64, F(_) => 8, Z(_) => 9 } }
fn shape(t: &T) -> u64 { let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15); match &t.n { V(_) => 1, L(_, b) => mix(2, shape(b)), B(b) => mix(3, *b as u64), E => 4, K(_) => 5, _ => { let mut h = kind(t); for k in kids(t) { h = mix(h, shape(&k)) } h } } }
fn places(t: &T, i: &mut u32, up: u32, f: &mut dyn FnMut(&T, u32, u32)) { let me = *i; f(t, me, up); *i += 1; for k in kids(t) { places(&k, i, me, f) } }
/// the sets of places that belong together
fn classes(t: &T) -> Vec<Vec<u32>> {
    let mut by: HashMap<(u64, u8, u64), Vec<u32>> = HashMap::new(); let mut us: HashMap<u32, Vec<u32>> = HashMap::new(); let mut ups = vec![0; t.sz as usize];
    places(t, &mut 0, 0, &mut |u, i, up| { ups[i as usize] = up; if let V(x) = u.n { us.entry(x).or_default().push(i) } if !matches!(u.n, V(_) | B(_) | E | K(_)) { by.entry((kind(u), 99, 0)).or_default().push(i); for (c, k) in kids(u).iter().enumerate() { by.entry((kind(u), c as u8, shape(k))).or_default().push(i) } } });
    let mut o: Vec<Vec<u32>> = by.into_iter().filter(|(k, v)| v.len() > 1 && v.len() <= if k.1 == 99 { 3 } else { 5 }).map(|x| x.1).collect();
    for (_, v) in us { if v.len() < 2 || v.len() > 6 { continue } o.push(v.clone()); let mut a: Vec<u32> = v.iter().map(|&i| ups[i as usize]).collect(); a.dedup(); if a.len() > 1 { o.push(a.clone()) } let mut b: Vec<u32> = a.iter().map(|&i| ups[i as usize]).collect(); b.sort(); b.dedup(); if b.len() > 1 { o.push(b) } }
    // a pair out of three or more: one use may differ
    let mut more = vec![]; for v in &o { if v.len() == 3 || v.len() == 4 { for j in 0..v.len() { let mut w = v.clone(); w.remove(j); more.push(w) } } } o.extend(more); for v in &mut o { v.sort(); v.dedup() } o.retain(|v| v.len() > 1); o.sort(); o.dedup(); o
}
fn tied(t: &T, js: &[u32], o: Ch) -> Option<T> { let mut t = t.clone(); for &j in js.iter().rev() { t = apply(&t, j, o)? } Some(t) }
fn canon(t: &T) -> u64 { hash(t, &mut vec![]) }
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(real).unwrap().join().unwrap() }
fn real() {
    let a: Vec<String> = std::env::args().collect(); let has = |s: &str| a.iter().any(|x| x == s); let opt = |s: &str, d: f64| a.iter().position(|x| x == s).map_or(d, |i| a[i + 1].parse().unwrap());
    let mut db = Db::default(); db.byte(b""); let mut gs: Vec<Group> = vec![]; db.load(&a[1], &mut gs); base("v"); let t0 = uniq(&read(std::fs::read_to_string(&a[2]).unwrap().lines().next().unwrap()), &mut vec![]);
    db.constant(&[0xd8, 0x79, 0x80]); let mut bis = vec![0u8, 1]; places(&t0, &mut 0, 0, &mut |u, _, _| match &u.n { K(term::K::Y(y)) => { db.byte(y); } K(term::K::D(y)) => db.constant(y), B(b) => if !bis.contains(b) { bis.push(*b) }, _ => {} }); db.hashes(); let db: &'static Db = Box::leak(Box::new(db));
    let mut s = 12345u64; for i in (1..gs.len()).rev() { s = s.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407); let j = (s >> 33) as usize % (i + 1); gs.swap(i, j) }
    let aw: Vec<&Group> = gs.iter().filter(|g| g.set == 0).collect(); let mut m = M::new(db); let c = compile(&t0, db).unwrap(); let rt0 = price(&mut m, &c, &aw, 1e9).expect("refuses a scored transaction"); let st0 = m.steps; let mut long = 0; for k in 0..gs.len() { for &x in &gs[k].runs { m.run(&c, x); long = long.max(m.steps) } if !ok(&mut m, &c, &gs[k]) { println!("the start is wrong somewhere"); return } }
    let start = award(bits(&t0, 24), rt0); let sm0 = 5.5 * rbits(&t0) as f64 + rt0; let slack = opt("--slack", 0.); let mut best = start.min(opt("--under", 1e9)); let secs = opt("--secs", 100.); println!("start {start:.3} {} bits", bits(&t0, 24)); let (short, long) = (2 * st0 + 200, 2 * long + 200); println!("steps: at most {short} on a scored run, {long} on a test"); m.max = short;
    let part = a.iter().position(|x| x == "--part").map_or((0, 1), |i| { let (x, y) = a[i + 1].split_once('/').unwrap(); (x.parse::<usize>().unwrap(), y.parse::<usize>().unwrap()) });
    let mut kill: Vec<usize> = (0..gs.len()).filter(|&k| gs[k].set == 2).take(40).chain((0..gs.len()).filter(|&k| gs[k].set == 1).take(20)).collect(); let mut seen: HashSet<u64> = HashSet::new(); seen.insert(canon(&t0)); let clock = Instant::now();
    let (mut n1, mut n2, mut ran, mut right) = (0u64, 0u64, 0u64, 0u64); let mut good: Vec<(f64, String, String)> = vec![]; let third = opt("--third", 0.) as usize; let all2: Vec<usize> = (0..gs.len()).filter(|&k| gs[k].set == 2).collect(); let sample: Vec<usize> = all2.iter().step_by((all2.len() / 400).max(1)).cloned().collect(); let mut near: Vec<(u32, f64, T, String)> = vec![]; let mut nseen: HashSet<u64> = HashSet::new(); let mut last = false;
    // judges one program: Some(true) right, Some(false) wrong but it can run
    let mut judge = |t: &T, m: &mut M, how: &str, best: &mut f64, seen: &mut HashSet<u64>, firsts: bool, near: Option<&mut Vec<(u32, f64, T, String)>>| -> Option<bool> {
        let rb = 5.5 * rbits(t) as f64; if rb + 0.6 * rt0 > sm0 + slack + 44.0 { return None } let c = compile(t, db)?; ran += 1; m.max = short; let Some(rt) = price(m, &c, &aw, if firsts { 1e9 } else { best.max(sm0 + slack) - rb }) else { return Some(false) }; let tr = award(bits(t, 24), rt); if !firsts && tr >= *best - 0.002 && rb + rt > sm0 + slack { return Some(false) }
        m.max = long; if let Some(z) = kill.iter().position(|&k| !ok(m, &c, &gs[k])) { if z > 2 { let x = kill.remove(z); kill.insert(z / 2, x) } if let Some(near) = near { if third > 0 && tr < start - 0.002 { let w = sample.iter().filter(|&&k| !ok(m, &c, &gs[k])).count() as u32; if w * 2 < sample.len() as u32 && (near.len() < third * 4 || near[third.min(near.len() - 1)].0 >= w) && nseen.insert(canon(t)) { near.push((w, tr, t.clone(), how.to_string())); if near.len() > third * 8 { near.sort_by(|a, b| a.0.cmp(&b.0).then(a.1.total_cmp(&b.1))); near.truncate(third) } } } } return Some(false) } if let Some(k) = (0..gs.len()).find(|&k| !ok(m, &c, &gs[k])) { kill.insert(0, k); kill.truncate(300); return Some(false) }
        if seen.insert(canon(t)) { right += 1; if tr < *best - 0.002 { *best = tr; println!("  FOUND {tr:.3} {} bits by {how}, {:.0} s: {}", bits(t, 24), clock.elapsed().as_secs_f64(), show(t)) } good.push((rb + rt, how.to_string(), show(t))); } Some(true) };
    let mut cs = classes(&t0); if has("--single") { cs.extend((0..t0.sz).map(|i| vec![i])) } let mut firsts: Vec<(T, String, bool)> = vec![]; let mut s1: HashSet<u64> = HashSet::new();
    for js in &cs { let mut os = vec![]; let mut sc = vec![]; let u = at(&t0, js[0], &mut sc); ops(&u, &sc, &bis, &mut os); for o in os { n1 += 1; let Some(t) = tied(&t0, js, o) else { continue }; if !s1.insert(canon(&t)) { continue } let how = format!("{o:?}@{js:?}"); let open = !closed(&t, &mut vec![]); let r = if open { None } else { judge(&t, &mut m, &how, &mut best, &mut seen, true, None) }; if 5.5 * rbits(&t) as f64 + 0.6 * rt0 > sm0 + slack + 130.0 { continue } firsts.push((t, how, r == Some(true))) } }
    println!("{} classes, {n1} tied changes, {} different, {} right by themselves; {:.1} s", cs.len(), firsts.len(), firsts.iter().filter(|x| x.2).count(), clock.elapsed().as_secs_f64()); if has("--firsts") { for (t, h, r) in &firsts { println!("{r} {h} {}", show(t)) } }
    // tests a first change may fail on, for finding the places its run passes through
    let probes: Vec<u32> = aw.iter().take(3).flat_map(|g| g.runs.iter().take(2).cloned()).collect(); let mut done = 0; let mut out = false; let mut all = firsts.len();
    loop { for (q, (t, how, r)) in firsts.iter().enumerate() { if !last && q % part.1 != part.0 { continue } if clock.elapsed().as_secs_f64() > secs { out = true; break } done += 1;
        let mut look = vec![true; t.sz as usize]; let c = compile(t, db); if let Some(c) = &c { if !*r { m.max = short; m.look = true; for &p in &probes { m.vis.clear(); if !m.run(c, p) { look = vec![false; t.sz as usize]; for &o in &m.vis { look[c.pre[o as usize] as usize] = true } break } } m.look = false } }
        let mut two: HashSet<u64> = HashSet::new(); let mut os = vec![]; let mut go = |u: Option<T>, h: &dyn Fn() -> String, m: &mut M, best: &mut f64, seen: &mut HashSet<u64>| if let Some(u) = u { n2 += 1; if 5.5 * rbits(&u) as f64 + 0.6 * rt0 > sm0 + slack + 44.0 { return } if two.insert(canon(&u)) { judge(&u, m, &h(), best, seen, false, if last { None } else { Some(&mut near) }); } };
        let list = { let mut l: Vec<(u32, Vec<u32>, T)> = vec![]; places(t, &mut 0, 0, &mut |_, i, _| if look[i as usize] { let mut sc = vec![]; let u = at(t, i, &mut sc); l.push((i, sc, u)) }); l };
        for (i, sc, u) in &list { os.clear(); ops(u, sc, &bis, &mut os); for o in &os { let o = *o; go(apply(t, *i, o), &|| format!("{how} then {o:?}@{i}"), &mut m, &mut best, &mut seen) } }
        for js in classes(t) { if !js.iter().any(|&j| look[j as usize]) { continue } let mut sc = vec![]; let u = at(t, js[0], &mut sc); os.clear(); ops(&u, &sc, &bis, &mut os); for o in &os { let o = *o; go(tied(t, &js, o), &|| format!("{how} then {o:?}@{js:?}"), &mut m, &mut best, &mut seen) } }
    }
    if last || third == 0 || near.is_empty() || out { break } last = true; near.sort_by(|a, b| a.0.cmp(&b.0).then(a.1.total_cmp(&b.1))); near.truncate(third); println!("{all} first changes done, {n2} second ones, {:.0} s; {} near misses, from {} to {} wrong of {}", clock.elapsed().as_secs_f64(), near.len(), near[0].0, near[near.len() - 1].0, sample.len()); for x in near.iter().take(3) { println!("  near {} wrong {:.2} {}: {}", x.0, x.1, x.3, show(&x.2)) } firsts = near.drain(..).map(|x| (x.2, x.3, true)).collect(); all += firsts.len(); }
    good.sort_by(|a, b| a.0.total_cmp(&b.0)); for (s, h, t) in good.iter().take(opt("--show", 6.) as usize) { println!("  {:+.2} {h}: {t}", s - sm0) }
    println!("end {}: {done} of {all} first changes, {n2} second ones, {ran} run, {right} right and new, {:.0} s; {start:.3} -> {best:.3}", if out { "cut off" } else { "complete" }, clock.elapsed().as_secs_f64());
}
