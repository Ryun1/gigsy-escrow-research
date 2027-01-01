//! Patterns: terms with up to 3 holes. Hole i is the variable HB|i, applied to the pattern's own names that its content may use.
use crate::term::{*, N::*}; use crate::core::is_val;
pub const HB: u32 = 0xfe000000; pub const ST: f64 = 6.9236; pub const BT: f64 = 5.5;
fn mix(h: u64, x: u64) -> u64 { (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15) }
/// hash with free names by name, after renaming by env
pub fn hk(t: &T, env: &mut Vec<(u32, u32)>, d: u32) -> u64 {
    match &t.n { V(x) => mix(1, env.iter().rev().find(|p| p.0 == *x).map_or(*x, |p| p.1) as u64 + 7), L(x, b) => { env.push((*x, 0xfd000000 | d)); let h = hk(b, env, d + 1); env.pop(); mix(2, h) }
        B(b) => mix(3, *b as u64), E => mix(4, 0), K(_) => mix(5, hash(t, &mut vec![])), _ => { let mut h = match &t.n { A(..) => 6, C(_, b) => 70 + b.len() as u64, S(i, b) => 700 + 10 * *i as u64 + b.len() as u64, F(_) => 8, _ => 9 }; for k in kids(t) { h = mix(h, hk(&k, env, d)) } h } }
}
/// a hole with its names
pub fn spine(t: &T) -> Option<(usize, Vec<u32>)> { let mut t = t.clone(); let mut ps = vec![]; loop { match &t.clone().n { A(f, x) => { let V(y) = x.n else { return None }; ps.push(y); t = f.clone() } V(h) if *h >= HB => { if ((*h >> 8) & 255) as usize != ps.len() { return None } ps.reverse(); return Some(((*h & 255) as usize, ps)) } _ => return None } } }
/// at most this many bits in common: over 16 is all that matters, so it stops there
pub fn common(a: &T, b: &T, left: i32) -> i32 {
    if left <= 0 { return 0 } let o = own(a) as i32;
    match (&a.n, &b.n) { (V(x), V(y)) => if x == y || (*x < HB && *y < HB) { 12 } else { 0 }, (L(_, p), L(_, q)) | (F(p), F(q)) | (Z(p), Z(q)) => o + common(p, q, left - o), (A(f, x), A(g, y)) => { let c = o + common(f, g, left - o); c + common(x, y, left - c) }
        (C(s, p), C(r, q)) if p.len() == q.len() => { let mut c = o + common(s, r, left - o); for (x, y) in p.iter().zip(q) { c += common(x, y, left - c) } c } (S(i, p), S(j, q)) if i == j && p.len() == q.len() => { let mut c = o; for (x, y) in p.iter().zip(q) { c += common(x, y, left - c) } c }
        (B(x), B(y)) => if x == y { o } else { 0 }, (K(x), K(y)) => if x == y { o } else { 0 }, (E, E) => 4, _ => 0 } }
