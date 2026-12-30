//! macro check|moves|search SEEDS.tok [CPU_SECONDS WIDTH LOOSE DEPTH SLACK TAG]
use crate::{data::*, eval::*, gen::*, moves::{self, Rng}, term::{*, N::*}}; use std::collections::{HashMap, HashSet, BTreeMap};
extern "C" { fn clock() -> u64; } pub fn cpu() -> f64 { unsafe { clock() as f64 / 1e6 } }
const SETS: [&str; 15] = ["awards", "refunds", "marker", "grid", "redeem", "targeted", "deco", "fuzz", "extra", "samekey", "ledger", "swap", "datumw", "slip", "stored"];
fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
fn price(m: &mut M, c: &Code, aw: &[&Group], cap: f64) -> Option<f64> { let n = aw.len() as f64; let mut s = 0.0; for g in aw { if !m.run(c, g.runs[0]) { return None } s += m.cost(); if s > cap * n { return None } } Some(s / n) }
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
/// hash that ignores binder names and the order of an equality's two sides
fn canon(t: &T, sc: &mut Vec<u32>) -> u64 {
    let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15);
    if let A(f, b) = &t.n { if let A(g, a) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { let (x, y) = (canon(a, sc), canon(b, sc)); return mix(mix(canon(g, sc), x.min(y)), x.max(y)) } } }
    match &t.n { L(x, b) => { sc.push(*x); let h = canon(b, sc); sc.pop(); mix(2, h) } A(..) | C(..) | S(..) | F(_) | Z(_) => { let mut h = match &t.n { A(..) => 6, C(_, b) => 70 + b.len() as u64, S(i, b) => 700 + 10 * *i as u64 + b.len() as u64, F(_) => 8, _ => 9 }; for k in kids(t) { h = mix(h, canon(&k, sc)) } h } _ => hash(t, sc) }
}
/// every order of the equalities' sides: the padding of a Data constant depends on it
fn flips(t: &T) -> (u32, T) { let mut at_: Vec<u32> = vec![]; for i in 0..t.sz { if let A(f, _) = &at(t, i, &mut vec![]).n { if let A(g, _) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { at_.push(i) } } } }
    fn go(t: &T, i: u32, m: u32, ix: &[u32]) -> T { let mut j = i + 1; let k = kids(t); let mut r = vec![]; for c in &k { r.push(go(c, j, m, ix)); j += c.sz } let u = if k.is_empty() { t.clone() } else { with(t, r) }; if let Some(z) = ix.iter().position(|x| *x == i) { if m >> z & 1 == 1 { if let A(f, b) = &u.n { if let A(g, a) = &f.n { return app(app(g.clone(), b.clone()), a.clone()) } } } } u }
    let n = at_.len().min(5); let mut best = (bits(t, 24), t.clone()); for m in 1..1u32 << n { let u = go(t, 0, m, &at_); let b = bits(&u, 24); if b < best.0 { best = (b, u) } } best }
