//! superopt kills UNSAFE.tok : adds the first failing cases of every inexact program to kill.txt
//! superopt beam SEEDS.tok END THREADS TAG : up to three edits that need not keep the meaning; the last one must land on an exact program
use crate::term::K as Kc; use crate::{data::*, eval::*, moves::*, search::*, term::*, term::N::*}; use std::collections::{HashSet, BTreeMap}; use std::sync::{Mutex, atomic::{AtomicU64, Ordering::Relaxed}}; use std::io::Write;
fn now() -> u64 { std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_secs() }
pub fn load_kills(n: usize) -> Vec<u32> { let mut k: Vec<u32> = std::fs::read_to_string("kill.txt").unwrap_or_default().split_whitespace().filter_map(|x| x.parse().ok()).filter(|x| (*x as usize) < n).collect(); let mut s = HashSet::new(); k.retain(|x| s.insert(*x)); k }
pub fn save_kill(i: u32) { if let Ok(mut f) = std::fs::OpenOptions::new().create(true).append(true).open("kill.txt") { let _ = writeln!(f, "{i}"); } }
pub fn kills(seeds: &[String], db: &'static Db, gs: &'static [Group]) {
    let mut have: HashSet<u32> = load_kills(gs.len()).into_iter().collect(); let mut m = M::new(db); let mut n = 0; m.max = 3000;
    for s in seeds { let t = read(s); let Some(c) = compile(&t, db) else { continue }; if (0..gs.len()).filter(|&i| gs[i].set < 2 && !ok(&mut m, &c, &gs[i])).count() > 8 { continue }
        let mut per = [0u32; 15]; let mut old = [0u32; 15]; for (i, g) in gs.iter().enumerate().take(70000) { let k = g.set as usize; if per[k] >= 3 || old[k] >= 6 { continue } if !ok(&mut m, &c, g) { if have.contains(&(i as u32)) { old[k] += 1; continue } per[k] += 1; n += 1; have.insert(i as u32); save_kill(i as u32) } } }
    println!("{n} new killers, {} in all", have.len());
}
fn atoms(sc: &[u32]) -> Vec<T> { let mut o: Vec<T> = vec![]; for x in sc { o.push(v(*x)) } for b in 0..28u8 { if !matches!(b, 5 | 8 | 9 | 21 | 27) { o.push(bi(b)) } } for k in [Kc::U, Kc::B(false), Kc::B(true), Kc::I(0), Kc::I(1)] { o.push(mk(N::K(k))) } o }
/// every single edit
pub fn mutants(t: &T, sw: bool, md: i32, f: &mut dyn FnMut(T)) {
    for i in 0..t.sz { let mut sc = vec![]; let e = at(t, i, &mut sc); let mut o: Vec<T> = vec![]; let at0 = atoms(&sc); let e0 = rbits(&e) as i32; let z = || lam(fresh(0), mk(N::K(Kc::U)));
        if e.sz > 1 || !matches!(e.n, V(_)) || true { o.extend(at0.iter().cloned()) } o.push(err()); let x = fresh(0); o.push(lam(x, v(x))); let (x, y) = (fresh(0), fresh(0)); o.push(lams(&[x, y], v(y))); let _ = z;
        for a in &at0 { o.push(lam(fresh(0), a.clone())); o.push(app(e.clone(), a.clone())); if e.sz > 1 { o.push(app(a.clone(), e.clone())) } }
        o.push(lam(fresh(0), e.clone())); o.push(lams(&[fresh(0), fresh(0)], e.clone())); let u = mk(N::K(Kc::U)); let fl = mk(N::K(Kc::B(false)));
        for bs in [vec![u.clone()], vec![err(), u.clone()], vec![fl.clone()], vec![fl.clone(), err()], vec![lam(fresh(0), bi(HEAD))], vec![lam(fresh(0), bi(TAIL))], vec![bi(DROP)], vec![bi(24)]] { o.push(case(e.clone(), bs)) }
        for a in sc.iter() { o.push(case(v(*a), vec![e.clone()])); o.push(case(v(*a), vec![e.clone(), err()])); o.push(case(v(*a), vec![err(), e.clone()])); o.push(case(e.clone(), vec![v(*a)])); o.push(case(e.clone(), vec![err(), v(*a)])) }
        for j in 1..e.sz { let mut s2 = vec![]; let q = at(&e, j, &mut s2); if q.sz > 1 && free(&q).iter().all(|x| !s2.contains(x)) { o.push(q) } }
        match &e.n {
            L(x, b) => { for a in &at0 { o.push(sub(b, *x, a)) } if let L(y, c) = &b.n { o.push(lams(&[*y, *x], c.clone())) } }
            A(f, x) => { o.push(app(x.clone(), f.clone())); if let L(y, b) = &f.n { for a in &at0 { o.push(sub(b, *y, a)) } } if let A(g, y) = &f.n { o.push(apps(g.clone(), &[x.clone(), y.clone()])); o.push(app(g.clone(), x.clone())) } if let C(s, bs) = &f.n { o.push(case(s.clone(), bs.iter().map(|b| app(b.clone(), x.clone())).collect())) } }
            C(s, bs) => { let mut q = bs.clone(); q.insert(0, err()); o.push(case(s.clone(), q)); if bs.len() == 2 { o.push(case(s.clone(), vec![bs[1].clone(), bs[0].clone()])); o.push(case(s.clone(), vec![bs[0].clone()])); o.push(case(s.clone(), vec![bs[1].clone()])) } else { for a in &at0 { o.push(case(s.clone(), vec![bs[0].clone(), a.clone()])); o.push(case(s.clone(), vec![a.clone(), bs[0].clone()])) } } }
            _ => {}
        }
        for q in o { if rbits(&q) as i32 - e0 <= md && !eq(&q, &e) { f(put(t, i, &q)) } }
        // swap with any later disjoint subterm in scope
        if sw && e.sz < 60 { for j in i + e.sz..t.sz { let mut s2 = vec![]; let q = at(t, j, &mut s2); if q.sz < 60 && q.sz + e.sz > 2 && free(&q).iter().all(|x| sc.contains(x)) && free(&e).iter().all(|x| s2.contains(x)) && !eq(&q, &e) { f(put(&put(t, j, &e), i, &q)) } } }
    }
}
pub fn beam(a: &[String], seeds: &[String], db: &'static Db, gs: &'static [Group], aw: &'static [Group]) {
    let end: u64 = a[3].parse().unwrap(); let nt: usize = a[4].parse().unwrap(); let tag = &a[5]; let mut m = M::new(db); let t0 = std::time::Instant::now();
    let mut k0 = load_kills(gs.len()); if k0.len() > 900 { let mut r = Rng(77); while k0.len() > 900 { let i = r.n(k0.len()); k0.swap_remove(i); } } for (i, g) in gs.iter().enumerate() { if g.set == 1 { k0.insert(0, i as u32) } }
    let kill = Mutex::new(k0); type Job = (String, u8, f64, f64, String); // program, edits so far, its seed's smooth and true price, history
    let q: Mutex<BTreeMap<(u64, u64), Job>> = Mutex::new(BTreeMap::new()); let seen: Mutex<HashSet<u64>> = Mutex::new(HashSet::new()); let cnt = AtomicU64::new(0); let jobs = AtomicU64::new(0); let id = AtomicU64::new(0); let near = AtomicU64::new(0); let busy = AtomicU64::new(0);
    for (i, s) in seeds.iter().enumerate() { let t = read(s); let c = compile(&t, db).unwrap(); m.max = 6000; let rt = price(&mut m, &c, aw, 1e9).unwrap(); let sm = 5.5 * rbits(&t) as f64 + rt; seen.lock().unwrap().insert(hash(&t, &mut vec![])); q.lock().unwrap().insert((0, i as u64), (s.clone(), 0, sm, award(bits(&t, 24), rt), format!("s{i}"))); id.fetch_add(1, Relaxed); }
    std::thread::scope(|sc| { for _ in 0..nt { std::thread::Builder::new().stack_size(1 << 29).spawn_scoped(sc, || { let mut m = M::new(db);
        loop { if now() >= end { return } let j = { let mut g = q.lock().unwrap(); let j = g.pop_first(); if j.is_some() { busy.fetch_add(1, Relaxed); } j }; let Some(((pri, _), (s, d, s0, a0, hist))) = j else { if busy.load(Relaxed) == 0 { return } std::thread::sleep(std::time::Duration::from_millis(300)); continue };
            let t = read(&s); let n = jobs.fetch_add(1, Relaxed); if n % 10 == 0 || d == 0 { eprintln!("{:.0?} {hist} jobs {n} depth {d} pri {pri} tried {} near {} queue {} killers {}", t0.elapsed(), cnt.load(Relaxed), near.load(Relaxed), q.lock().unwrap().len(), kill.lock().unwrap().len()) }
            let mut ks = kill.lock().unwrap().clone(); let ct = compile(&t, db).unwrap(); m.max = 6000; let mut fl: Vec<u32> = ks.iter().cloned().filter(|&k| !ok(&mut m, &ct, &gs[k as usize])).collect(); { let mut r = Rng(n * 7919 + 13); for i in (1..fl.len()).rev() { let j = r.n(i + 1); fl.swap(i, j) } } let ft: HashSet<u32> = fl.iter().cloned().collect(); ks.retain(|k| !ft.contains(k));
            let rt0 = price(&mut m, &ct, aw, 1e9).unwrap_or(2600.0); let lim = s0 + if d == 0 { 14.0 } else { -0.4 }; let cap = match d { 0 => ks.len() * 35 / 100, _ => 0 }; let part = if d == 1 { fl.len() / 3 } else { 0 }; let mut stop = false;
            let md = ((lim - rt0 + if d == 0 { 90.0 } else { 36.0 }) / 5.5 - rbits(&t) as f64).floor() as i32; mutants(&t, d == 0, md, &mut |u| { if stop { return } let c0 = cnt.fetch_add(1, Relaxed); if c0 % 4096 == 0 && now() >= end { stop = true; return } let rb = rbits(&u); let Some(c) = compile(&u, db) else { return };
                m.max = 1000; let mut bad = 0; for (z, k) in fl.iter().enumerate() { if !ok(&mut m, &c, &gs[*k as usize]) { bad += 1; if bad > part || (z < 9 && bad > 2) { return } } }
                m.max = 1000; let Some(rt) = price(&mut m, &c, aw, lim - 5.5 * rb as f64) else { return }; let sm = 5.5 * rb as f64 + rt; m.max = 6000; let cap = if bad > 0 { ft.len() / 3 } else if d == 1 { ks.len() / 100 } else { cap }; for i in 0..ks.len() { if !ok(&mut m, &c, &gs[ks[i] as usize]) { if d > 0 && i > 8 { let x = ks.remove(i); ks.insert(i / 4, x) } bad += 1; if bad > cap { return } } }
                let u = uniq(&u, &mut vec![]); if !seen.lock().unwrap().insert(hash(&u, &mut vec![])) { return }
                if bad == 0 { let cheaper = sm < s0 - 0.4 || award(bits(&u, 24), rt) < a0 - 0.4; if let Some(i) = (0..if cheaper { gs.len() } else { 2500 }).find(|&i| !ok(&mut m, &c, &gs[i])) { bad = 1; save_kill(i as u32); ks.insert(0, i as u32); let mut g = kill.lock().unwrap(); if !g.contains(&(i as u32)) { g.insert(0, i as u32) } }
                    else { let aw_ = award(bits(&u, 24), rt); if cheaper { let p = format!("found/{}-{}-{tag}-{}.src", aw_.ceil(), rb, id.fetch_add(1, Relaxed)); std::fs::write(&p, show(&u) + "\n").unwrap(); println!("EXACT {p} smooth {sm:.1} ({:+.1}) raw {rb} award {aw_:.1} {hist} d{}", sm - s0, d + 1); q.lock().unwrap().insert((0, id.fetch_add(1, Relaxed)), (tok(&u), 0, sm, aw_, format!("{hist}*"))); return }
                        // same price, other shape: a fresh start, after the cheaper leads
                        q.lock().unwrap().insert((150 + (sm - s0).max(0.0) as u64 * 8, id.fetch_add(1, Relaxed)), (tok(&u), 0, s0, a0, format!("{hist}="))); return } }
                near.fetch_add(1, Relaxed); if d < 2 { let pri = ((bad as f64) * 1000.0 / (ks.len() + fl.len()) as f64 * 1.0 + (sm - s0).max(-90.0) * 2.0 + (s0 - sm - 90.0).max(0.0) * 0.5 + 200.0).max(1.0) as u64; let mut g = q.lock().unwrap(); g.insert((pri, id.fetch_add(1, Relaxed)), (tok(&u), d + 1, s0, a0, format!("{hist}.{bad}"))); if g.len() > 60000 { g.pop_last(); } }
            }); busy.fetch_sub(1, Relaxed);
        } }).unwrap(); } });
    eprintln!("end: jobs {} tried {} near {} queue {}", jobs.load(Relaxed), cnt.load(Relaxed), near.load(Relaxed), q.lock().unwrap().len());
}
