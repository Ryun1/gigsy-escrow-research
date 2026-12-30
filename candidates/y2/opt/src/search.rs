//! superopt check SEEDS.tok | superopt search SEEDS.tok END_UNIX THREADS TEMP WILD SEED
#[allow(unused_imports)] use crate::{data::*, eval::*, moves::*, term::*};
use std::sync::{Mutex, atomic::{AtomicU64, Ordering::Relaxed}}; use std::collections::HashMap; use std::io::Write;
pub const SETS: [&str; 15] = ["awards", "refunds", "marker", "grid", "redeem", "targeted", "deco", "fuzz", "extra", "samekey", "ledger", "swap", "datumw", "slip", "stored"];
pub fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
pub fn price(m: &mut M, c: &Code, aw: &[Group], cap: f64) -> Option<f64> { let n = aw.len() as f64; let mut s = 0.0; for g in aw { if !m.run(c, g.runs[0]) { return None } s += m.cost(); if s > cap * n { return None } } Some(s / n) }
pub fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
static REP: Mutex<Vec<String>> = Mutex::new(Vec::new());
static ISL: AtomicU64 = AtomicU64::new(0);
struct Sh { nseed: AtomicU64, kill: Mutex<Vec<u32>>, elite: Mutex<Vec<(f64, u32, f64, String)>>, best: Mutex<(f64, f64)>, props: AtomicU64, evals: AtomicU64, acc: AtomicU64, fulls: AtomicU64, filt: AtomicU64, sr: AtomicU64 }
pub fn main() {
    let a: Vec<String> = std::env::args().collect(); let mut db = Db::default(); db.byte(b""); let mut gs = vec![]; let mut given = false;
    for (i, s) in SETS.iter().enumerate() { let p = format!("cases/{s}.txt"); if std::path::Path::new(&p).exists() { let st = gs.len(); db.load(&p, i as u8, &mut gs); if let Ok(w) = std::fs::read_to_string(format!("cases/{s}.want")) { let w: Vec<bool> = w.lines().map(|l| l == "1").collect(); assert_eq!(w.len(), gs.len() - st, "{s}.want"); for (g, w) in gs[st..].iter_mut().zip(w) { g.want = w } given = true } } }
    let real_s = std::fs::read_to_string("cases/real.tok").unwrap(); for w in real_s.split_whitespace() { if w.starts_with('x') && w.len() % 2 == 1 { let b: Option<Vec<u8>> = (0..(w.len() - 1) / 2).map(|i| u8::from_str_radix(&w[2 * i + 1..2 * i + 3], 16).ok()).collect(); if let Some(b) = b { db.byte(&b); } } }
    { let a = db.node(b'C', 0, vec![]); let b = db.node(b'C', 1, vec![]); db.node(b'L', 0, vec![a, b]); } let db: &'static Db = Box::leak(Box::new(db)); let seeds: Vec<String> = std::fs::read_to_string(&a[2]).unwrap().lines().map(|s| s.to_string()).collect();
    let nt = 2; let t0 = std::time::Instant::now(); let ch = gs.len() / nt + 1;
    // the exporter's .want files hold the reference's answers; without them the reference is run here
    if !given { std::thread::scope(|s| { for c in gs.chunks_mut(ch) { let r = &real_s; std::thread::Builder::new().stack_size(1 << 28).spawn_scoped(s, move || { let c0 = compile(&read(r), db).unwrap(); let mut m = M::new(db); m.max = 60000; for g in c { g.want = g.runs.iter().all(|&x| m.run(&c0, x)) } }).unwrap(); } }); }
    let yes = gs.iter().filter(|g| g.want).count(); eprintln!("{} groups, {yes} allowed, labelled in {:.1?}", gs.len(), t0.elapsed());
    let mut r = Rng(12345); for i in (1..gs.len()).rev() { let j = r.n(i + 1); gs.swap(i, j) }
    let aw: Vec<Group> = gs.iter().filter(|g| g.set == 0).map(|g| Group { runs: g.runs.clone(), want: true, set: 0 }).collect(); assert!(!aw.is_empty(), "no awards that the reference allows");
    let gs: &'static [Group] = Box::leak(gs.into_boxed_slice()); let aw: &'static [Group] = Box::leak(aw.into_boxed_slice());
    if a[1] == "check" || a[1] == "dump" {
        for s in &seeds { let t = read(s); let c = compile(&t, db).unwrap(); let mut m = M::new(db); let b = bits(&t, 24); let t1 = std::time::Instant::now(); let mut bad = HashMap::new(); let mut nb = 0; for g in gs { if !ok(&mut m, &c, g) { *bad.entry(SETS[g.set as usize]).or_insert(0) += 1; nb += 1; if nb >= 20 { break } } }
            let rt = price(&mut m, &c, aw, 1e9); println!("{b} bits, rt {rt:?}, award {:.2}, differences {bad:?}, {:.1?}", award(b, rt.unwrap_or(0.0)), t1.elapsed()); if a[1] == "dump" { println!("{}", show(&t)) } }
        return;
    }
    if a[1] == "pack" { for s in &seeds { let t = read(s); let mut m = M::new(db); let c = compile(&t, db).unwrap(); let rt = price(&mut m, &c, aw, 1e9).unwrap(); let a0 = award(bits(&t, 24), rt); println!("raw {} bits {} award {a0:.1}", rbits(&t), bits(&t, 24)); if let Some((u, a2)) = pack(&t, db, gs, aw, &[], a[3].parse().unwrap(), a0 - 0.5) { let p = format!("found/{}-{}-pack.src", a2.ceil(), bits(&u, 24)); std::fs::write(&p, show(&u) + "\n").unwrap(); println!("  {p} award {a2:.1}") } } return }
    if a[1] == "kills" { return crate::beam::kills(&seeds, db, gs) } if a[1] == "beam" { return crate::beam::beam(&a, &seeds, db, gs, aw) }
    if a[1] == "xover" { return crate::xover::main(&a, &seeds, db, gs, aw) }
    if a[1] == "exh" { return exh(&seeds, db, gs, aw, a[3].parse().unwrap()) }
    let end: u64 = a[3].parse().unwrap(); let nt: usize = a[4].parse().unwrap(); let temp: f64 = a[5].parse().unwrap(); let wild: f64 = a[6].parse().unwrap(); let sd: u64 = a[7].parse().unwrap(); let tag = a.get(8).cloned().unwrap_or("x".into());
    // starting filter: refunds, a spread of allowed and refused transactions, and any killers earlier runs found
    let mut kill: Vec<u32> = vec![]; for (set, n) in [(1u8, 2), (2, 12), (3, 24), (4, 24), (5, 40), (6, 25), (7, 10), (9, 16), (10, 12), (11, 30), (12, 24), (13, 60), (14, 60)] { let mut y = 0; let mut z = 0; for (i, g) in gs.iter().enumerate() { if g.set == set { if g.want && y < n / 6 + 1 { y += 1; kill.push(i as u32) } else if !g.want && z < n { z += 1; kill.push(i as u32) } } } }
    let sh = Sh { nseed: 0.into(), kill: Mutex::new(kill), elite: Mutex::new(vec![]), best: Mutex::new((1e9, 1e9)), props: 0.into(), evals: 0.into(), acc: 0.into(), fulls: 0.into(), filt: 0.into(), sr: 0.into() };
    for s in &seeds { let t = read(s); let Some(c) = compile(&t, db) else { continue }; let mut m = M::new(db); let b = bits(&t, 24); let bad = (gs[..gs.len().min(12000)].iter().any(|g| !ok(&mut m, &c, g)) || gs.iter().any(|g| matches!(g.set, 1 | 2 | 9 | 12 | 13 | 14) && !ok(&mut m, &c, g))) as u32; let rt = price(&mut m, &c, aw, 1e9); eprintln!("seed {b} bits rt {rt:?} differences {bad}"); if let (0, Some(rt)) = (bad, rt) { let sm = 5.5 * rbits(&t) as f64 + rt; sh.elite.lock().unwrap().push((sm, b, rt, s.clone())); let mut q = sh.best.lock().unwrap(); q.0 = q.0.min(sm); q.1 = q.1.min(award(b, rt)) } }
    let ns = sh.elite.lock().unwrap().len() as u64; sh.nseed.store(ns, Relaxed); eprintln!("{ns} safe seeds");
    if let Ok(p) = std::env::var("REPAIR") { *REP.lock().unwrap() = std::fs::read_to_string(p).unwrap().lines().map(|s| s.to_string()).collect() }
    let srn: usize = std::env::var("SR").map_or(2, |x| x.parse().unwrap());
    std::thread::scope(|s| { for k in 0..nt { let (sh, tag) = (&sh, &tag); std::thread::Builder::new().stack_size(1 << 30).spawn_scoped(s, move || if k % 4 >= 4 - srn { shrink(db, gs, aw, sh, k as u64 + 97 * sd, end, tag) } else { chain(db, gs, aw, sh, k as u64 + 97 * sd, end, temp * [1.0, 0.5, 2.0, 1.4][k % 4], wild, tag) }).unwrap(); }
        while now() < end { std::thread::sleep(std::time::Duration::from_secs(30)); let b = *sh.best.lock().unwrap(); eprintln!("{:.0?} props {} evals {} acc {} sr {} fulls {} filt {} killers {} elites {} best smooth {:.1} award {:.1}", t0.elapsed(), sh.props.load(Relaxed), sh.evals.load(Relaxed), sh.acc.load(Relaxed), sh.sr.load(Relaxed), sh.fulls.load(Relaxed), sh.filt.load(Relaxed), sh.kill.lock().unwrap().len(), sh.elite.lock().unwrap().len(), b.0, b.1) } });
    let mut e = sh.elite.into_inner().unwrap(); e.sort_by(|a, b| a.0.total_cmp(&b.0)); let mut f = std::fs::File::create(format!("found/pool-{tag}.txt")).unwrap(); for x in e.iter().take(400) { writeln!(f, "{:.1} {} {:.1} {}", x.0, x.1, x.2, show(&read(&x.3))).unwrap() }
}
fn now() -> u64 { std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_secs() }
fn chain(db: &'static Db, gs: &'static [Group], aw: &'static [Group], sh: &Sh, seed: u64, end: u64, temp: f64, wild: f64, tag: &str) {
    let mut r = Rng(seed.wrapping_mul(0x9E3779B97F4A7C15) | 1); for _ in 0..20 { r.u(); } let mut m = M::new(db); m.max = 1200; let mut kill = sh.kill.lock().unwrap().clone(); let mut nk = kill.len(); let mut known: HashMap<u64, bool> = HashMap::new(); let mut memo: HashMap<u64, f32, std::hash::BuildHasherDefault<Id>> = Default::default(); let mut ver: std::collections::HashSet<u64, std::hash::BuildHasherDefault<Id>> = Default::default();
    'restart: loop {
        let oth: Vec<T> = { let e = sh.elite.lock().unwrap(); (0..e.len().min(40)).map(|_| read(&e[r.n(e.len())].3)).collect() };
        let (mut cur, mut cs) = { let e = sh.elite.lock().unwrap(); let bs = e.iter().map(|x| x.0).fold(1e9, f64::min); let near: Vec<&(f64, u32, f64, String)> = e.iter().filter(|x| x.0 < bs + 120.0).collect(); let isl = std::env::var("ISLAND").is_ok(); let x = if isl { &e[ISL.fetch_add(1, Relaxed) as usize % sh.nseed.load(Relaxed) as usize] } else if r.p(0.05) || near.is_empty() { &e[r.n(e.len())] } else { near[r.n(near.len())] }; (read(&x.3), x.0) };
        let mut crt = cs - 5.5 * rbits(&cur) as f64; let mut safe = (cur.clone(), cs, crt); let s0 = cs; let mut lb = cs; let mut lbt = cur.clone(); let life = if std::env::var("ISLAND").is_ok() { 130_000 } else { 80_000 + r.n(320_000) }; let mut n = 0; let mut since = 0; let mut home = (cur.clone(), cs, crt); let a0 = r.n(aw.len()); let mut c0 = { let c = compile(&cur, db).unwrap(); m.max = 6000; m.run(&c, aw[a0].runs[0]); m.cost() }; let (mut ph, mut per, mut hot) = (0usize, 3000usize, temp);
        let t = temp * (0.5 + r.f()); let w = if r.p(0.25) { 0.0 } else { wild * (0.3 + 1.4 * r.f()) };
        while n < life {
            n += 1; if n % 1000 == 0 { sh.props.fetch_add(1000, Relaxed); if now() >= end { return } let g = sh.kill.lock().unwrap(); if g.len() > nk { for &x in &g[nk..] { kill.insert(0, x) } nk = g.len() } }
            // sawtooth: a hot kick, then a quench; the outcome replaces the start of the period or is dropped
            if ph >= per { ph = 0; let keep = cs <= home.1 + 1e-9 || r.f() < (-(cs - home.1) / t).exp(); if keep { home = (cur.clone(), cs, crt) } else { cur = home.0.clone(); cs = home.1; crt = home.2; let c = compile(&cur, db).unwrap(); m.max = 6000; m.run(&c, aw[a0].runs[0]); c0 = m.cost() } per = [1500, 4000, 10000, 30000][r.n(4)]; hot = t * (2.0 + 8.0 * r.f() * r.f()); }
            ph += 1; let z = ph as f64 / per as f64; let tt = if z < 0.12 { hot } else if z < 0.6 { hot * (1.0 - (z - 0.12) / 0.48).powi(2) + 1.0 } else { 0.7 };
            let mut u = match step(&cur, &mut r, w, &oth) { Some(u) => u, _ => continue }; let mut more = r.f(); while more < 0.4 { u = uniq(&u, &mut vec![]); if let Some(x) = step(&u, &mut r, w, &oth) { u = x } more = r.f() }
            let u = uniq(&u, &mut vec![]); if u.sz > 330 { continue } let b = bits(&u, 24); let bs = 5.5 * rbits(&u) as f64; let cap = (cs - tt * r.f().max(1e-9).ln()).min(home.1 + 170.0); if bs + crt * 0.8 > cap { continue }
            let h = hash(&u, &mut vec![]); let mut hit = None;
            if let Some(&q) = memo.get(&h) { if q < 0.0 || bs + q as f64 > cap { continue } hit = Some(q) }
            let Some(c) = compile(&u, db) else { continue }; m.max = 1200;
            let rt = if let Some(q) = hit { q as f64 } else { sh.evals.fetch_add(1, Relaxed);
                // one award first: skip the other eleven when it is already clearly too dear
                if !m.run(&c, aw[a0].runs[0]) { memo.insert(h, -1.0); continue } if m.cost() - c0 + crt + bs > cap + 25.0 { continue }
                match price(&mut m, &c, aw, 1e9) { Some(x) => { if memo.len() > 6_000_000 { memo.clear(); ver.clear() } memo.insert(h, x as f32); x } None => { memo.insert(h, -1.0); continue } } };
            let s = bs + rt; if s > cap { continue }
            if !ver.contains(&h) { sh.filt.fetch_add(1, Relaxed); m.max = 6000; let mut good = true; for i in 0..kill.len() { if !ok(&mut m, &c, &gs[kill[i] as usize]) { if i > 4 { let x = kill.remove(i); kill.insert(i / 3, x) } good = false; break } } if !good { memo.insert(h, -1.0); continue } ver.insert(h); }
            cur = u; cs = s; crt = rt; m.max = 1200; m.run(&c, aw[a0].runs[0]); c0 = m.cost(); sh.acc.fetch_add(1, Relaxed); since += 1; if cs < lb - 1e-6 { lbt = cur.clone(); } if std::env::var("DBG").is_ok() && r.p(0.0005) { eprintln!("  seed {seed} T {tt:.1} w {w:.2} cur {cs:.0} lb {lb:.0} sz {}", cur.sz) } lb = lb.min(cs);
            let (b0, b1) = *sh.best.lock().unwrap(); let aw_ = award(b, rt); let rec = s < b0 - 1e-6 || aw_ < b1 - 1e-6;
            if rec || since > 4000 || (s < b0 + 25.0 && since > 700) {
                since = 0; let h = hash(&cur, &mut vec![]) ^ rec as u64; let good = *known.entry(h).or_insert_with(|| (full(&mut m, &c, if rec { gs } else { &gs[..gs.len().min(60000)] }, sh) && gs.iter().all(|g| !matches!(g.set, 2 | 9 | 13 | 14) || self::ok(&mut m, &c, g)))); if known.len() > 1_000_000 { known.clear() }
                if !good { memo.clear(); ver.clear(); cur = safe.0.clone(); cs = safe.1; crt = safe.2; lb = cs; home = safe.clone(); ph = 0; let c = compile(&cur, db).unwrap(); m.run(&c, aw[a0].runs[0]); c0 = m.cost(); continue }
                safe = (cur.clone(), cs, crt);
                let mut e = sh.elite.lock().unwrap(); if cs < b0 + 220.0 && !e.iter().any(|x| x.1 == b && (x.2 - rt).abs() < 0.05) { e.push((s, b, rt, tok(&cur))); if e.len() > 600 && std::env::var("ISLAND").is_err() { e.sort_by(|a, b| a.0.total_cmp(&b.0)); e.truncate(400) } } drop(e);
                if rec { let mut q = sh.best.lock().unwrap(); if s < q.0 - 1e-6 || aw_ < q.1 - 1e-6 { q.0 = q.0.min(s); q.1 = q.1.min(aw_); drop(q); let p = format!("found/{}-{b}-{tag}.src", aw_.ceil()); std::fs::write(&p, show(&cur) + "\n").unwrap(); println!("NEW {p} smooth {s:.1} bits {b} raw {} rt {rt:.1} award {aw_:.2}", rbits(&cur)); lb = lb.min(s); if let Some((t, a2)) = pack(&cur, db, gs, aw, &sh.kill.lock().unwrap().clone(), 400, aw_ - 1.0) { let p = format!("found/{}-{}-{tag}-pack.src", a2.ceil(), bits(&t, 24)); std::fs::write(&p, show(&t) + "\n").unwrap(); println!("NEW {p} packed award {a2:.2}"); let mut q = sh.best.lock().unwrap(); q.1 = q.1.min(a2) } } }
            }
        }
        if std::env::var("ISLAND").is_ok() && lb < s0 - 1e-6 { let c = compile(&lbt, db).unwrap(); let good = full(&mut m, &c, gs, sh); eprintln!("island {s0:.1} -> {lb:.1} safe {good}"); if good { std::fs::write(format!("found/isl/{:.0}-from-{:.0}.src", lb, s0), show(&lbt) + "\n").unwrap() } }
        continue 'restart;
    }
}
fn full(m: &mut M, c: &Code, gs: &[Group], sh: &Sh) -> bool {
    sh.fulls.fetch_add(1, Relaxed); m.max = 6000; let mut bad = vec![]; let mut sets = [0; 15];
    for (i, g) in gs.iter().enumerate() { if !ok(m, c, g) { if sets[g.set as usize] < 2 { bad.push(i as u32) } sets[g.set as usize] += 1; if bad.len() >= 5 { break } } }
    if bad.is_empty() { return true } let mut k = sh.kill.lock().unwrap(); for b in bad { if !k.contains(&b) { k.push(b) } } false
}

