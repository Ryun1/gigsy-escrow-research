//! moves CASES FILE.tok [--check | --moves] [--secs 40] [--width 40] [--depth 30] [--calm 3] [--rounds 20] [--slack 110] [--same 4] [--loose 24] [--seed 1]
use crate::{data::*, eval::*, gen::*, moves::{self, Rng}, term::{*, N::*}}; use std::collections::{HashMap, HashSet, BTreeMap}; use std::time::Instant;
pub fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
/// average cost over the scored transactions, all of a transaction's runs added up
pub fn price(m: &mut M, c: &Code, aw: &[&Group], cap: f64) -> Option<f64> { let n = aw.len() as f64; let mut s = 0.0; for g in aw { for &x in &g.runs { if !m.run(c, x) { return None } s += m.cost(); if s > cap * n { return None } } } Some(s / n) }
pub fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 24 { 1 } else if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
/// hash that ignores binder names and the order of an equality's two sides
pub fn canon(t: &T, sc: &mut Vec<u32>) -> u64 {
    let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15);
    if let A(f, b) = &t.n { if let A(g, a) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { let (x, y) = (canon(a, sc), canon(b, sc)); return mix(mix(canon(g, sc), x.min(y)), x.max(y)) } } }
    match &t.n { L(x, b) => { sc.push(*x); let h = canon(b, sc); sc.pop(); mix(2, h) } A(..) | C(..) | S(..) | F(_) | Z(_) => { let mut h = match &t.n { A(..) => 6, C(_, b) => 70 + b.len() as u64, S(i, b) => 700 + 10 * *i as u64 + b.len() as u64, F(_) => 8, _ => 9 }; for k in kids(t) { h = mix(h, canon(&k, sc)) } h } _ => hash(t, sc) }
}
/// every order of the equalities' sides: the padding of a bytes or Data constant depends on it
pub fn flips(t: &T) -> (u32, T) { let mut at_: Vec<u32> = vec![]; for i in 0..t.sz { if let A(f, _) = &at(t, i, &mut vec![]).n { if let A(g, _) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { at_.push(i) } } } }
    fn go(t: &T, i: u32, m: u32, ix: &[u32]) -> T { let mut j = i + 1; let k = kids(t); let mut r = vec![]; for c in &k { r.push(go(c, j, m, ix)); j += c.sz } let u = if k.is_empty() { t.clone() } else { with(t, r) }; if let Some(z) = ix.iter().position(|x| *x == i) { if m >> z & 1 == 1 { if let A(f, b) = &u.n { if let A(g, a) = &f.n { return app(app(g.clone(), b.clone()), a.clone()) } } } } u }
    let n = at_.len().min(5); let mut best = (bits(t, 24), t.clone()); for m in 1..1u32 << n { let u = go(t, 0, m, &at_); let b = bits(&u, 24); if b < best.0 { best = (b, u) } } best }
