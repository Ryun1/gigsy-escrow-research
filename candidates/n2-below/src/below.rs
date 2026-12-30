//! below check FILE.tok | below run SEEDS.tok SECONDS SEED TAG [ARCHIVE_IN..]
//! Price is the constraint (award <= cap0()), weighted wrong answers per failure class the objective; the archive keeps the cheapest program per set of failing classes.
use crate::{data::*, eval::*, moves::*, term::*};
use std::collections::HashMap; use std::io::Write; use std::time::Instant;
fn cap0() -> f64 { static C: std::sync::OnceLock<f64> = std::sync::OnceLock::new(); *C.get_or_init(|| std::env::var("BUDGET").map_or(12727.0, |x| x.parse().unwrap())) }
const KEEP: f64 = 13300.0;
fn ok(m: &mut M, c: &Code, g: &Group) -> bool { g.runs.iter().all(|&x| m.run(c, x)) == g.want }
fn award(b: u32, rt: f64) -> f64 { let n = b / 8 + 1; ((n + if n < 256 { 2 } else { 3 }) * 44) as f64 + rt }
fn weight(n: &str) -> f64 {
    let has = |s: &str| n.contains(s);
    if n == "judge" || has("own-missing") { 0.05 } else if n == "many" || n == "two" { 0.2 } else if has("twolocks") { 0.25 } else if has("signe") || has("signers") { 0.35 } else if has("early") || has("nofinite") { 0.45 }
    else if has("fakewinner") { 1.0 } else if has("self") { 1.2 } else if has("samehash") && n.starts_with("ok-A-script") { 1.0 } else if has("unpaid") || has("underpaid") || has("split") || has("otherstake") || has("no-outputs") { 0.3 }
    else if has("extrafield") || has("nofield") || has("red-") || has("winner-") { 0.35 } else if has("datum") || has("purpose") { 0.4 } else { 0.3 }
}
struct E { award: f64, b: u32, rt: f64, loss: f64, tok: String, visits: u32 }
struct S { db: &'static Db, gs: Vec<Group>, nc: usize, w: Vec<f64>, panel: Vec<(u32, u8)>, pn: Vec<u32>, arch: HashMap<u64, E>, names: Vec<String>, best: f64, evals: u64, fulls: u64, tag: String, t0: Instant, by: Vec<Vec<u32>>, pseen: HashMap<u64, f64> }
impl S {
    fn price(&self, m: &mut M, c: &Code, cap: f64, b: u32) -> Option<f64> { let mut s = 0.0; let base = award(b, 0.0); m.max = 1500; for i in 0..12 { if !m.run(c, self.gs[i].runs[0]) { return None } s += m.cost(); if i == 0 && base + s > cap + 400.0 { return None } if base + s / 12.0 > cap { return None } } Some(s / 12.0) }
    fn full(&mut self, m: &mut M, c: &Code) -> (u64, f64, Vec<f64>) { self.fulls += 1; m.max = 5000; let mut mask = 0u64; let mut loss = 0.0; let mut fr = vec![0.0; self.nc];
        for k in 1..self.nc { let mut l = self.by[k].clone(); if k + 1 == self.nc && mask.count_ones() > 2 { l.truncate(120) } let mut bad = vec![]; for &i in &l { if !ok(m, c, &self.gs[i as usize]) { bad.push(i) } } if bad.is_empty() { continue }
            mask |= 1 << k; fr[k] = bad.len() as f64 / l.len() as f64; loss += self.w[k] * (0.4 + 0.6 * fr[k]);
            if self.pn[k] < 9 && !self.panel.iter().any(|(i, q)| *q as usize == k && bad.contains(i)) { let x = bad[(self.fulls % bad.len() as u64) as usize]; self.panel.push((x, k as u8)); self.pn[k] += 1; self.pseen.clear() } }
        (mask, loss, fr) }
    fn quick(&mut self, m: &mut M, c: &Code, w: &[f64], lim: f64) -> Option<(u64, f64)> { self.evals += 1; m.max = 3000; let mut mask = 0u64; let mut loss = 0.0;
        for j in 0..self.panel.len() { let (i, k) = self.panel[j]; let k = k as usize; if !ok(m, c, &self.gs[i as usize]) { loss += w[k] * 0.6 / self.pn[k] as f64; if mask >> k & 1 == 0 { mask |= 1 << k; loss += w[k] * 0.4 } if loss > lim { if j > 3 { let x = self.panel.remove(j); self.panel.insert(j / 2, x) } return None } } } Some((mask, loss)) }
    fn show_mask(&self, k: u64) -> String { (0..self.nc).filter(|i| k >> i & 1 == 1).map(|i| self.names[i].clone()).collect::<Vec<_>>().join(" ") }
    fn offer(&mut self, m: &mut M, t: &T, c: &Code, b: u32, rt: f64) -> (u64, f64) {
        let a = award(b, rt); let (mask, loss, _) = self.full(m, c); if a > KEEP { return (mask, loss) }
        let better = match self.arch.get(&mask) { Some(e) => a < e.award - 0.01 || (a < e.award + 0.01 && b < e.b), None => true };
        if better { let v = self.arch.get(&mask).map_or(0, |e| e.visits / 2); self.arch.insert(mask, E { award: a, b, rt, loss, tok: tok(t), visits: v });
            let n = mask.count_ones(); if a <= cap0() && (loss < self.best - 1e-9 || n == 0) { self.best = self.best.min(loss); println!("[{:.0?}] BEST loss {loss:.3} award {a:.1} bits {b} n {n}: {}", self.t0.elapsed(), self.show_mask(mask)); }
            if n <= 1 && a <= if n == 0 { 12815.0 } else { cap0() } { let p = format!("found/{}{}-{}-{b}.src", if n == 0 { "UNVERIFIED-" } else { "UNSAFE-" }, a.ceil(), self.show_mask(mask).replace(' ', "_")); std::fs::write(&p, show(t) + "\n").unwrap(); println!("WROTE {p}") } }
        (mask, loss)
    }
}
pub fn main() {
    let a: Vec<String> = std::env::args().collect(); let mut db = Db::default(); db.byte(b""); let mut gs = vec![]; db.load("cases/all.txt", 0, &mut gs); let names: Vec<String> = std::fs::read_to_string("cases/names.txt").unwrap().lines().map(|s| s.into()).collect(); let nc = names.len(); assert!(nc < 64);
    let real_s = std::fs::read_to_string("cases/real.tok").unwrap(); for w in real_s.split_whitespace() { if w.starts_with('x') && w.len() % 2 == 1 { let b: Option<Vec<u8>> = (0..(w.len() - 1) / 2).map(|i| u8::from_str_radix(&w[2 * i + 1..2 * i + 3], 16).ok()).collect(); if let Some(b) = b { db.byte(&b); } } }
    let db: &'static Db = Box::leak(Box::new(db)); let mut m = M::new(db); { let c0 = compile(&read(&real_s), db).unwrap(); m.max = 60000; for g in gs.iter_mut() { g.want = g.runs.iter().all(|&x| m.run(&c0, x)); let n = &names[g.set as usize]; let e = g.set == 0 || n.starts_with("ok-"); if g.set as usize + 1 < nc && !n.contains("bad-datum") && e != g.want { println!("label mismatch {n} want {}", g.want) } } }
    let by: Vec<Vec<u32>> = (0..nc).map(|k| (0..gs.len() as u32).filter(|&i| gs[i as usize].set as usize == k).collect()).collect(); let w: Vec<f64> = names.iter().map(|n| weight(n)).collect();
    let mut panel = vec![]; let mut pn = vec![0; nc]; for j in 0..3 { for k in 1..nc { if let Some(&i) = by[k].get(j) { panel.push((i, k as u8)); pn[k] += 1 } } }
    let mut s = S { db, gs, nc, w, panel, pn, arch: HashMap::new(), names, best: 1e9, evals: 0, fulls: 0, tag: a.get(5).cloned().unwrap_or("x".into()), t0: Instant::now(), by, pseen: HashMap::new() };
    println!("total weight {:.2}", s.w.iter().sum::<f64>());
    let seeds: Vec<T> = std::fs::read_to_string(&a[2]).unwrap().lines().map(|x| read(x)).collect();
    if a[1] == "check" { for (i, t) in seeds.iter().enumerate() { print!("{i} "); let b = bits(t, 24); let Some(c) = compile(t, db) else { println!("open term"); continue }; let rt = s.price(&mut m, &c, 1e9, b); let (k, l, fr) = s.full(&mut m, &c); println!("{b} bits award {:.1} loss {l:.3} n {} | {}", award(b, rt.unwrap_or(1e9)), k.count_ones(), (0..nc).filter(|i| k >> i & 1 == 1).map(|i| format!("{}:{:.0}%", s.names[i], 100.0 * fr[i])).collect::<Vec<_>>().join(" ")) } return }
    let secs: f64 = a[3].parse().unwrap(); let sqp: f64 = std::env::var("SQ").map_or(0.4, |x| x.parse().unwrap()); let sd: u64 = a[4].parse().unwrap(); let mut r = Rng(sd.wrapping_mul(0x9E3779B97F4A7C15) | 1); for _ in 0..20 { r.u(); }
    let mut safe: Vec<T> = vec![];
    for t in &seeds { let b = bits(t, 24); let Some(c) = compile(t, db) else { continue }; if let Some(rt) = s.price(&mut m, &c, 1e9, b) { let (k, _) = s.offer(&mut m, t, &c, b, rt); if k == 0 || safe.len() < 80 { safe.push(t.clone()) } } }
    for p in &a[6.min(a.len())..] { for l in std::fs::read_to_string(p).unwrap().lines() { let t = read(l.split_once('|').unwrap().1.trim()); let b = bits(&t, 24); let Some(c) = compile(&t, db) else { continue }; if let Some(rt) = s.price(&mut m, &c, KEEP, b) { s.offer(&mut m, &t, &c, b, rt); } } }
    println!("[{:.0?}] archive after seeds {}", s.t0.elapsed(), s.arch.len());
    // single deletions: each subterm replaced by one of its children, by an atom, or dropped from its application
    let del: usize = std::env::var("DEL").map_or(0, |x| x.parse().unwrap()); let z0: f64 = std::env::var("Z0").map_or(0.1, |x| x.parse().unwrap()); if del > 0 { for t in seeds.iter().take(del) { for i in 1..t.sz { let mut sc = vec![]; let old = at(t, i, &mut sc); let mut c: Vec<T> = kids(&old); c.extend([mk(N::K(K::U)), mk(N::K(K::B(false))), mk(N::K(K::B(true)))]); if let N::L(_, b) = &old.n { c.push(b.clone()) } if let N::C(_, bs) = &old.n { for b in bs { if let N::L(_, x) = &b.n { c.push(x.clone()); if let N::L(_, y) = &x.n { c.push(y.clone()) } } } } for x in sc.iter().rev().take(6) { c.push(v(*x)) }
        for e in c { let u = put(t, i, &e); if !closed(&u, &mut vec![]) { continue } let u = uniq(&u, &mut vec![]); let b = bits(&u, 24); let Some(c) = compile(&u, db) else { continue }; if let Some(rt) = s.price(&mut m, &c, KEEP, b) { s.offer(&mut m, &u, &c, b, rt); } } } }
        println!("[{:.0?}] archive after deletions {}", s.t0.elapsed(), s.arch.len()); }
    if std::env::var("GRAFT").is_ok() { graft(&mut s, &mut m, &seeds, secs); s.save(); return }
    let mut props = 0u64; let mut chains = 0; let mut last = s.t0.elapsed().as_secs_f64();
    while s.t0.elapsed().as_secs_f64() < secs {
        // parent: few weighted wrong answers, rarely visited; one chain in five starts above the budget and is pulled down
        let sq = r.p(sqp); let soft = !sq && r.p(0.25); let mut cap = if sq { KEEP } else if soft { cap0() + 150.0 + 300.0 * r.f() } else { cap0() }; let mut c: Vec<(f64, u64)> = s.arch.iter().filter(|(k, e)| e.award <= cap && (!soft || e.award > cap0()) && (!sq || (e.loss < 3.0 && k.count_ones() < 9))).map(|(k, e)| (e.loss + (if std::env::var("TOP").is_ok() { 0.0 } else { 0.04 }) * e.visits as f64 + (e.award - cap0()).max(0.0) / 400.0, *k)).collect(); if c.is_empty() { continue } c.sort_by(|a, b| a.0.total_cmp(&b.0));
        let j = ((r.f().powi(3)) * c.len().min(std::env::var("TOP").map_or(400, |x| x.parse().unwrap())) as f64) as usize; let mut key = c[j].1; if sq && r.p(z0) && s.arch.contains_key(&0) { key = 0 } let e = s.arch.get_mut(&key).unwrap(); e.visits += 1; let mut cur = read(&e.tok); let mut pr = e.award; chains += 1;
        let mut ks: Vec<u64> = c.iter().take(120).map(|x| x.1).collect(); for i in (1..ks.len()).rev() { let j = r.n(i + 1); ks.swap(i, j) } let mut oth: Vec<T> = ks.iter().take(14).map(|k| read(&s.arch[k].tok)).collect(); for _ in 0..10 { oth.push(safe[r.n(safe.len())].clone()) }
        let mut w: Vec<f64> = s.w.iter().map(|x| x * (1.2 * (r.f() - 0.5)).exp()).collect(); let t = if sq { 0.05 * (10.0f64).powf(r.f()) } else { 0.01 * (30.0f64).powf(r.f()) }; let nu = if sq { 0.01 } else { [0.0, 0.0002, 0.0006, 0.0015][r.n(4)] }; if sq { cap = pr + 130.0; for i in 0..s.nc { w[i] = if key >> i & 1 == 1 { 0.0 } else { 100.0 } } } let mu = if soft { 1.0 / 250.0 } else { 0.0 };
        let en = |l: f64, p: f64| l + nu * (p - cap0()) + mu * (p - cap0()).max(0.0); let c0 = compile(&cur, db).unwrap(); let Some((_, l0)) = s.quick(&mut m, &c0, &w, 1e9) else { continue }; let mut e0 = en(l0, pr); let life = 4000 + r.n(16000); let mut memo: std::collections::HashSet<u64> = Default::default();
        let (pc, pw) = [(0.35, 0.25), (0.1, 0.5), (0.05, 0.15), (0.6, 0.1)][r.n(4)];
        for n in 0..life {
            if n % 64 == 0 && s.t0.elapsed().as_secs_f64() > secs { break } props += 1; let temp = t * (1.0 - n as f64 / life as f64) + 0.002;
            let mut u = cur.clone(); let mut done = false; let k = 1 + (r.f() * r.f() * 3.5) as usize; for _ in 0..k { let z = r.f(); let x = if z < pc { cross(&u, &oth[r.n(oth.len())], &mut r) } else if z < pc + pw { wild(&u, &mut r) } else { step(&u, &mut r, 0.05, &oth) }; if let Some(x) = x { u = uniq(&x, &mut vec![]); done = true } }
            if !done || u.sz > 330 || u.sz < 40 { continue } let b = bits(&u, 24); if award(b, 1900.0) > cap { continue } let h = hash(&u, &mut vec![]); if !memo.insert(h) { continue }
            let Some(c) = compile(&u, db) else { continue }; let Some(rt) = s.price(&mut m, &c, cap, b) else { continue }; let p = award(b, rt); let lim = e0 - temp * r.f().max(1e-9).ln() - en(0.0, p); if lim < 0.0 { continue }
            let Some((mask, l)) = s.quick(&mut m, &c, &w, lim) else { continue }; cur = u; e0 = en(l, p); pr = p;
            let seen = s.pseen.get(&mask).copied().unwrap_or(1e9); if mask.count_ones() <= 16 && p < seen - 1.0 { let (fm, _) = s.offer(&mut m, &cur, &c, b, rt); s.pseen.insert(mask, p); if fm != mask { let q = s.quick(&mut m, &c, &w, 1e9).unwrap(); e0 = en(q.1, p) } }
        }
        let el = s.t0.elapsed().as_secs_f64(); if el - last > 25.0 { last = el; s.save(); let mut f: Vec<_> = s.arch.iter().filter(|x| x.1.award <= cap0()).map(|(k, e)| (k.count_ones(), e.loss, *k)).collect(); f.sort_by(|a, b| a.1.total_cmp(&b.1)); let mn = f.iter().map(|x| x.0).min().unwrap_or(99); println!("[{el:.0}s] chains {chains} props {props} evals {} fulls {} panel {} archive {} ({} in budget) best {:.3} fewest classes {mn} (pr {pr:.0})", s.evals, s.fulls, s.panel.len(), s.arch.len(), f.len(), s.best) }
    }
    s.save();
}
impl S { fn save(&self) { let s = self;
    let mut f = std::fs::File::create(format!("found/arch-{}.txt", s.tag)).unwrap(); let mut v: Vec<_> = s.arch.iter().collect(); v.sort_by(|a, b| a.1.loss.total_cmp(&b.1.loss)); for (k, e) in v { writeln!(f, "{:.4} {:.1} {} {} {} | {}", e.loss, e.award, e.b, k.count_ones(), s.show_mask(*k), e.tok).unwrap() }
} }

/// every library subterm at every position of the best in-budget programs (one edit), keeping what lowers the weighted wrong answers
fn graft(s: &mut S, m: &mut M, seeds: &[T], secs: f64) {
    let gzv: Option<f64> = std::env::var("GZ").ok().map(|x| x.parse().unwrap()); let gz = gzv.is_some(); let cap = if gz { gzv.unwrap() } else { cap0() }; let np: usize = std::env::var("GRAFT").unwrap().parse().unwrap(); let mut lib: HashMap<u64, (u32, T)> = HashMap::new();
    let mut add = |t: &T| { for i in 1..t.sz { let e = at(t, i, &mut vec![]); if e.sz > 40 || e.sz < 2 { continue } let mut f = free(&e); f.sort(); let mut h = hash(&e, &mut vec![]); for x in &f { h = h.wrapping_mul(31) ^ (x >> 24) as u64 } lib.entry(h).or_insert((0, e)).0 += 1; } };
    for t in seeds { add(t) } let ar: Vec<T> = s.arch.values().map(|e| read(&e.tok)).collect(); for t in &ar { add(t) }
    let mut lib: Vec<(u32, T)> = lib.into_values().collect(); lib.sort_by(|a, b| b.0.cmp(&a.0).then(a.1.sz.cmp(&b.1.sz))); println!("library {}", lib.len());
    let mut ps: Vec<(f64, String)> = s.arch.values().filter(|e| if gz { e.loss == 0.0 } else { e.award <= cap0() }).map(|e| (e.loss, e.tok.clone())).collect(); ps.sort_by(|a, b| a.0.total_cmp(&b.0)); if gz { ps.clear(); for t in seeds { let c = compile(t, s.db).unwrap(); if s.price(m, &c, KEEP, bits(t, 24)).is_some() && s.full(m, &c).0 == 0 { ps.push((0.0, tok(t))) } } } ps.truncate(np); println!("parents {}", ps.len()); let ps: Vec<(f64, T)> = ps.into_iter().map(|(l, t)| (l, read(&t))).collect();
    let mut tried = 0u64; let mut priced = 0u64; let mut seen: std::collections::HashSet<u64> = Default::default(); let w = s.w.clone(); let base: Vec<f64> = ps.iter().map(|(_, t)| { let c = compile(t, s.db).unwrap(); s.quick(m, &c, &w, 1e9).unwrap().1 }).collect();
    let site: Vec<Vec<(T, Vec<u32>)>> = ps.iter().map(|(_, t)| (0..t.sz).map(|i| { let mut sc = vec![]; let o = at(t, i, &mut sc); (o, sc) }).collect()).collect(); let pb: Vec<u32> = ps.iter().map(|p| bits(&p.1, 24)).collect();
    for (li, (_, e)) in lib.iter().enumerate() {
        if s.t0.elapsed().as_secs_f64() > secs { println!("stopped at library entry {li}"); break } let fs = free(e); let eb = bits(e, 0);
        if li % 200 == 0 { println!("[{:.0?}] lib {li} tried {tried} priced {priced} best {:.3}", s.t0.elapsed(), s.best) }
        for (pi, (_, p)) in ps.iter().enumerate() { for i in 1..p.sz { let (old, sc) = &site[pi][i as usize]; let ob = bits(old, 0);
            // three shapes: replace, wrap the old term as the argument, or apply the old term to it
            for sh in 0..3 { let nb = pb[pi] + eb + if sh == 0 { 0 } else { ob + 4 } - ob; if award(nb, 2200.0) > cap { continue }
                let mut u = uniq(e, &mut vec![]); let mut good = true; for f in &fs { match sc.iter().rev().find(|x| **x >> 24 == *f >> 24) { Some(x) => u = sub(&u, *f, &v(*x)), None => { good = false; break } } } if !good { break }
                let u = put(p, i, &match sh { 0 => u, 1 => app(u, old.clone()), _ => app(old.clone(), u) }); tried += 1; let Some(c) = compile(&u, s.db) else { continue }; let b = bits(&u, 24); let Some(rt) = s.price(m, &c, cap, b) else { continue }; priced += 1;
                if s.quick(m, &c, &w, if gz { 0.0 } else { base[pi] - 0.03 }).is_none() { continue } if !seen.insert(hash(&u, &mut vec![])) { continue } let u = uniq(&u, &mut vec![]); let (k, l) = s.offer(m, &u, &c, b, rt); if l < ps[pi].0 - 0.03 || (gz && k == 0) { println!("better: parent {pi} {:.3} -> {l:.3} award {:.1} | {}", ps[pi].0, award(b, rt), s.show_mask(k)) } } } }
    }
    println!("tried {tried} priced {priced}");
}
