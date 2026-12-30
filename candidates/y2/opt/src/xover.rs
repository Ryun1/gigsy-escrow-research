//! superopt xover RECIPIENTS.tok DONORS.tok END_UNIX THREADS KEEP GENERATIONS TAG [LOOSE]
//! typed crossover between programs: a subterm travels with the helpers it calls; its other free variables become variables in scope that held the same values.
use crate::{data::*, eval::*, moves::*, search::*, term::*, term::N::*}; use std::collections::{HashMap, HashSet}; use std::sync::{Mutex, atomic::{AtomicU64, Ordering::Relaxed}}; use std::io::Write;
type Tr = HashMap<u32, (Vec<u64>, u8)>;
fn now() -> u64 { std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).unwrap().as_secs() }
/// last value of every binder in every run (0 = never bound), and its kind
fn trace(t: &T, m: &mut M, db: &'static Db, runs: &[u32]) -> Option<Tr> {
    let c = compile(t, db)?; let nm: HashMap<u32, u32> = c.nm.iter().cloned().collect(); let mut o: Tr = HashMap::new(); m.max = 6000;
    for (i, &r) in runs.iter().enumerate() { m.tr = Some(vec![]); m.run(&c, r); for (b, h, k) in m.tr.take().unwrap() { if let Some(x) = nm.get(&b) { let e = o.entry(*x).or_insert_with(|| (vec![0; runs.len()], k)); e.0[i] = h | 1; e.1 = k } } }
    Some(o)
}
fn same(a: &(Vec<u64>, u8), b: &(Vec<u64>, u8)) -> bool { a.1 == b.1 && { let mut n = 0; a.0.iter().zip(&b.0).all(|(x, y)| *x == 0 || *y == 0 || { n += 1; x == y }) && n > 0 } }
/// function-valued lets of a program, outer first
fn helpers(t: &T, tr: &Tr, o: &mut Vec<(u32, T)>) { if let A(f, e) = &t.n { if let L(x, b) = &f.n { helpers(e, tr, o); if tr.get(x).map_or(matches!(e.n, L(..) | B(_)), |q| q.1 == 12) { o.push((*x, e.clone())) } helpers(b, tr, o); return } } for k in kids(t) { helpers(&k, tr, o) } }
fn wrap(e: &T, hs: &[(u32, T)]) -> T { let mut t = e.clone(); for (x, d) in hs.iter().rev() { if occurs(*x, &t) > 0 { t = let_(*x, d.clone(), t) } } t }
/// closed lets go to the root, equal ones are shared, unused ones dropped, single uses inlined
pub fn tidy(t: &T) -> T {
    let mut t = uniq(t, &mut vec![]);
    for _ in 0..4 {
        fn go(t: &T, known: &mut Vec<u32>, o: &mut Vec<(u32, T)>) -> T { if let A(f, e) = &t.n { if let L(x, b) = &f.n { let e = go(e, known, o); if !matches!(e.n, V(_) | K(_) | E) && free(&e).iter().all(|y| known.contains(y)) { known.push(*x); o.push((*x, e)); return go(b, known, o) } if let V(_) = e.n { return go(&sub(b, *x, &e), known, o) } let b = go(b, known, o); return let_(*x, e, b) } } map(t, &mut |k| go(k, known, o)) }
        let mut o = vec![]; let b0 = go(&t, &mut vec![], &mut o); let mut b = b0; let mut keep: Vec<(u32, T)> = vec![]; let mut s: Vec<(u32, u32)> = vec![];
        for (x, e) in o { let mut e = e; for (a, z) in &s { e = sub(&e, *a, &v(*z)) } if let Some(q) = keep.iter().find(|q| eq(&q.1, &e)) { s.push((x, q.0)) } else { keep.push((x, e)) } }
        for (a, z) in &s { b = sub(&b, *a, &v(*z)) }
        for (x, e) in keep.into_iter().rev() { b = match occurs(x, &b) { 0 => b, 1 => sub(&b, x, &e), _ => let_(x, e, b) } }
        let same = b.sz == t.sz; t = uniq(&b, &mut vec![]); if same { break }
    } t
}
struct Ctx { db: &'static Db, gs: &'static [Group], aw: &'static [Group], kill: Mutex<Vec<u32>>, hard: Vec<u32>, runs: Vec<u32> }
impl Ctx {
    fn quick(&self, m: &mut M, t: &T) -> bool { let Some(c) = compile(t, self.db) else { return false }; m.max = 1200; if !m.run(&c, self.aw[0].runs[0]) { return false } if !self.aw.iter().all(|g| m.run(&c, g.runs[0])) { return false } m.max = 6000; let k = self.kill.lock().unwrap().clone();
        if let Some(j) = k.iter().position(|&i| !ok(m, &c, &self.gs[i as usize])) { if j > 6 { let mut q = self.kill.lock().unwrap(); if let Some(p) = q.iter().position(|x| *x == k[j]) { let x = q.remove(p); q.insert(p / 3, x) } } return false } true }
    fn scan(&self, m: &mut M, t: &T, it: &mut dyn Iterator<Item = u32>) -> bool { let Some(c) = compile(t, self.db) else { return false }; m.max = 6000; for i in it { if !ok(m, &c, &self.gs[i as usize]) { let mut k = self.kill.lock().unwrap(); if !k.contains(&i) { k.insert(0, i) } return false } } true }
    fn mid(&self, m: &mut M, t: &T) -> bool { self.scan(m, t, &mut (0..self.gs.len().min(2500) as u32)) }
    fn full(&self, m: &mut M, t: &T) -> bool { self.scan(m, t, &mut self.hard.iter().cloned()) && self.scan(m, t, &mut (0..self.gs.len() as u32)) }
    fn smooth(&self, m: &mut M, t: &T) -> Option<(f64, u32, f64)> { let c = compile(t, self.db)?; m.max = 6000; let rt = price(m, &c, self.aw, 1e9)?; let b = bits(t, 24); Some((5.5 * rbits(t) as f64 + rt, b, rt)) }
}
struct Don { subs: Vec<(T, Vec<u32>)>, tr: Tr, id: usize }
struct Sp { i: u32, sz: u32, e: T, don: usize, s: f64 }
fn donor(t: &T, id: usize, m: &mut M, x: &Ctx, seen: &mut HashSet<u64>) -> Option<Don> {
    let tr = trace(t, m, x.db, &x.runs)?; let mut hs = vec![]; helpers(t, &tr, &mut hs); let mut subs = vec![];
    for i in 0..t.sz { let e = at(t, i, &mut vec![]); if matches!(e.n, E) { continue } let w = wrap(&e, &hs); let f = free(&w); if f.is_empty() || !matches!(w.n, V(_)) { let mut h = hash(&w, &mut f.clone()); for y in &f { h = h.wrapping_mul(31) ^ tr.get(y).map_or(5, |q| q.0.iter().fold(q.1 as u64, |a, b| a.wrapping_mul(1099511628211) ^ b)) } if !seen.insert(h) { continue } } subs.push((w, f)) }
    Some(Don { subs, tr, id })
}
/// every (hole, donated subterm) whose result still answers like the reference
fn splices(p: &T, dons: &[Don], x: &Ctx, nt: usize, loose: bool, end: u64, cnt: &AtomicU64) -> Vec<Sp> {
    let slack: f64 = std::env::var("SLACK").map_or(60.0, |x| x.parse().unwrap()); let b0 = rbits(p) as f64; let s0 = { let mut m = M::new(x.db); x.smooth(&mut m, p).unwrap().0 }; let ps = tokf(p); let next = AtomicU64::new(0); let out: Mutex<Vec<(u32, u32, String, usize, f64)>> = Mutex::new(vec![]); let seen: Mutex<HashSet<u64>> = Mutex::new(HashSet::new());
    let ds: Vec<(usize, Vec<(String, Vec<u32>)>, &Tr)> = dons.iter().map(|d| (d.id, d.subs.iter().map(|(t, f)| (tokf(t), f.clone())).collect(), &d.tr)).collect();
    std::thread::scope(|s| { for _ in 0..nt { std::thread::Builder::new().stack_size(1 << 29).spawn_scoped(s, || {
        let p = readf(&ps); let mut m = M::new(x.db); let Some(tr) = trace(&p, &mut m, x.db, &x.runs) else { return }; let ds: Vec<(usize, Vec<(T, Vec<u32>)>, &Tr)> = ds.iter().map(|(i, v, t)| (*i, v.iter().map(|(s, f)| (readf(s), f.clone())).collect(), *t)).collect();
        loop { let i = 1 + next.fetch_add(1, Relaxed) as u32; if i >= p.sz || now() >= end { return } let mut sc = vec![]; let old = at(&p, i, &mut sc); let sc: Vec<u32> = sc.into_iter().collect();
            for (id, subs, dtr) in &ds { for (e, f) in subs {
                let mut cs: Vec<Vec<u32>> = vec![]; let mut n = 1usize; for y in f { let Some(q) = dtr.get(y) else { n = 0; break }; let mut c: Vec<u32> = if q.1 >= 11 { sc.iter().filter(|z| tr.get(z).map_or(false, |w| w.1 >= 11)).cloned().collect() } else { sc.iter().filter(|z| tr.get(z).map_or(false, |w| same(q, w))).cloned().collect() };
                    if c.is_empty() && loose { c = sc.iter().filter(|z| tr.get(z).map_or(false, |w| w.1 == q.1)).cloned().collect() } n *= c.len(); cs.push(c); if n == 0 { break } }
                if n == 0 || n > 200 { continue }
                for k in 0..n { let mut k = k; let mut u = e.clone(); for (y, c) in f.iter().zip(&cs) { u = subp(&u, *y, c[k % c.len()]); k /= c.len() } if eq(&u, &old) { continue }
                    cnt.fetch_add(1, Relaxed); let w = put(&p, i, &u); let Some(c) = compile(&w, x.db) else { continue }; m.max = 1200; if !m.run(&c, x.aw[k % x.aw.len()].runs[0]) || !x.aw.iter().all(|g| m.run(&c, g.runs[0])) { continue } let w = tidy(&w); if rbits(&w) as f64 > b0 + slack || !seen.lock().unwrap().insert(hash(&w, &mut vec![])) { continue }
                    let Some(q) = x.smooth(&mut m, &w) else { continue }; if q.0 > s0 + 5.5 * slack || !x.quick(&mut m, &w) || !x.mid(&mut m, &w) { continue } { out.lock().unwrap().push((i, old.sz, tokp(&u), *id, q.0)) } }
            } }
        } }).unwrap(); } });
    let o = out.into_inner().unwrap(); o.into_iter().map(|(i, sz, e, don, s)| Sp { i, sz, e: readf(&e), don, s }).collect()
}
// free variables of a donated term keep their numbers across threads: written as raw ids
fn subp(t: &T, x: u32, y: u32) -> T { sub(t, x, &v(y)) }
fn tokf(t: &T) -> String { let mut s = String::new(); fn go(t: &T, s: &mut String) { use std::fmt::Write; match &t.n { V(x) => write!(s, "v {x} ").unwrap(), L(x, b) => { write!(s, "l {x} ").unwrap(); go(b, s) } A(f, x) => { s.push_str("a "); go(f, s); go(x, s) } C(q, b) => { write!(s, "c {} ", b.len()).unwrap(); go(q, s); for k in b { go(k, s) } } S(i, b) => { write!(s, "s {i} {} ", b.len()).unwrap(); for k in b { go(k, s) } } F(b) => { s.push_str("f "); go(b, s) } Z(b) => { s.push_str("z "); go(b, s) } _ => { s.push_str("t "); s.push_str(&tok(t).replace(' ', "~")); s.push(' ') } } } go(t, &mut s); s }
fn tokp(t: &T) -> String { tokf(t) }
fn readf(s: &str) -> T { let mut it = s.split_whitespace(); fn go<'a>(it: &mut dyn Iterator<Item = &'a str>) -> T { let mut nx = || it.next().unwrap(); match nx() { "v" => v(nx().parse().unwrap()), "l" => { let x = nx().parse().unwrap(); lam(x, go(it)) } "a" => { let f = go(it); let x = go(it); app(f, x) } "c" => { let n: usize = nx().parse().unwrap(); let q = go(it); let b = (0..n).map(|_| go(it)).collect(); case(q, b) } "s" => { let i = nx().parse().unwrap(); let n: usize = nx().parse().unwrap(); mk(S(i, (0..n).map(|_| go(it)).collect())) } "f" => mk(F(go(it))), "z" => mk(Z(go(it))), _ => read(&nx().replace('~', " ")) } } go(&mut it) }
pub fn main(a: &[String], seeds: &[String], db: &'static Db, gs: &'static [Group], aw: &'static [Group]) {
    let end: u64 = a[4].parse().unwrap(); let nt: usize = a[5].parse().unwrap(); let keep: usize = a[6].parse().unwrap(); let gens: usize = a[7].parse().unwrap(); let tag = &a[8]; let loose = a.get(9).is_some(); let mut m = M::new(db); let t0 = std::time::Instant::now();
    let mut kill: Vec<u32> = vec![]; for set in 1..15u8 { let (mut y, mut z) = (0, 0); for (i, g) in gs.iter().enumerate() { if g.set == set { if g.want && y < 6 { y += 1; kill.push(i as u32) } else if !g.want && z < 14 { z += 1; kill.push(i as u32) } } } }
    let mut runs: Vec<u32> = aw.iter().map(|g| g.runs[0]).collect(); let mut n = 0; for g in gs { if g.want && g.runs.len() == 1 && (g.set == 1 || (g.set > 1 && n < 60)) { n += 1; runs.push(g.runs[0]) } }
    let hard: Vec<u32> = gs.iter().enumerate().filter(|(_, g)| matches!(g.set, 1 | 2 | 9 | 13 | 14)).map(|q| q.0 as u32).collect(); let x = Ctx { db, gs, aw, kill: Mutex::new(kill), hard, runs };
    let ver: std::cell::RefCell<HashSet<u64>> = std::cell::RefCell::new(std::fs::read_to_string("verified.txt").unwrap_or_default().lines().filter_map(|l| l.parse().ok()).collect());
    let exact = |s: &String, m: &mut M| -> Option<(T, f64)> { let t = read(s); let h = hash(&t, &mut vec![]); if !x.quick(m, &t) { return None } if !ver.borrow().contains(&h) { if !x.full(m, &t) { return None } ver.borrow_mut().insert(h); let mut f = std::fs::OpenOptions::new().create(true).append(true).open("verified.txt").unwrap(); writeln!(f, "{h}").unwrap() } let q = x.smooth(m, &t)?; Some((t, q.0)) };
    let don_s = std::fs::read_to_string(&a[3]).unwrap(); let mut seen = HashSet::new(); let mut dons = vec![]; let mut nd = 0; let mut hs = HashSet::new(); for (i, s) in don_s.lines().enumerate() { let s = s.to_string(); if !hs.insert(hash(&read(&s), &mut vec![])) { continue } match Some((read(&s), 0.0)) { Some((t, q)) => { if let Some(d) = donor(&t, i, &mut m, &x, &mut seen) { eprint!("{i}:{} ", d.subs.len()); let _ = q; nd += d.subs.len(); dons.push(d) } } None => eprintln!("donor {i} inexact, left out") } }
    let mut pool: Vec<(f64, T, String)> = vec![]; for (i, s) in seeds.iter().enumerate() { if let Some((t, q)) = exact(s, &mut m) { pool.push((q, t, format!("r{i}"))) } } eprintln!("{} recipients, {} donors, {nd} subterms, {:.0?}", pool.len(), dons.len(), t0.elapsed());
    let mut all: HashSet<u64> = pool.iter().map(|p| hash(&p.1, &mut vec![])).collect(); let cnt = AtomicU64::new(0); let mut todo: Vec<(f64, T, String)> = pool.clone(); let mut best = pool.iter().map(|p| p.0).fold(1e9, f64::min); let best0 = best; let mut besta = pool.iter().filter_map(|p| x.smooth(&mut m, &p.1)).map(|q| award(q.1, q.2)).fold(1e9, f64::min);
    for g in 0..gens {
        let mut new: Vec<(f64, T, String)> = vec![];
        for (ps, p, ln) in &todo { if now() >= end { break }
            let mut sp = splices(p, &dons, &x, nt, loose, end, &cnt); sp.sort_by(|a, b| a.s.total_cmp(&b.s)); let bs = sp.first().map_or(0.0, |q| q.s); eprintln!("gen {g} {ln} {ps:.1}: {} exact splices, best {bs:.1}, tried {} [{:.0?}]", sp.len(), cnt.load(Relaxed), t0.elapsed());
            let mut add = |t: T, s: f64, l: String, m: &mut M, new: &mut Vec<(f64, T, String)>| { if all.insert(hash(&t, &mut vec![])) { let q = x.smooth(m, &t).unwrap(); let aw1 = award(q.1, q.2); if (s < best - 1e-6 || aw1 < besta - 1e-6) && x.full(m, &t) { best = best.min(s); besta = besta.min(aw1); println!("NEW smooth {s:.1} bits {} award {:.1} {l}", q.1, award(q.1, q.2)); std::fs::write(format!("found/x-{}-{}-{tag}.src", award(q.1, q.2).ceil(), q.1), show(&t) + "\n").unwrap() } new.push((s, t, l)) } };
            for q in sp.iter().filter(|q| q.s < best0 + 1500.0) { add(tidy(&put(p, q.i, &q.e)), q.s, format!("{ln}<{}@{}", q.don, q.i), &mut m, &mut new) }
            // helper swaps: splices that bring the same foreign helper are combined with each other, until nothing calls the old one
            { let ptr = trace(p, &mut m, db, &x.runs).unwrap(); let mut ph = vec![]; helpers(p, &ptr, &mut ph); let own: HashSet<u64> = (0..ph.len()).map(|k| hash(&wrap(&ph[k].1, &ph[..k]), &mut vec![])).collect();
              let mut gr: HashMap<Vec<u64>, Vec<usize>> = HashMap::new(); for (k, q) in sp.iter().enumerate() { let mut ks = vec![]; let mut hs: Vec<(u32, T)> = vec![]; let mut e = q.e.clone(); while let Some((a, d, b)) = un_let(&e) { let h = hash(&wrap(&d, &hs), &mut vec![]); if matches!(d.n, L(..) | A(..)) && free(&wrap(&d, &hs)).is_empty() && !own.contains(&h) && d.sz > 8 { ks.push(h) } hs.push((a, d)); e = b } if !ks.is_empty() { ks.sort(); for h in ks { gr.entry(vec![h]).or_default().push(k) } } }
              let base = tidy(p); let b0 = rbits(&base) as f64; let join = |q: &[usize]| -> Option<T> { let mut q = q.to_vec(); q.sort_by_key(|z| std::cmp::Reverse(sp[*z].i)); for w in q.windows(2) { if sp[w[1]].i + sp[w[1]].sz > sp[w[0]].i { return None } } let mut t = p.clone(); for z in q { t = put(&t, sp[z].i, &sp[z].e) } Some(tidy(&t)) };
              let mut ng = 0; let mut okc = 0; let mut low = 1e9f64; for (_, g0) in gr { if now() >= end { break } let mut g1 = g0; g1.truncate(160); ng += 1; let mut beam: Vec<Vec<usize>> = g1.iter().map(|k| vec![*k]).collect();
                for _ in 0..3 { let mut nx: Vec<(u32, Vec<usize>, T)> = vec![]; let mut sn: HashSet<u64> = HashSet::new(); for a in &beam { for k in &g1 { if a.contains(k) { continue } let mut q = a.clone(); q.push(*k); if let Some(t) = join(&q) { if sn.insert(hash(&t, &mut vec![])) { nx.push((rbits(&t), q, t)) } } } } nx.sort_by_key(|z| z.0); nx.truncate(220); beam.clear();
                  for (_, q, t) in nx { let Some(sm) = x.smooth(&mut m, &t) else { continue }; low = low.min(sm.0); beam.push(q); if sm.0 < best0 + 350.0 && x.quick(&mut m, &t) && x.mid(&mut m, &t) { okc += 1; add(t, sm.0, format!("{ln}<H"), &mut m, &mut new) } } } }
              eprintln!("   helper swaps: {ng} foreign helpers, {okc} exact within 350, lowest smooth {low:.0} (base bits {b0}) [{:.0?}]", t0.elapsed()); }
            sp.retain(|q| q.s < best0 + 420.0);
            // two and three splices at once: imported helpers are paid once, and the recipient's own go when nothing calls them
            let base = tidy(p); let b0 = rbits(&base) as f64; sp.truncate(900); let mut two: Vec<(u32, usize, usize)> = vec![];
            for i in 0..sp.len() { if now() >= end { break } for j in 0..i { let (p1, p2) = if sp[i].i > sp[j].i { (i, j) } else { (j, i) }; if sp[p2].i + sp[p2].sz > sp[p1].i { continue } let t = tidy(&put(&put(p, sp[p1].i, &sp[p1].e), sp[p2].i, &sp[p2].e)); let b = rbits(&t); if (b as f64) < b0 + 130.0 { two.push((b, i, j)) } } }
            two.sort(); let mut np = 0; let mut okp: Vec<(f64, usize, usize)> = vec![]; for &(b, i, j) in two.iter().take(4000) { let (p1, p2) = if sp[i].i > sp[j].i { (i, j) } else { (j, i) }; let t = tidy(&put(&put(p, sp[p1].i, &sp[p1].e), sp[p2].i, &sp[p2].e)); let _ = b; let Some(q) = x.smooth(&mut m, &t) else { continue }; let s = q.0; if s > best0 + 700.0 || !x.quick(&mut m, &t) || !x.mid(&mut m, &t) { continue } np += 1; okp.push((s, i, j)); if s < best0 + 900.0 { add(t, s, format!("{ln}<{}@{}+{}@{}", sp[i].don, sp[i].i, sp[j].don, sp[j].i), &mut m, &mut new) } }
            okp.sort_by(|a, b| a.0.total_cmp(&b.0)); okp.truncate(150); let mut three: Vec<(u32, [usize; 3])> = vec![];
            for (_, i, j) in &okp { for k in 0..sp.len().min(500) { let mut q = [*i, *j, k]; q.sort_by_key(|z| std::cmp::Reverse(sp[*z].i)); if q[0] == q[1] || q[1] == q[2] || sp[q[1]].i + sp[q[1]].sz > sp[q[0]].i || sp[q[2]].i + sp[q[2]].sz > sp[q[1]].i { continue } let mut t = p.clone(); for z in q { t = put(&t, sp[z].i, &sp[z].e) } let b = rbits(&tidy(&t)); if (b as f64) < b0 + 110.0 { three.push((b, q)) } } }
            three.sort(); three.dedup(); let mut n3 = 0; for (_, q) in three.iter().take(4000) { let mut t = p.clone(); for z in q { t = put(&t, sp[*z].i, &sp[*z].e) } let t = tidy(&t); let Some(q) = x.smooth(&mut m, &t) else { continue }; let s = q.0; if s > best0 + 400.0 || !x.quick(&mut m, &t) || !x.mid(&mut m, &t) { continue } n3 += 1; if s < best0 + 700.0 { add(t, s, format!("{ln}<3"), &mut m, &mut new) } }
            eprintln!("   pairs {} exact {np}, triples {} exact {n3}, best so far {best:.1} [{:.0?}]", two.len(), three.len(), t0.elapsed());
        }
        new.sort_by(|a, b| a.0.total_cmp(&b.0)); eprintln!("generation {g}: {} new exact programs, cheapest {:?}", new.len(), new.iter().take(6).map(|q| format!("{:.0} {}", q.0, q.2)).collect::<Vec<_>>());
        pool.extend(new.iter().cloned()); pool.sort_by(|a, b| a.0.total_cmp(&b.0));
        // next recipients: the cheapest, no more than a few from one lineage
        let mut per: HashMap<String, usize> = HashMap::new(); todo = new.into_iter().filter(|q| { let k = q.2.split('<').next().unwrap().to_string(); let n = per.entry(k).or_insert(0); *n += 1; *n <= keep }).collect(); if now() >= end { break }
        let mut f = std::fs::File::create(format!("pool-{tag}.tok")).unwrap(); let mut h = std::fs::File::create(format!("pool-{tag}.txt")).unwrap(); for q in pool.iter().take(3000) { writeln!(f, "{}", tok(&q.1)).unwrap(); writeln!(h, "{:.1} {} {}", q.0, q.2, show(&q.1)).unwrap() }
    }
    let mut f = std::fs::File::create(format!("pool-{tag}.tok")).unwrap(); let mut h = std::fs::File::create(format!("pool-{tag}.txt")).unwrap(); for q in pool.iter().take(3000) { writeln!(f, "{}", tok(&q.1)).unwrap(); writeln!(h, "{:.1} {} {}", q.0, q.2, show(&q.1)).unwrap() }
}