#[derive(Default)] struct Id(u64); impl std::hash::Hasher for Id { fn finish(&self) -> u64 { self.0 } fn write(&mut self, _: &[u8]) {} fn write_u64(&mut self, x: u64) { self.0 = x } }

/// every small term at every position of every seed; prints whatever stays equal and costs at most `slack` more
fn exh(seeds: &[String], db: &'static Db, gs: &'static [Group], aw: &'static [Group], slack: f64) {
    use crate::term::K as Kc;
    let next = AtomicU64::new(0); let jobs: Vec<(usize, u32)> = seeds.iter().enumerate().flat_map(|(i, s)| (1..read(s).sz).map(move |p| (i, p))).collect(); let out = Mutex::new(std::collections::HashSet::new()); let kill = Mutex::new(Vec::<u32>::new());
    std::thread::scope(|sc| { for _ in 0..1 { let (next, jobs, out, kill) = (&next, &jobs, &out, &kill); std::thread::Builder::new().stack_size(1 << 30).spawn_scoped(sc, move || {
        let mut m = M::new(db); let mut n = 0u64;
        loop { let j = next.fetch_add(1, Relaxed) as usize; if j >= jobs.len() { return } let (si, pos) = jobs[j]; let root = read(&seeds[si]); let mut scope = vec![]; let old = at(&root, pos, &mut scope);
            let c0 = compile(&root, db).unwrap(); m.max = 6000; let base = 5.5 * bits(&root, 24) as f64 + price(&mut m, &c0, aw, 1e9).unwrap(); let b0 = bits(&root, 24); if j % 100 == 0 { eprintln!("{j}/{} base {base:.1}", jobs.len()) }
            let vs: Vec<T> = scope.iter().map(|x| v(*x)).collect(); let bs: Vec<T> = (0..30u8).filter(|b| *b != 24 && *b != 27).map(bi).collect(); let ks: Vec<T> = vec![mk(N::K(Kc::U)), mk(N::K(Kc::B(false))), mk(N::K(Kc::B(true))), mk(N::K(Kc::I(0))), mk(N::K(Kc::I(1)))];
            let at0: Vec<T> = vs.iter().chain(&bs).chain(&ks).cloned().collect(); let fun: Vec<T> = vs.iter().chain(&bs).cloned().collect(); let (x, y) = (fresh(0), fresh(0));
            let mut ts: Vec<T> = at0.clone(); ts.push(err()); ts.push(lam(x, v(x))); let mut one = vec![]; for f in &fun { for a in &at0 { one.push(app(f.clone(), a.clone())) } }
            for a in &at0 { ts.push(lam(x, a.clone())); ts.push(lams(&[x, y], a.clone())) } for f in &fun { ts.push(lam(x, app(f.clone(), v(x)))); ts.push(lam(x, app(v(x), f.clone()))); ts.push(app(f.clone(), old.clone())); ts.push(app(old.clone(), f.clone())) }
            if let N::C(s, b) = &old.n { for a in &at0 { ts.push(case(a.clone(), b.clone())); for i in 0..b.len() { let mut q = b.clone(); q[i] = a.clone(); ts.push(case(s.clone(), q)) } let mut q = b.clone(); q.push(a.clone()); ts.push(case(s.clone(), q)); let mut q = b.clone(); q.insert(0, a.clone()); ts.push(case(s.clone(), q)) } }
            for s in &vs { for a in &at0 { ts.push(case(s.clone(), vec![a.clone()])); ts.push(case(s.clone(), vec![a.clone(), old.clone()])); ts.push(case(s.clone(), vec![old.clone(), a.clone()])); if (29..56).contains(&bits(&old, 0)) { for b in &at0 { ts.push(case(s.clone(), vec![a.clone(), b.clone()])) } } } }
            if (25..56).contains(&bits(&old, 0)) { for f in &fun { for u in &one { if bits(f, 0) + bits(u, 0) < bits(&old, 0) + 8 { ts.push(app(f.clone(), u.clone())); } } } } ts.extend(one);
            for t in ts { n += 1; let u = put(&root, pos, &t); let b = bits(&u, 24); if b > b0 + 14 { continue } let Some(c) = compile(&u, db) else { continue }; m.max = 1200; if !m.run(&c, aw[n as usize % aw.len()].runs[0]) || eq(&t, &old) { continue }
                let Some(rt) = price(&mut m, &c, aw, base + slack - 5.5 * b as f64) else { continue }; m.max = 6000;
                let ks = kill.lock().unwrap().clone(); if ks.iter().any(|&k| !ok(&mut m, &c, &gs[k as usize])) { continue }
                if let Some(k) = (0..gs.len()).find(|&k| !ok(&mut m, &c, &gs[k])) { let mut q = kill.lock().unwrap(); q.insert(0, k as u32); continue }
                let u = uniq(&u, &mut vec![]); if out.lock().unwrap().insert(hash(&u, &mut vec![])) { let s = 5.5 * b as f64 + rt; println!("{:+.1} seed {si} bits {b} award {:.1} | {} => {}", s - base, award(b, rt), show(&old).chars().take(90).collect::<String>(), show(&t).chars().take(90).collect::<String>()); std::fs::write(format!("found/exh/{}-{b}-{si}-{n}.src", s as u32), show(&u) + "\n").unwrap(); } }
        } }).unwrap(); } });
}