/// what each variable held: its kind, and which variables always held the same
pub fn context(t: &T, c: &Code, m: &mut M, ps: &[u32]) -> Cx {
    let nm: HashMap<u32, u32> = c.nm.iter().cloned().collect(); let mut k = HashMap::new(); let mut vals: HashMap<u32, Vec<(u32, u64)>> = HashMap::new();
    for (z, &x) in ps.iter().enumerate() { m.tr = Some(vec![]); m.run(c, x); for (b, h, kd) in m.tr.take().unwrap() { if let Some(v) = nm.get(&b) { k.entry(*v).or_insert(kd); if kd < 10 { vals.entry(*v).or_default().push((z as u32, h)) } } } } m.tr = None;
    let mut cx = Cx::new(t, k); let mut o: Vec<(&u32, &Vec<(u32, u64)>)> = vals.iter().collect(); o.sort(); for (i, a) in o.iter().enumerate() { for b in &o[i + 1..] { if a.1 == b.1 { cx.same.push((*a.0, *b.0)) } } } cx.same.truncate(40); cx.learn(t); cx
}
pub fn binders(t: &T) -> Vec<(u32, u32)> { let mut o = vec![]; moves::each(t, &mut |u| if let L(x, b) = &u.n { o.push((*x, occurs(*x, b))) }); o }
struct Cd { sm: f64, rt: f64, t: T, h: String, l: u8 }
pub fn main() {
    let a: Vec<String> = std::env::args().collect(); let has = |s: &str| a.iter().any(|x| x == s); let opt = |s: &str, d: f64| a.iter().position(|x| x == s).map_or(d, |i| a[i + 1].parse().unwrap());
    let mut db = Db::default(); db.byte(b""); let mut gs: Vec<Group> = vec![]; db.load(&a[1], &mut gs); base("v");
    let seeds: Vec<T> = std::fs::read_to_string(&a[2]).unwrap().lines().filter(|l| !l.is_empty()).map(read).collect();
    db.constant(&[0xd8, 0x79, 0x80]); for t in &seeds { moves::each(t, &mut |u| match &u.n { K(crate::term::K::Y(y)) => { db.byte(y); } K(crate::term::K::D(y)) => db.constant(y), _ => {} }) } db.hashes(); let db: &'static Db = Box::leak(Box::new(db));
    let mut r = Rng(12345); for i in (1..gs.len()).rev() { let j = r.n(i + 1); gs.swap(i, j) }
    let aw: Vec<&Group> = gs.iter().filter(|g| g.set == 0).collect(); let yes: Vec<usize> = gs.iter().enumerate().filter(|(_, g)| g.set == 1).map(|x| x.0).take(12).collect(); let mut m = M::new(db);
    let trace: Vec<u32> = aw.iter().take(3).flat_map(|g| g.runs.clone()).chain(yes.iter().take(4).flat_map(|&k| gs[k].runs.clone())).take(12).collect();
    if has("--check") { for (i, t) in seeds.iter().enumerate() { let Some(c) = compile(t, db) else { println!("program {i}: a part this can't run"); continue }; let rt = price(&mut m, &c, &aw, 1e9).unwrap_or(1e9); let (mut lets, mut refuses) = (0, 0); for g in &gs { if !ok(&mut m, &c, g) { if g.want { refuses += 1 } else { lets += 1 } } } let b = bits(t, 24); println!("program {i}: approx {:.2} {b} bits | {} of {} wrong: lets out {lets}, refuses {refuses}", award(b, rt), lets + refuses, gs.len()) } return }
    if has("--moves") { for t in &seeds { let t = uniq(t, &mut vec![]); let c = compile(&t, db).unwrap(); let cx = context(&t, &c, &mut m, &trace); let mut st: BTreeMap<&str, [u32; 5]> = BTreeMap::new(); let mut all = vec![]; neighbours(&t, &cx, &mut Rng(99), &mut |u, l| all.push((u, l)));
            for (u, l) in all { let e = st.entry(l).or_default(); e[0] += 1; let Some(c) = compile(&norm(&u, &cx), db) else { e[1] += 1; continue }; let mut f = [0; 2]; for g in &gs[..600] { if !ok(&mut m, &c, g) { f[g.want as usize] += 1 } } e[if f == [0, 0] { 2 } else if f[0] > 0 { 3 } else { 4 }] += 1 }
            println!("move: made, not closed, same answers (600), accepts more, only refuses more"); for (l, e) in &st { println!("{l:12} {e:?}") } } return }
    let (secs, w, depth, slack, same, wl) = (opt("--secs", 40.), opt("--width", 40.) as usize, opt("--depth", 30.) as usize, opt("--slack", 110.), opt("--same", 4.) as u32, opt("--loose", 24.) as usize); let seed = opt("--seed", 1.) as u64; let (calm, rounds) = (opt("--calm", 3.) as u32, opt("--rounds", 20.) as u64);
    let t0 = Instant::now(); let el = || t0.elapsed().as_secs_f64(); let mut kill: Vec<usize> = vec![]; let mut seen: HashSet<u64> = HashSet::new(); let mut beam: Vec<Cd> = vec![]; let (mut s0, mut btrue, mut bsm) = (1e9f64, 1e9f64, 1e9f64); let mut unsafe0 = true; let mut big = 0;
    for t in &seeds { let t = uniq(t, &mut vec![]); let c = compile(&t, db).expect("a part this can't run"); let Some(rt) = price(&mut m, &c, &aw, 1e9) else { println!("this program refuses a scored transaction"); continue }; let sm = 5.5 * rbits(&t) as f64 + rt; let tr = award(bits(&t, 24), rt); let bad: Vec<usize> = (0..gs.len()).filter(|&k| !ok(&mut m, &c, &gs[k])).collect();
        println!("start {tr:.1} {} bits, smooth {sm:.1}, {} wrong of {}", bits(&t, 24), bad.len(), gs.len()); s0 = s0.min(sm); big = big.max(t.sz); if bad.is_empty() { unsafe0 = false; btrue = btrue.min(tr); bsm = bsm.min(sm) } else { kill.extend(bad.iter().take(60)) } seen.insert(canon(&t, &mut vec![])); beam.push(Cd { sm, rt, t, h: String::new(), l: 0 }) }
    if beam.is_empty() { return } kill.sort(); kill.dedup(); let start = btrue; let mut w = w; let mut round = 0u64; let mut quiet = 0; let mut tops: Vec<T> = beam.iter().map(|c| c.t.clone()).collect(); let mut bsmt = beam[0].t.clone(); let (mut made, mut dup, mut priced, mut tested, mut exact) = (0u64, 0u64, 0u64, 0u64, 0u64); let na = aw.len() as f64; let mut by: BTreeMap<String, u32> = BTreeMap::new(); let why;
    let lmax: u8 = if unsafe0 { 200 } else { 2 };
    let mut d = 0; loop { d += 1; let was = (btrue, bsm); let lim = bsm.min(s0) + slack; let ucap = (kill.len() / 10).max(2).max(if unsafe0 { kill.len() } else { 0 });
        // each level may use at most half of the time left, so that a wide level still leaves room for the ones after it
        let tl = el(); let stop = tl + (secs - tl) * 0.45; let mut cands: Vec<Cd> = vec![]; let nb = beam.len(); let mut done = 0;
        for nd in &beam { if el() > stop && done > 0 { break } done += 1;
            let c0 = compile(&nd.t, db).unwrap(); m.max = 6000; m.run(&c0, aw[0].runs[0]); let (e0, st0) = (m.cost(), m.steps); let cx = context(&nd.t, &c0, &mut m, &trace); let pb = binders(&nd.t); let mut loc: Vec<(Cd, &'static str)> = vec![]; let mut raw: HashSet<u64> = HashSet::new();
            let mut go = |u: T, l: &'static str, cx: &Cx, m: &mut M, h: &str, loc: &mut Vec<(Cd, &'static str)>| if raw.insert(hash(&u, &mut vec![])) { for sink in [true, false] { made += 1; cx.nosink.set(!sink); let u = norm(&u, cx); cx.nosink.set(false); if u.sz > big + 60 { continue } let bs = 5.5 * rbits(&u) as f64; if bs + nd.rt * 0.6 > lim { continue } if !seen.insert(canon(&u, &mut vec![])) { dup += 1; continue }
                let Some(c) = compile(&u, db) else { continue }; m.max = 2 * st0 + 200; if !m.run(&c, aw[0].runs[0]) || bs + nd.rt + (m.cost() - e0) / na > lim + 60.0 { continue } m.max = 6000; let Some(rt) = price(m, &c, &aw, lim - bs) else { continue }; if !yes.iter().all(|&k| ok(m, &c, &gs[k])) { continue } priced += 1; loc.push((Cd { sm: bs + rt, rt, t: u, h: format!("{h} {l}"), l: 0 }, l)) } };
            let mut rng = Rng((canon(&nd.t, &mut vec![]) ^ (seed + round * 1000).wrapping_mul(0x9E3779B97F4A7C15)) | 1); neighbours(&nd.t, &cx, &mut rng, &mut |u, l| go(u, l, &cx, &mut m, &nd.h, &mut loc));
            // a variable that has just lost its last use gets a second job in the same step
            let n1 = loc.len(); for q in 0..n1 { if el() > stop { break } let (t, l, h) = (loc[q].0.t.clone(), loc[q].1, loc[q].0.h.clone()); let ds: Vec<u32> = binders(&t).into_iter().filter(|(x, n)| *n == 0 && match pb.iter().find(|p| p.0 == *x) { Some(p) => p.1 > 0, None => l == "hoistx" || l == "hoist" }).map(|x| x.0).collect(); if ds.is_empty() || ds.len() > 2 { continue }
                let c = compile(&t, db).unwrap(); let cx2 = context(&t, &c, &mut m, &trace); for y in ds { reuse(&t, &cx2, y, &mut |u, l| go(u, l, &cx2, &mut m, &h, &mut loc)) } }
            for (mut c, _) in loc { c.l = nd.l; cands.push(c) } }
        cands.sort_by(|a, b| a.sm.total_cmp(&b.sm)); let nc = cands.len(); let mut ex: Vec<Cd> = vec![]; let mut lo: Vec<Cd> = vec![]; let mut sig: HashMap<u64, u32> = HashMap::new(); let mut cut = 0;
        // room for every price band above the best so far, and at most `same` programs of one price
        let b0 = bsm.min(if unsafe0 { s0 } else { 1e9 }); let band = |x: f64| { let d = x - b0; if d <= 10.0 { 0usize } else if d <= 40.0 { 1 } else if d <= 80.0 { 2 } else { 3 } }; let quota = [w * 2 / 5, w / 5, w / 5, w / 5]; let mut used = [0usize; 4]; let mut lused = [0usize; 4]; let mut cls: HashMap<(i64, u8), u32> = HashMap::new(); let tt = el(); let tstop = (tt + (stop - tl).max(1.0)).min(secs);
        for mut c in cands { let bd = band(c.sm); let key = ((c.sm * 100.0).round() as i64, c.l); if used[bd] >= quota[bd] || cls.get(&key).map_or(false, |n| *n >= same) || el() > tstop { cut += 1; continue }
            let code = compile(&c.t, db).unwrap(); tested += 1; m.max = 6000; let mut fl = vec![]; let cap = if lused[bd] < (wl + 3) / 4 && c.l < lmax { ucap } else { 0 }; for z in 0..kill.len() { if !ok(&mut m, &code, &gs[kill[z]]) { fl.push(kill[z]); if fl.len() == 1 && z > 20 { let x = kill.remove(z); kill.insert(z / 3, x) } if fl.len() > cap { break } } }
            if fl.is_empty() { let (b, u) = flips(&c.t); let tr = award(b, c.rt); let good = tr < btrue - 0.005 || c.sm < bsm - 0.005; let n = if good { gs.len() } else { gs.len().min(1500) }; if let Some(k) = (0..n).find(|&k| !ok(&mut m, &code, &gs[k])) { kill.insert(0, k); fl.push(k) }
                else { exact += 1; if tr < btrue - 0.005 { btrue = tr; tops.push(u.clone()); println!("  FOUND {tr:.2} {b} bits: {}\n    level {d}, {:.0} s, by{}", show(&u), el(), c.h); for w in c.h.split_whitespace() { if w.starts_with(char::is_alphabetic) { *by.entry(w.to_string()).or_insert(0) += 1 } } } if c.sm < bsm - 0.005 { bsm = c.sm; bsmt = c.t.clone() } c.l = 0; used[bd] += 1; *cls.entry(key).or_insert(0) += 1; ex.push(c); continue } }
            if fl.len() <= cap && c.l < lmax && lused[bd] < (wl + 3) / 4 { fl.sort(); let s = fl.iter().fold(7u64, |h, x| (h ^ *x as u64).wrapping_mul(0x100000001b3)); let e = sig.entry(s).or_insert(0); *e += 1; if *e <= 4 || unsafe0 { if cls.get(&key).map_or(false, |n| *n >= same) { continue } *cls.entry(key).or_insert(0) += 1; c.l = c.l.saturating_add(1); lused[bd] += 1; lo.push(c) } } }
        println!("level {d}: opened {done} of {nb}, {nc} priced, kept {} right {used:?} and {} not yet, left {cut}; best {btrue:.1}, smooth {bsm:.1}; {:.0} s", ex.len(), lo.len(), el());
        ex.extend(lo); for c in &mut ex { c.t = uniq(&c.t, &mut vec![]) } ex.sort_by(|a, b| (a.l, a.sm).partial_cmp(&(b.l, b.sm)).unwrap()); beam = ex; if el() > secs * 0.93 { why = "time"; break }
        // nothing better for a while: begin again from the best few, wider and with other random parts
        quiet = if btrue < was.0 - 0.005 || bsm < was.1 - 0.005 { 0 } else { quiet + 1 };
        if beam.is_empty() || quiet >= calm || d % depth == 0 { round += 1; quiet = 0; if round > rounds { why = "nothing better"; break } w = w * 3 / 2; seen.clear(); let mut l: Vec<T> = tops.iter().rev().take(4).cloned().collect(); l.push(bsmt.clone()); beam = vec![];
            for t in l { let t = uniq(&t, &mut vec![]); if !seen.insert(canon(&t, &mut vec![])) { continue } let c = compile(&t, db).unwrap(); m.max = 6000; if let Some(rt) = price(&mut m, &c, &aw, 1e9) { beam.push(Cd { sm: 5.5 * rbits(&t) as f64 + rt, rt, t, h: format!(" (round {})", round + 1), l: 0 }) } } println!("round {} from {} programs, width {w}", round + 1, beam.len()) } }
    let sh = |x: f64| if x > 9e8 { "nothing right".to_string() } else { format!("{x:.1}") };
    println!("end ({why}): made {made}, repeats {dup}, priced {priced}, tested {tested}, right {exact}; {} -> {}; moves that helped {by:?}", sh(start), sh(btrue));
}
