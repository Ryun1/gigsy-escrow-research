//! Moves that work on values: the same value reached from another name, records and lists opened somewhere else, or not at all. What each part gave is read off real runs, so no notion of a "path" is needed.
use crate::term::{*, N::*, K as Kc}; use crate::{data::*, eval::*, moves::{self, Rng}};
type Em<'a> = &'a mut dyn FnMut(T, &'static str);
pub struct Vals { envs: Vec<Vec<(V_, u32)>>, at: Vec<Vec<(u8, V_, u32)>> } type V_ = crate::eval::V;
pub fn vals(t: &T, m: &mut M, ctx: &[u32]) -> Vals { let mut o = Vals { envs: vec![], at: vec![vec![]; t.sz as usize] }; let Some(c) = compile(t, m.db) else { return o }; m.max = 6000; for (z, &x) in ctx.iter().take(4).enumerate() { m.got = Some(vec![]); m.run(&c, x); for (i, v, e) in m.got.take().unwrap() { let l = &mut o.at[i as usize]; if l.len() < 10 { l.push((z as u8, v, e)) } } o.envs.push(m.env.clone()) } o }
#[derive(Clone, Copy, PartialEq, Debug)] enum R { Same, Drop(u32), Elem(u32), Fields(u32), Field(u32), Items(u32), Item(u32), Raw(u8), Ada }
fn same(a: V_, b: V_) -> bool { match (a, b) { (V_::D(x), V_::D(y)) | (V_::Val(x), V_::Val(y)) | (V_::PC(x), V_::PC(y)) | (V_::By(x), V_::By(y)) => x == y, (V_::L(s, n), V_::L(p, q)) | (V_::LP(s, n), V_::LP(p, q)) => n == q && (s == p || n == 0), (V_::I(x), V_::I(y)) => x == y, _ => false } }
const DY: u32 = 1 << 31;
/// every single step from w to v
fn rels(db: &Db, v: V_, w: V_) -> Vec<R> { let mut o = vec![]; if same(v, w) { o.push(R::Same) }
    match (v, w) { (V_::L(s, n), V_::L(p, q)) if s > p && s + n == p + q && s < DY => o.push(R::Drop(s - p)), (V_::LP(s, n), V_::LP(p, q)) if s > p && s + 2 * n == p + 2 * q && s < DY => o.push(R::Drop((s - p) / 2)),
        (V_::D(x), V_::L(p, q)) if p < DY => for i in 0..q.min(12) { if db.kids[(p + i) as usize] == x { o.push(R::Elem(i)) } },
        (V_::L(s, n), V_::D(d)) if d < DY && s < DY => { let z = db.n[d as usize]; if s >= z.st && s + n == z.st + z.len { if z.k == b'C' { o.push(R::Fields(s - z.st)) } if z.k == b'L' { o.push(R::Items(s - z.st)) } } }
        (V_::D(x), V_::D(d)) if d < DY => { let z = db.n[d as usize]; if z.k == b'C' || z.k == b'L' { for i in 0..z.len.min(12) { if db.kids[(z.st + i) as usize] == x { o.push(if z.k == b'C' { R::Field(i) } else { R::Item(i) }) } } } }
        (V_::LP(s, n), V_::D(d)) if d < DY => { let z = db.n[d as usize]; if z.k == b'M' && s == z.st && n == z.len / 2 { o.push(R::Raw(25)) } }
        (V_::By(b), V_::D(d)) if d < DY => { let z = db.n[d as usize]; if z.k == b'B' && z.v as u32 == b { o.push(R::Raw(5)) } } (V_::I(b), V_::D(d)) if d < DY => { let z = db.n[d as usize]; if z.k == b'I' && z.v == b { o.push(R::Raw(4)) } if z.k == b'M' && z.len >= 2 { let q = db.n[db.kids[z.st as usize + 1] as usize]; if q.k == b'M' && q.len >= 2 { let a = db.n[db.kids[q.st as usize + 1] as usize]; if a.k == b'I' && a.v == b { o.push(R::Ada) } } } }
        _ => {} } o }
fn dr(k: u32, l: T, r: &mut Rng) -> T { match k { 0 => l, 1 => app(bi(TAIL), l), 2 if r.p(0.4) => case(l, vec![lam(fresh(0), bi(TAIL))]), _ => apps(bi(DROP), &[mk(K(Kc::I(k as i64))), l]) } }
fn el(k: u32, l: T, r: &mut Rng) -> T { match k { 0 => app(bi(HEAD), l), 1 => case(l, vec![lam(fresh(0), bi(HEAD))]), _ => app(bi(HEAD), dr(k, l, r)) } }
/// the fields of a record from the k-th on; `tag`: k is also the record's tag
fn fields(k: u32, y: T, tag: bool, r: &mut Rng) -> T { let u = app(bi(UNC), y); if tag && r.p(0.8) { return case(u, vec![bi(DROP)]) } match k { 0 => { let z = fresh(0); case(u, vec![lam(fresh(0), lam(z, v(z)))]) } 1 => case(u, vec![lam(fresh(0), bi(TAIL))]), _ => case(u, vec![lam(fresh(0), app(bi(DROP), mk(K(Kc::I(k as i64)))))]) } }
fn make(q: R, y: T, tag: bool, r: &mut Rng) -> T { match q { R::Same => y, R::Drop(k) => dr(k, y, r), R::Elem(k) => el(k, y, r), R::Fields(k) => fields(k, y, tag, r), R::Field(0) => case(app(bi(UNC), y), vec![lam(fresh(0), bi(HEAD))]), R::Field(k) => { let f = fields(k, y, tag, r); app(bi(HEAD), f) } R::Items(k) => dr(k, app(bi(3), y), r), R::Item(k) => el(k, app(bi(3), y), r), R::Raw(b) => app(bi(b), y), R::Ada => { let e = mk(K(Kc::Y(vec![]))); apps(bi(8), &[e.clone(), e, app(bi(9), y)]) } } }
fn is_tag(db: &Db, q: R, w: &[V_]) -> bool { let (R::Fields(k) | R::Field(k)) = q else { return false }; w.iter().all(|w| matches!(w, V_::D(d) if *d < DY && db.n[*d as usize].v == k as i64)) }
/// ways to get the values v from the values w, held by y: one step, or two
pub fn ways(db: &Db, v: &[V_], w: &[V_], y: &T, r: &mut Rng, two: bool) -> Vec<T> { let mut o = vec![]; if v.is_empty() || v.len() != w.len() { return o }
    for q in rels(db, v[0], w[0]) { if v.iter().zip(w).all(|(a, b)| rels(db, *a, *b).contains(&q)) { let t = is_tag(db, q, w); o.push(make(q, y.clone(), t, r)) } }
    if !two || !o.is_empty() { return o }
    let mid = |w: V_, i: u32| -> Option<V_> { match w { V_::L(p, q) if p < DY && i < q => Some(V_::D(db.kids[(p + i) as usize])), V_::D(d) if d < DY => { let z = db.n[d as usize]; if (z.k == b'C' || z.k == b'L') && i < z.len { Some(V_::D(db.kids[(z.st + i) as usize])) } else { None } } _ => None } };
    for i in 0..10 { let m: Vec<V_> = w.iter().filter_map(|w| mid(*w, i)).collect(); if m.len() < w.len() { continue } let step = match w[0] { V_::L(..) => R::Elem(i), V_::D(d) if db.n[d as usize].k == b'C' => R::Field(i), _ => R::Item(i) }; let ys = ways(db, v, &m, &fv_(), r, false); if ys.is_empty() { continue } let t = is_tag(db, step, w); let z = make(step, y.clone(), t, r); for u in ys { o.push(sub(&u, HOLE, &z)) } if o.len() > 5 { break } } o }
const HOLE: u32 = 0xffffff; fn fv_() -> T { v(HOLE) }
impl Vals {
    fn var(&self, z: u8, e: u32, n: u32) -> V_ { let env = &self.envs[z as usize]; let mut i = e; for _ in 0..n { i = env[i as usize].1 } env[i as usize].0 }
    fn here(&self, i: u32) -> Vec<V_> { self.at[i as usize].iter().map(|a| a.1).collect() }
    /// the values of the n-th name out, each time part i was worked out
    fn names(&self, i: u32, n: u32) -> Vec<V_> { self.at[i as usize].iter().map(|a| self.var(a.0, a.2, n)).collect() }
    fn useful(&self, i: u32) -> bool { matches!(self.at[i as usize].first(), Some((_, V_::D(_) | V_::L(..) | V_::LP(..) | V_::By(_) | V_::I(_), _))) }
}
/// part i, whose names in scope are sc (outermost first), said through another name; names in `not` don't count
fn respell(db: &Db, vs: &Vals, i: u32, sc: &[u32], not: &[u32], r: &mut Rng) -> Vec<T> { if !vs.useful(i) { return vec![] } let v0 = vs.here(i); let mut o = vec![]; for (d, x) in sc.iter().rev().enumerate() { if not.contains(x) { continue } let w = vs.names(i, d as u32); o.extend(ways(db, &v0, &w, &v(*x), r, true)) } o }
fn swap_in(t: &T, i: u32, ed: &mut Vec<(u32, T)>) -> T { ed.sort_by_key(|e| std::cmp::Reverse(e.0)); let mut r = t.clone(); for (j, e) in ed.iter() { r = put(&r, *j - i, e) } r }
fn pre(t: &T, i: u32, sc: &mut Vec<u32>, f: &mut dyn FnMut(u32, &T, &[u32]) -> bool) { if !f(i, t, sc) { return } let mut k = i + 1; if let L(x, _) = &t.n { sc.push(*x) } for c in kids(t) { pre(&c, k, sc, f); k += c.sz } if let L(..) = &t.n { sc.pop(); } }
pub fn all(root: &T, db: &Db, vs: &Vals, r: &mut Rng, em: Em) {
    match r.n(3) {
        // one part, or everywhere that name is used, said another way
        0 => { for _ in 0..6 { let i = 1 + r.n(root.sz as usize - 1) as u32; let mut sc = vec![]; let t = at(root, i, &mut sc); if t.sz > 40 || matches!(t.n, L(..) | B(_)) { continue } for u in respell(db, vs, i, &sc, &[], r) { if !eq(&u, &t) { em(put(root, i, &u), "respell") } } } }
        // an opening goes: what it named is reached in another way
        1 => { let mut cs = vec![]; for i in 1..root.sz { if let C(s, b) = &at(root, i, &mut vec![]).n { if b.len() == 1 && !matches!(s.n, S(..)) { cs.push(i) } } } if cs.is_empty() { return } for _ in 0..3 { let i = cs[r.n(cs.len())]; let mut sc = vec![]; let t = at(root, i, &mut sc); let C(s, b) = &t.n else { continue };
            let mut b = b[0].clone(); let mut j = i + 1 + s.sz; let mut ns = vec![]; while ns.len() < 2 { let L(x, c) = &b.clone().n else { break }; ns.push(*x); b = c.clone(); j += 1 } let mut s2 = sc.clone(); s2.extend(&ns); let via = r.p(0.3); let mut ed = vec![]; let mut bad = false;
            pre(&b, j, &mut s2, &mut |k, u, sc| { if let V(x) = &u.n { if let Some(z) = ns.iter().position(|n| n == x) { let mut ws = if via { vec![] } else { respell(db, vs, k, sc, &ns, r) }; if ws.is_empty() && s.sz <= 8 { ws.push(app(bi(if z == 0 { HEAD } else { TAIL }), s.clone())) } if ws.is_empty() { bad = true } else { let w = ws.swap_remove(r.n(ws.len())); ed.push((k, w)) } } } true });
            if bad { continue } let e = swap_in(&b, j, &mut ed); em(put(root, i, &tidy(&e)), "unopen"); } }
        // a record or list in hand is opened here, and what it holds is named from now on
        _ => for _ in 0..3 { let i = 1 + r.n(root.sz as usize - 1) as u32; let mut sc = vec![]; let t = at(root, i, &mut sc); if t.sz < 4 || matches!(t.n, B(_)) || sc.is_empty() { continue } let q = r.n(sc.len()); let y = sc[q]; let (a, z) = (fresh(base("a")), fresh(base("b"))); let mut ed: Vec<(u32, T)> = vec![]; let mut kind = 0u8; let mut off = 0u32; let mut dead = false;
            let mut s2 = sc.clone(); pre(&t, i, &mut s2, &mut |k, u, sc| { if dead { return false } if matches!(u.n, L(..)) || !vs.useful(k) { return true } let d = (sc.len() - 1 - q) as u32; let w = vs.names(k, d); let v0 = vs.here(k); let mut fs = vec![]; let mut hs = vec![];
                for x in &w { match x { V_::D(d) if *d < DY && db.n[*d as usize].k == b'C' && (kind == 0 || kind == 1) => { let n = db.n[*d as usize]; if kind == 0 { off = n.v.clamp(0, 9) as u32 } kind = 1; if n.len <= off { dead = true; return false } hs.push(V_::D(db.kids[(n.st + off) as usize])); fs.push(V_::L(n.st + off + 1, n.len - off - 1)) } V_::L(p, n) if *p < DY && *n > 0 && (kind == 0 || kind == 2) => { kind = 2; hs.push(V_::D(db.kids[*p as usize])); fs.push(V_::L(p + 1, n - 1)) } _ => { dead = true; return false } } }
                let mut ws = ways(db, &v0, &fs, &v(z), r, true); ws.extend(ways(db, &v0, &hs, &v(a), r, true)); if ws.is_empty() { return true } let w = ws.swap_remove(r.n(ws.len())); if rbits(&w) <= rbits(u) || (matches!(u.n, V(_)) && w.sz <= 6 && r.p(0.5)) { ed.push((k, w)); return false } true });
            if dead || kind == 0 || ed.is_empty() { continue } let e = swap_in(&t, i, &mut ed); let s = if kind == 2 { v(y) } else { case(app(bi(UNC), v(y)), vec![if off == 0 || r.p(0.7) { bi(DROP) } else { lam(fresh(0), app(bi(DROP), mk(K(Kc::I(off as i64))))) }]) }; em(put(root, i, &case(s, vec![lams(&[a, z], e)])), "open") } }
}
/// drops of drops, heads and tails of drops
fn tidy(t: &T) -> T { let t = map(t, &mut |k| tidy(k)); let dn = |l: &T| -> Option<(i64, T)> { if let A(f, x) = &l.n { if matches!(f.n, B(TAIL)) { return Some((1, x.clone())) } if let A(g, k) = &f.n { if let (B(DROP), K(Kc::I(n))) = (&g.n, &k.n) { return Some((*n, x.clone())) } } } None };
    if let Some((a, l)) = dn(&t) { if let Some((b, l)) = dn(&l) { return apps(bi(DROP), &[mk(K(Kc::I(a + b))), l]) } } if let A(f, l) = &t.n { if matches!(f.n, B(HEAD)) { if let Some((1, l)) = dn(l) { return case(l, vec![lam(fresh(0), bi(HEAD))]) } } } t }
#[allow(unused)] fn used() { let _ = moves::eta; }