/// one edit that saves bits, then one to three that may repair it; no uphill walk, so nothing is spent on plateaus
fn shrink(db: &'static Db, gs: &'static [Group], aw: &'static [Group], sh: &Sh, seed: u64, end: u64, tag: &str) {
    let mut r = Rng(seed.wrapping_mul(0x9E3779B97F4A7C15) | 1); for _ in 0..20 { r.u(); } let mut m = M::new(db); let mut n = 0u64; let mut seen: std::collections::HashSet<u64, std::hash::BuildHasherDefault<Id>> = Default::default();
    loop {
        if now() >= end { return }
        let (bases, oth): (Vec<(T, u32, f64)>, Vec<T>) = { let e = sh.elite.lock().unwrap(); let bs = e.iter().map(|x| x.0).fold(1e9, f64::min); let near: Vec<_> = e.iter().filter(|x| x.0 < bs + 45.0).collect(); ((0..12).map(|_| near[r.n(near.len())]).map(|x| (read(&x.3), x.1, x.0)).collect(), (0..e.len().min(30)).map(|_| read(&e[r.n(e.len())].3)).collect()) };
        let rep = REP.lock().unwrap().clone(); let isrep = !rep.is_empty(); let bases: Vec<(T, u32, f64)> = if isrep { (0..12).map(|_| { let t = read(&rep[r.n(rep.len())]); let b = bits(&t, 24); (t, b, 0.0) }).collect() } else { bases }; let (bs, ba) = *sh.best.lock().unwrap(); let kill = sh.kill.lock().unwrap().clone();
        for _ in 0..60000 {
            n += 1; if n % 1000 == 0 { sh.props.fetch_add(1000, Relaxed); sh.sr.fetch_add(1000, Relaxed); }
            let (t, b, _) = &bases[r.n(bases.len())]; let u = if isrep { t.clone() } else { let Some(u) = wild(t, &mut r) else { continue }; if bits(&u, 24) + 4 > *b { continue } u }; let u = uniq(&u, &mut vec![]);
            // several repairs tried for each cut
            for _ in 0..6 {
                let mut u = u.clone(); let k = 1 + (r.f() * r.f() * 3.0) as usize; let mut ok = true; for _ in 0..k { match if r.p(0.8) { wild(&u, &mut r) } else { step(&u, &mut r, 0.3, &oth) } { Some(x) => u = if k > 1 { uniq(&x, &mut vec![]) } else { x }, None => { ok = false; break } } } if !ok || u.sz < 60 { continue }
                let b = bits(&u, 24); let rbf = 5.5 * rbits(&u) as f64; if rbf + 2600.0 > bs + 25.0 { continue } let Some(c) = compile(&u, db) else { continue }; m.max = 1200; if !m.run(&c, aw[r.n(aw.len())].runs[0]) { continue } if rbf + m.cost() > bs + 900.0 { continue }
                if !seen.insert(hash(&u, &mut vec![])) { continue } if seen.len() > 4_000_000 { seen.clear() } sh.evals.fetch_add(1, Relaxed);
                let Some(rt) = price(&mut m, &c, aw, bs + 25.0 - rbf) else { continue }; m.max = 6000; if kill.iter().any(|&k| !ok_(&mut m, &c, &gs[k as usize])) { continue }
                let s = rbf + rt; let u = uniq(&u, &mut vec![]); let rec = s < bs - 1e-6 || award(b, rt) < ba - 1e-6; if !(full(&mut m, &c, if rec { gs } else { &gs[..gs.len().min(60000)] }, sh) && gs.iter().all(|g| !matches!(g.set, 2 | 9 | 13 | 14) || self::ok(&mut m, &c, g))) { break }
                let mut e = sh.elite.lock().unwrap(); if !e.iter().any(|x| x.1 == b && (x.2 - rt).abs() < 0.05) { e.push((s, b, rt, tok(&u))) } drop(e); if rec { let mut q = sh.best.lock().unwrap(); let w = award(b, rt); if s < q.0 - 1e-6 || w < q.1 - 1e-6 { q.0 = q.0.min(s); q.1 = q.1.min(w); drop(q); let p = format!("found/{}-{b}-{tag}-sr.src", w.ceil()); std::fs::write(&p, show(&u) + "\n").unwrap(); println!("NEW {p} smooth {s:.1} bits {b} rt {rt:.1} award {w:.2}"); } }
            }
        }
    }
}
fn ok_(m: &mut M, c: &Code, g: &Group) -> bool { ok(m, c, g) }