pub struct Hs { pub k: Vec<(u64, u64, Vec<u32>)> }
pub fn au(a: &T, b: &T, env: &mut Vec<(u32, u32, u32)>, hs: &mut Hs) -> Option<T> {
    let mut ea: Vec<(u32, u32)> = env.iter().map(|e| (e.0, e.2)).collect(); let mut eb: Vec<(u32, u32)> = env.iter().map(|e| (e.1, e.2)).collect();
    if a.sz == b.sz && hk(a, &mut ea, 0) == hk(b, &mut eb, 0) { return Some(uniq(a, &mut ea)) }
    if spine(a).is_none() && spine(b).is_none() { match (&a.n, &b.n) {
        (L(x, p), L(y, q)) => { let z = fresh(*x); env.push((*x, *y, z)); let r = au(p, q, env, hs); env.pop(); return Some(lam(z, r?)) }
        (A(f, x), A(g, y)) => { let r = au(f, g, env, hs)?; return Some(app(r, au(x, y, env, hs)?)) }
        (C(s, p), C(r, q)) if p.len() == q.len() => { let z = au(s, r, env, hs)?; let mut o = vec![]; for (x, y) in p.iter().zip(q) { o.push(au(x, y, env, hs)?) } return Some(case(z, o)) }
        (F(p), F(q)) => return Some(mk(F(au(p, q, env, hs)?))), (Z(p), Z(q)) => return Some(mk(Z(au(p, q, env, hs)?))), _ => {} } }
    let (ha, hb) = (hk(a, &mut ea, 0), hk(b, &mut eb, 0)); let i = match hs.k.iter().position(|k| k.0 == ha && k.1 == hb) { Some(i) => i, None => { if hs.k.len() >= 7 { return None } let ps: Vec<u32> = env.iter().filter(|e| occurs(e.0, a) > 0 || occurs(e.1, b) > 0).map(|e| e.2).collect(); hs.k.push((ha, hb, ps)); hs.k.len() - 1 } };
    let mut t = v(HB | (hs.k[i].2.len() as u32) << 8 | i as u32); for p in &hs.k[i].2 { t = app(t, v(*p)) } Some(t)
}
pub fn holes(t: &T, o: &mut Vec<(usize, Vec<u32>)>) { if let Some(s) = spine(t) { o.push(s); return } for k in kids(t) { holes(&k, o) } }
/// holes numbered by first appearance
pub fn renum(t: &T) -> (T, usize) { let mut o = vec![]; holes(t, &mut o); let mut m: Vec<(u32, u32)> = vec![]; for (i, q) in &o { let k = HB | (q.len() as u32) << 8; let h = k | *i as u32; if !m.iter().any(|p| p.0 == h) { let j = k | m.len() as u32; m.push((h, j)) } } let n = m.len(); (uniq(t, &mut m), n) }
/// bits of the shape itself, without holes
pub fn inner(t: &T) -> i32 { if spine(t).is_some() { return 0 } own(t) as i32 + kids(t).iter().map(inner).sum::<i32>() }
pub fn own(t: &T) -> u32 { match &t.n { V(_) => 12, L(..) | F(_) | Z(_) | A(..) | E => 4, B(b) => 11 + 4 * FO[*b as usize] as u32, C(_, b) => 5 + b.len() as u32, S(_, b) => 13 + b.len() as u32, K(k) => match k { crate::term::K::Y(y) | crate::term::K::D(y) => 22 + 8 * (y.len() as u32 + (y.len() as u32 + 254) / 255), _ => bits(t, 0) } } }
/// coarser forms: a hole that takes in what is around it
pub fn lifts(t: &T, o: &mut Vec<T>) {
    let mut hs = vec![]; holes(t, &mut hs); let cnt = |i: usize| hs.iter().filter(|h| h.0 == i).count();
    fn bound(t: &T, i: u32, sc: &mut Vec<u32>) -> T { at(t, i, sc) }
    // every node that is not a hole itself and holds every use of the holes inside it, with 1 hole under a name or 2 holes and more
    for i in 1..t.sz { let mut sc = vec![]; let s = bound(t, i, &mut sc); if spine(&s).is_some() || matches!(s.n, V(_)) { continue } let mut h2 = vec![]; holes(&s, &mut h2); if h2.is_empty() { continue }
        let mut ids: Vec<usize> = h2.iter().map(|h| h.0).collect(); ids.sort(); ids.dedup(); if !ids.iter().all(|&j| h2.iter().filter(|h| h.0 == j).count() == cnt(j)) { continue }
        let lamish = ids.len() == 1 && { let mut q = s.clone(); while let L(_, b) = &q.clone().n { q = b.clone() } matches!(s.n, L(..)) && spine(&q).is_some() }; if ids.len() < 2 && !lamish { continue }
        let us: Vec<u32> = sc.iter().copied().filter(|x| occurs(*x, &s) > 0).collect(); let mut h = v(HB | (us.len() as u32) << 8 | 60); for x in us { h = app(h, v(x)) } o.push(put(t, i, &h)) }
}
pub struct Tree { pub t: Vec<T>, pub w: Vec<f64>, pub e: Vec<f64>, pub cs: Vec<f64>, pub kd: Vec<Vec<u32>>, pub es: Vec<f64>, pub par: Vec<u32>, pub ch: Vec<Vec<u32>> }
impl Tree {
    pub fn new(root: &T, w: Vec<f64>, e: Vec<f64>) -> Tree {
        fn go(t: &T, o: &mut Vec<T>, kd: &mut Vec<Vec<u32>>) -> u32 { let k: Vec<u32> = kids(t).iter().map(|k| go(k, o, kd)).collect(); o.push(t.clone()); kd.push(k); o.len() as u32 - 1 }
        let (mut t, mut kd) = (vec![], vec![]); go(root, &mut t, &mut kd); let cs: Vec<f64> = t.iter().enumerate().map(|(i, x)| BT * own(x) as f64 + e[i]).collect(); let mut es = e.clone(); for i in 0..t.len() { for &k in &kd[i] { es[i] += es[k as usize] } }
        let mut par = vec![u32::MAX; t.len()]; for i in 0..t.len() { for &k in &kd[i] { par[k as usize] = i as u32 } } let mut ch: Vec<Vec<u32>> = vec![]; for i in 0..t.len() { ch.push(if let L(x, _) = &t[i].n { let mut c = vec![*x]; c.extend(&ch[i - 1]); c } else { vec![] }) }
        Tree { t, w, e, cs, kd, es, par, ch }
    }
}
#[derive(Clone, Debug)]
pub struct Mt { pub n: u32, pub args: Vec<(u32, Vec<u32>)>, pub ie: f64, pub nodes: Vec<u32>, pub occ: Vec<(u32, u32)> }
pub fn matches(p: &T, tr: &Tree, n: u32, env: &mut Vec<(u32, u32)>, m: &mut Mt) -> bool {
    if let Some((i, ps)) = spine(p) {
        let s = &tr.t[n as usize]; let mut cs = vec![]; for e in env.iter() { if ps.contains(&e.0) { cs.push(e.1) } else if occurs(e.1, s) > 0 { return false } }
        cs = ps.iter().map(|p| env.iter().rev().find(|e| e.0 == *p).unwrap().1).collect(); m.occ.push((n, ps.len() as u32));
        if m.args[i].0 == u32::MAX { m.args[i] = (n, cs) } else { let (o, c2) = m.args[i].clone(); let r = |c: &[u32]| c.iter().enumerate().map(|(k, x)| (*x, 0xfc000000 | k as u32)).collect::<Vec<_>>(); if tr.t[o as usize].sz != s.sz || hk(&tr.t[o as usize], &mut r(&c2), 0) != hk(s, &mut r(&cs), 0) { return false } if !is_val(s) { } else { m.ie += tr.es[n as usize] - tr.e[n as usize] } }
        return true;
    }
    let s = &tr.t[n as usize]; let k = &tr.kd[n as usize];
    let r = match (&p.n, &s.n) {
        (V(x), V(y)) => match env.iter().rev().find(|e| e.0 == *x) { Some(e) => e.1 == *y, None => x == y && !env.iter().any(|e| e.1 == *y) },
        (L(x, a), L(y, _)) => { env.push((*x, *y)); let r = matches(a, tr, k[0], env, m); env.pop(); r }
        (A(f, x), A(..)) => matches(f, tr, k[0], env, m) && matches(x, tr, k[1], env, m),
        (C(q, bs), C(_, cs)) => bs.len() == cs.len() && matches(q, tr, k[0], env, m) && bs.iter().enumerate().all(|(i, b)| matches(b, tr, k[i + 1], env, m)),
        (S(i, bs), S(j, cs)) => i == j && bs.len() == cs.len() && bs.iter().enumerate().all(|(i, b)| matches(b, tr, k[i], env, m)),
        (F(a), F(_)) | (Z(a), Z(_)) => matches(a, tr, k[0], env, m), (B(a), B(b)) => a == b, (K(a), K(b)) => a == b, (E, E) => true, _ => false };
    if r { m.ie += tr.e[n as usize]; m.nodes.push(n) } r
}

/// the holes' variable names, by number
pub fn hnames(t: &T, h: usize) -> Vec<u32> { let mut o = vec![]; holes(t, &mut o); let mut r = vec![0; h]; for (i, q) in o { r[i] = HB | (q.len() as u32) << 8 | i as u32 } r }