fn kinds(c: &Code, m: &mut M, ps: &[u32]) -> HashMap<u32, u8> { let nm: HashMap<u32, u32> = c.nm.iter().cloned().collect(); let mut k = HashMap::new(); for &x in ps { m.tr = Some(vec![]); m.run(c, x); for (b, _, kd) in m.tr.take().unwrap() { if let Some(v) = nm.get(&b) { k.entry(*v).or_insert(kd); } } } m.tr = None; k }
fn binders(t: &T) -> Vec<(u32, u32)> { let mut o = vec![]; moves::each(t, &mut |u| if let L(x, b) = &u.n { o.push((*x, occurs(*x, b))) }); o }
struct Cd { sm: f64, rt: f64, t: T, h: String, l: u8 }
pub fn main() {
    let a: Vec<String> = std::env::args().collect(); let mut db = Db::default(); db.byte(b""); let mut gs: Vec<Group> = vec![];
    for (i, s) in SETS.iter().enumerate() { let st = gs.len(); db.load(&format!("cases/{s}.txt"), i as u8, &mut gs); let w = std::fs::read_to_string(format!("cases/{s}.want")).unwrap(); let w: Vec<bool> = w.lines().map(|l| l == "1").collect(); assert_eq!(w.len(), gs.len() - st); for (g, w) in gs[st..].iter_mut().zip(w) { g.want = w } }
    { let a = db.node(b'C', 0, vec![]); let b = db.node(b'C', 1, vec![]); db.node(b'L', 0, vec![a, b]); } let db: &'static Db = Box::leak(Box::new(db));
    let mut r = Rng(12345); for i in (1..gs.len()).rev() { let j = r.n(i + 1); gs.swap(i, j) } // same shuffle as Y2's, so kill.txt means the same cases
    let aw: Vec<&Group> = gs.iter().filter(|g| g.set == 0 && g.want).collect(); let rf: Vec<u32> = gs.iter().filter(|g| g.set == 1 && g.want).map(|g| g.runs[0]).collect(); let yes: Vec<usize> = { let mut n = [0; 15]; gs.iter().enumerate().filter(|(_, g)| { let k = g.set as usize; g.want && k > 1 && { n[k] += 1; n[k] <= 4 } }).map(|x| x.0).collect() };
    let mut kill: Vec<usize> = { let mut s = HashSet::new(); std::fs::read_to_string("kill.txt").unwrap().split_whitespace().filter_map(|x| x.parse().ok()).filter(|x| *x < gs.len() && s.insert(*x)).collect() };
    let seeds: Vec<T> = std::fs::read_to_string(&a[2]).unwrap().lines().map(read).collect(); let mut m = M::new(db); m.max = 6000; let trace: Vec<u32> = aw.iter().take(3).map(|g| g.runs[0]).chain(rf.iter().take(2).cloned()).collect();
    println!("{} groups, {} priced awards, {} refunds, {} other allowed, {} killers, loaded at {:.1} cpu s", gs.len(), aw.len(), rf.len(), yes.len(), kill.len(), cpu());
    if a[1] == "check" { for t in &seeds { let c = compile(t, db).unwrap(); let rt = price(&mut m, &c, &aw, 1e9).unwrap_or(0.0); let bad = gs.iter().filter(|g| !ok(&mut m, &c, g)).count(); println!("{} bits, award {:.1}, smooth {:.1}, {bad} wrong of {}, {:.1} cpu s", bits(t, 24), award(bits(t, 24), rt), 5.5 * rbits(t) as f64 + rt, gs.len(), cpu()) } return }
    if a[1] == "moves" { // does each move keep every answer?
        for t in &seeds { let t = uniq(t, &mut vec![]); let c = compile(&t, db).unwrap(); let cx = Cx::new(&t, kinds(&c, &mut m, &trace)); let mut st: BTreeMap<String, [u32; 5]> = BTreeMap::new(); let mut ex: BTreeMap<String, String> = BTreeMap::new(); let mut all = vec![]; neighbours(&t, &cx, &mut Rng(99), &mut |u, l| all.push((u, l))); all.push((t.clone(), "itself"));
            for (u, l) in all { let n = norm(&u, &cx); for (u, l) in [(u, l.to_string()), (n, format!("{l}/tidied"))] { let e = st.entry(l.clone()).or_default(); e[0] += 1; let Some(c) = compile(&u, db) else { e[1] += 1; ex.entry(l + " OPEN").or_insert(show(&u)); continue };
                let (mut more, mut less) = (0, 0); for &k in &kill { m.max = 6000; if !ok(&mut m, &c, &gs[k]) { if gs[k].want { less += 1 } else { more += 1 } } } for g in aw.iter() { less += !ok(&mut m, &c, g) as u32 } for &x in &rf { less += !m.run(&c, x) as u32 }
                if more > 0 { e[3] += 1; ex.entry(l + " ACCEPTS").or_insert(show(&u)); } else if less > 0 { e[4] += 1; ex.entry(l + " REFUSES").or_insert(show(&u)); } else { e[2] += 1 } } }
            println!("== program of {} bits; helper continuations {:?} open {:?}\nmove: made, not closed, same answers, accepts more, refuses more", bits(&t, 24), cx.cont.len(), cx.open.is_some()); for (l, e) in &st { println!("{l:18} {e:?}") } if a.len() > 3 { for (l, s) in ex.iter().filter(|x| x.0.starts_with(&a[3])) { println!("  {l}: {s}") } } }
        println!("{:.1} cpu s", cpu()); return }
    let f = |i: usize| a[i].parse::<f64>().unwrap(); let (secs, w, wl, depth, slack, tag) = (f(3), f(4) as usize, f(5) as usize, f(6) as usize, f(7), &a[8]);
    let mut seen: HashSet<u64> = HashSet::new(); let mut beam: Vec<Cd> = vec![]; let mut s0 = 1e9f64; let mut btrue = (1e9f64, String::new(), String::new()); let mut bsm = (1e9f64, String::new(), String::new());
    for t in &seeds { let t = uniq(t, &mut vec![]); let c = compile(&t, db).unwrap(); let rt = price(&mut m, &c, &aw, 1e9).unwrap(); let sm = 5.5 * rbits(&t) as f64 + rt; let tr = award(bits(&t, 24), rt); println!("start {} bits, true {tr:.1}, smooth {sm:.1}", bits(&t, 24)); s0 = s0.min(sm); if tr < btrue.0 { btrue = (tr, show(&t), "start".into()) } if sm < bsm.0 { bsm = (sm, show(&t), "start".into()) } seen.insert(canon(&t, &mut vec![])); beam.push(Cd { sm, rt, t, h: String::new(), l: 0 }) }
    let start_true = btrue.0; let lim = s0 + slack; let (mut made, mut dup, mut open, mut priced, mut tested, mut exact) = (0u64, 0u64, 0u64, 0u64, 0u64, 0u64); let t0 = cpu(); let mut why = "depth reached";
    'lev: for d in 1..=depth {
        let mut cands: Vec<Cd> = vec![]; let mut cut = 0usize; let nb = beam.len(); let mut done = 0;
        for nd in &beam {
            if cpu() - t0 > secs && done > 0 { why = "cpu limit"; break } done += 1;
            let c0 = compile(&nd.t, db).unwrap(); m.max = 6000; let cx = Cx::new(&nd.t, kinds(&c0, &mut m, &trace)); let pb = binders(&nd.t); let mut loc: Vec<(Cd, &'static str)> = vec![];
            let mut go = |u: T, l: &'static str, cx: &Cx, m: &mut M, h: &str, loc: &mut Vec<(Cd, &'static str)>| { made += 1; let u = norm(&u, cx); if u.sz > 330 { return } let bs = 5.5 * rbits(&u) as f64; if bs + nd.rt - 90.0 > lim { return } if !seen.insert(canon(&u, &mut vec![])) { dup += 1; return }
                let Some(c) = compile(&u, db) else { open += 1; return }; m.max = 1500; if !m.run(&c, aw[0].runs[0]) || bs + m.cost() > lim + 60.0 { return } if !m.run(&c, rf[0]) { return } let Some(rt) = price(m, &c, &aw, lim - bs) else { return }; m.max = 6000; if !rf.iter().all(|&x| m.run(&c, x)) || !yes.iter().all(|&k| ok(m, &c, &gs[k])) { return } priced += 1; loc.push((Cd { sm: bs + rt, rt, t: u, h: format!("{h} {l}"), l: 0 }, l)) };
            let mut rng = Rng(canon(&nd.t, &mut vec![]) | 1); neighbours(&nd.t, &cx, &mut rng, &mut |u, l| go(u, l, &cx, &mut m, &nd.h, &mut loc));
            // a variable that has just lost its last use gets a second job in the same step
            let n1 = loc.len(); for q in 0..n1 { let (t, l, h) = (loc[q].0.t.clone(), loc[q].1, loc[q].0.h.clone()); let ds: Vec<u32> = binders(&t).into_iter().filter(|(x, n)| *n == 0 && match pb.iter().find(|p| p.0 == *x) { Some(p) => p.1 > 0, None => l == "hoistx" || l == "hoist" }).map(|x| x.0).collect(); if ds.is_empty() || ds.len() > 2 { continue }
                let c = compile(&t, db).unwrap(); let cx2 = Cx::new(&t, kinds(&c, &mut m, &trace)); for y in ds { reuse(&t, &cx2, y, &mut |u, l| go(u, l, &cx2, &mut m, &h, &mut loc)) } }
            for (mut c, _) in loc { c.l = nd.l; cands.push(c) }
            if cands.len() > 60000 { cands.sort_by(|a, b| a.sm.total_cmp(&b.sm)); cut += cands.len() - 40000; cands.truncate(40000) }
        }
        cands.sort_by(|a, b| a.sm.total_cmp(&b.sm)); let nc = cands.len(); let mut ex: Vec<Cd> = vec![]; let mut lo: Vec<Cd> = vec![]; let mut sig: HashMap<u64, u32> = HashMap::new(); let mut lt = 0; let t1 = cpu();
        // room for every price band above the best smooth price so far (a dear step first is the rule on both known routes), and at most `same` programs of one price
        let same: u32 = std::env::var("SAME").map_or(8, |x| x.parse().unwrap()); let b0 = bsm.0; let band = |x: f64| { let d = x - b0; if d <= 10.0 { 0usize } else if d <= 60.0 { 1 } else if d <= 120.0 { 2 } else { 3 } }; let quota = [w * 2 / 5, w / 5, w / 5, w / 5]; let mut used = [0usize; 4]; let mut lused = [0usize; 4]; let mut cls: HashMap<(i64, u8), u32> = HashMap::new();
        for mut c in cands { let bd = band(c.sm); let key = ((c.sm * 100.0).round() as i64, c.l); if used[bd] >= quota[bd] || cls.get(&key).map_or(false, |n| *n >= same) { cut += 1; continue } if cpu() - t1 > secs * 0.5 { cut += 1; why = "cpu limit in tests"; continue }
            let code = compile(&c.t, db).unwrap(); tested += 1; m.max = 6000; let mut fl = vec![]; let cap = if lused[bd] < (wl + 3) / 4 && c.l < 2 { kill.len() / 10 } else { 0 }; for z in 0..kill.len() { if !ok(&mut m, &code, &gs[kill[z]]) { fl.push(kill[z]); if fl.len() == 1 && z > 20 { let x = kill.remove(z); kill.insert(z / 3, x) } if fl.len() > cap { break } } }
            if fl.is_empty() { let tr = { let (b, _) = flips(&c.t); award(b, c.rt) }; let good = tr < btrue.0 - 0.4 || c.sm < bsm.0 - 0.4; let n = if good { gs.len() } else { 1500 }; if let Some(k) = (0..n).find(|&k| !ok(&mut m, &code, &gs[k])) { kill.insert(0, k); if let Ok(mut f) = std::fs::OpenOptions::new().append(true).open("kill.txt") { use std::io::Write; let _ = writeln!(f, "{k}"); } fl.push(k) }
                else { exact += 1; if tr < btrue.0 - 0.4 { let (b, u) = flips(&c.t); btrue = (tr, show(&u), c.h.clone()); println!("  EXACT true {tr:.1} bits {b} smooth {:.1} by{}", c.sm, c.h); if tr < 11038.0 { std::fs::write(format!("found/{}-{b}-{tag}.src", tr.ceil()), show(&u) + "\n").unwrap() } } if c.sm < bsm.0 - 0.4 { bsm = (c.sm, show(&c.t), c.h.clone()) } c.l = 0; used[bd] += 1; *cls.entry(key).or_insert(0) += 1; ex.push(c); continue } }
            if fl.len() <= cap && c.l < 2 && lused[bd] < (wl + 3) / 4 { lt += 1; fl.sort(); let s = fl.iter().fold(7u64, |h, x| (h ^ *x as u64).wrapping_mul(0x100000001b3)); let e = sig.entry(s).or_insert(0); *e += 1; if *e <= 4 { c.l += 1; lused[bd] += 1; lo.push(c) } } }
        println!("depth {d}: opened {done} of {nb}, priced candidates {nc}, exact kept {} {used:?}, unsafe waypoints kept {} (of {lt}), cut {cut}; best true {:.1}, best smooth {:.1}; dearest kept {:+.1}; {:.0} cpu s", ex.len(), lo.len(), btrue.0, bsm.0, ex.last().map_or(0.0, |x| x.sm - s0), cpu() - t0);
        ex.extend(lo); for c in &mut ex { c.t = uniq(&c.t, &mut vec![]) } beam = ex; if beam.is_empty() { why = "nothing left"; break 'lev } if why != "depth reached" { break 'lev } }
    println!("END ({why}) made {made} repeats {dup} not closed {open} priced {priced} tested {tested} exact {exact}; true {start_true:.1} -> {:.1}, best smooth {:.1}\nBEST-TRUE by{}\n{}\nBEST-SMOOTH by{}\n{}", btrue.0, bsm.0, btrue.2, btrue.1, bsm.2, bsm.1);
}