/// same meaning, same real bits (or up to 4 more), different filler: a walk over every rewrite that only moves code across the constant
pub fn pack(t: &T, db: &'static Db, gs: &'static [Group], aw: &'static [Group], kill: &[u32], nodes: usize, below: f64) -> Option<(T, f64)> {
    let mut m = M::new(db); let mut r = Rng(0x1234567); let r0 = rbits(t); let mut seen: std::collections::HashSet<u64> = Default::default(); seen.insert(hash(t, &mut vec![])); let mut q = std::collections::VecDeque::from([(t.clone(), r0)]); let mut best = below; let mut out = None; let mut n = 0;
    let start: Vec<u32> = (0..gs.len().min(3000) as u32).chain(gs.iter().enumerate().filter(|(_, g)| g.set == 1).map(|x| x.0 as u32)).collect();
    while let Some((t, rt0)) = q.pop_front() { n += 1; if n > nodes { break } let _ = rt0;
        for i in 0..t.sz { let e = at(&t, i, &mut vec![]); for o in local(&e, &mut r) { let u = put(&t, i, &o); let rb = rbits(&u); if rb > r0 + 4 { continue } let u = uniq(&u, &mut vec![]); if !seen.insert(hash(&u, &mut vec![])) { continue }
            let b = bits(&u, 24); let Some(c) = compile(&u, db) else { continue }; m.max = 1200; if rb <= r0 || award(b, 0.0) + 2550.0 < best { if let Some(rt) = price(&mut m, &c, aw, 1e9) { let a = award(b, rt); m.max = 6000; if rt < 2.0 * 1500.0 && !kill.iter().chain(&start).any(|&k| !ok(&mut m, &c, &gs[k as usize])) {
                if a < best - 1e-6 && (0..gs.len()).all(|k| ok(&mut m, &c, &gs[k])) { best = a; out = Some((u.clone(), a)) } if rb <= r0 && q.len() < nodes { q.push_back((u, rb)) } } } } } } }
    out
}
