//! The cheapest way to write a tree with a given set of helpers: exact in bits by dynamic programming, steps from the measured run.
use crate::term::{*, N::*}; use crate::pat::*;
/// mode 0 a function or value, 1 a value worked out once (strict name), 2 a delayed term
#[derive(Clone, Debug)]
pub struct Var { pub p: usize, pub ord: Vec<u8>, pub mode: u8 }
pub struct Table { pub at: Vec<i32>, pub ms: Vec<Mt>, pub up: Vec<u64> }
impl Table { pub fn new(p: &T, h: usize, tr: &Tree) -> Table { let mut at = vec![-1; tr.t.len()]; let mut ms = vec![]; for n in 0..tr.t.len() as u32 { let mut m = Mt { n, args: vec![(u32::MAX, vec![]); h], ie: 0.0, nodes: vec![], occ: vec![] }; if matches(p, tr, n, &mut vec![], &mut m) {
        // a computed argument is worked out where the call is, not where the hole is
        for (a, ps) in &m.args { if ps.is_empty() { let d = tr.w[n as usize] - tr.w[*a as usize]; let u = &tr.t[*a as usize]; if crate::core::is_val(u) { m.ie += ST * d } else if tr.w[*a as usize] > 0.0 { m.ie += d * tr.es[*a as usize] / tr.w[*a as usize] } else { m.ie += d * 25.0 } } }
        for (o, k) in &m.occ { m.ie += ST * tr.w[*o as usize] * (1 + 2 * k) as f64 } at[n as usize] = ms.len() as i32; ms.push(m) } } let mut up = vec![0u64; tr.t.len() / 64 + 1]; for m in &ms { let mut n = m.n; loop { if up[n as usize / 64] >> (n % 64) & 1 == 1 { break } up[n as usize / 64] |= 1 << (n % 64); if tr.par[n as usize] == u32::MAX { break } n = tr.par[n as usize] } } Table { at, ms, up } } }
pub struct Sol<'a> { pub tr: &'a Tree, pub vs: Vec<(&'a Var, &'a Table, &'a [u32])>, pub cost: Vec<f64>, pub nm: Vec<u32> }
const INF: f64 = 1e15;
impl<'a> Sol<'a> {
    pub fn solve(tr: &'a Tree, vs: Vec<(&'a Var, &'a Table, &'a [u32])>, buf: Vec<f64>) -> Sol<'a> { let mut s = Sol { tr, vs, cost: buf, nm: vec![] }; s.cost.clear(); for n in 0..tr.t.len() as u32 { let c = s.node(n, &mut None); s.cost.push(c) } s }
    /// the same, when only the places of these helpers and what is above them can change
    pub fn again(tr: &'a Tree, vs: Vec<(&'a Var, &'a Table, &'a [u32])>, mut buf: Vec<f64>, base: &[f64]) -> Sol<'a> { buf.clear(); buf.extend_from_slice(base); let nw = tr.t.len() / 64 + 1; let mut d = [0u64; 24]; for v in &vs { for (x, y) in d[..nw].iter_mut().zip(&v.1.up) { *x |= y } } let mut s = Sol { tr, vs, cost: buf, nm: vec![] }; for z in 0..nw { let mut b = d[z]; while b != 0 { let n = (z * 64) as u32 + b.trailing_zeros(); b &= b - 1; let c = s.node(n, &mut None); s.cost[n as usize] = c } } s }
    pub fn total(&self) -> f64 { *self.cost.last().unwrap() }
    fn chain(&self, n: u32) -> (&'a [u32], u32) { let c = &self.tr.ch[n as usize]; (c, n - c.len() as u32) }
    /// cost of node n; with out, also its term
    pub fn node(&self, n: u32, out: &mut Option<T>) -> f64 {
        let i = n as usize; let mut best = self.tr.cs[i]; for &k in &self.tr.kd[i] { best += self.cost[k as usize] } let mut how = 0usize; // 0 plain, 1 stripped, 2.. tile
        let ch = if let L(..) = self.tr.t[i].n { Some(self.chain(n)) } else { None };
        if let Some((c, b)) = &ch { let x = self.strip(*b, *c, self.tr.w[i], &mut None); if x < best - 1e-9 { best = x; how = 1 } }
        for j in 0..self.vs.len() { let k = self.vs[j].1.at[i]; if k >= 0 { let x = self.tile(j, k as usize, 0, &mut None); if x < best - 1e-9 { best = x; how = 2 + j } } }
        if out.is_some() { match how { 0 => { let ks: Vec<T> = self.tr.kd[i].iter().map(|&k| self.emit(k)).collect(); *out = Some(if ks.is_empty() { self.tr.t[i].clone() } else { with(&self.tr.t[i], ks) }) } 1 => { let (c, b) = ch.unwrap(); self.strip(b, c, self.tr.w[i], out); } j => { self.tile(j - 2, self.vs[j - 2].1.at[i] as usize, 0, out); } } }
        best
    }
    pub fn emit(&self, n: u32) -> T { let mut o = Some(err()); self.node(n, &mut o); o.unwrap() }
    /// the cheapest f with b = [f qs..]
    pub fn strip(&self, b: u32, qs: &[u32], wt: f64, out: &mut Option<T>) -> f64 {
        // what is left is worked out wt times, no longer once a round
        let mv = |x: u32| { let w = self.tr.w[x as usize]; if w > wt { (1.0 - wt / w) * self.tr.es[x as usize] } else { 0.0 } };
        if qs.is_empty() { if out.is_some() { *out = Some(self.emit(b)) } return self.cost[b as usize] - mv(b) }
        let i = b as usize; let q = *qs.last().unwrap(); let mut best = INF; let mut how = 0; let rest = &qs[..qs.len() - 1];
        if let A(m, x) = &self.tr.t[i].n { let km = self.tr.kd[i][0]; let run = (self.tr.e[i] - ST * self.tr.w[i]).max(0.0); // a builtin still runs when its last argument comes later
            if matches!(x.n, V(y) if y == q) && qs.iter().all(|q| occurs(*q, m) == 0 || rest.contains(q)) && occurs(q, m) == 0 { let c = self.strip(km, rest, wt, &mut None) + run; if c < best { best = c; how = 1 } }
            if let A(g, y) = &m.n { if matches!(g.n, B(6 | 12 | 21)) && matches!(y.n, V(z) if z == q) && rest.is_empty() && occurs(q, x) == 0 { let c = run - mv(self.tr.kd[i][1]) + self.cost[self.tr.kd[i][1] as usize] + self.tr.cs[km as usize] + self.cost[self.tr.kd[km as usize][0] as usize]; if c < best { best = c; how = 2 } } } }
        for j in 0..self.vs.len() { let k = self.vs[j].1.at[i]; if k >= 0 && self.fits(j, k as usize, qs) { let w = self.tr.w[i]; let c = self.tile(j, k as usize, qs.len(), &mut None) - if w > wt { (w - wt) * ST * (2 * (self.vs[j].0.ord.len() - qs.len()) + 1) as f64 } else { 0.0 }; if c < best { best = c; how = 3 + j } } }
        if out.is_some() { match how { 0 => panic!("no way"), 1 => { self.strip(self.tr.kd[i][0], rest, wt, out); } 2 => { let km = self.tr.kd[i][0]; *out = Some(app(self.emit(self.tr.kd[km as usize][0]), self.emit(self.tr.kd[i][1]))) } j => { self.tile(j - 3, self.vs[j - 3].1.at[i] as usize, qs.len(), out); } } }
        best
    }
    fn fits(&self, j: usize, k: usize, qs: &[u32]) -> bool {
        let (v, t, fr) = &self.vs[j]; let m = &t.ms[k]; let h = v.ord.len(); if h < qs.len() || v.mode != 0 { return false }
        for (z, q) in qs.iter().enumerate() { if fr.contains(q) { return false } let (a, ps) = &m.args[v.ord[h - qs.len() + z] as usize]; if !ps.is_empty() || !matches!(self.tr.t[*a as usize].n, V(y) if y == *q) { return false } }
        v.ord[..h - qs.len()].iter().all(|&o| { let a = &self.tr.t[m.args[o as usize].0 as usize]; qs.iter().all(|q| occurs(*q, a) == 0) })
    }
    /// a call, without its last s arguments
    fn tile(&self, j: usize, k: usize, s: usize, out: &mut Option<T>) -> f64 {
        let (v, t, _) = &self.vs[j]; let m = &t.ms[k]; let w = self.tr.w[m.n as usize]; let h = v.ord.len() - s;
        let mut c = match v.mode { 0 => BT * (12 + 4 * h) as f64 + ST * w * (1 + h + v.ord.len().max(1) - 1) as f64 + m.ie - if v.ord.is_empty() { ST * w } else { 0.0 }, 1 => BT * 12.0 + ST * w, _ => BT * 16.0 + ST * 2.0 * w + m.ie };
        let mut f = out.as_ref().map(|_| { let x = crate::term::v(self.nm[j]); if v.mode == 2 { mk(F(x)) } else { x } });
        for &o in &v.ord[..h] { let (a, ps) = &m.args[o as usize]; if out.is_some() { let mut z = Some(err()); c += self.arg(*a, ps, w, &mut z); f = Some(app(f.unwrap(), z.unwrap())) } else { c += self.arg(*a, ps, w, &mut None) } }
        if out.is_some() { *out = f } c
    }
    pub fn arg(&self, a: u32, ps: &[u32], wt: f64, out: &mut Option<T>) -> f64 {
        if ps.is_empty() { if out.is_some() { *out = Some(self.emit(a)) } return self.cost[a as usize] }
        let wr = BT * 4.0 + ST * self.tr.w[a as usize]; let n = ps.len(); let mut best = wr * n as f64 + self.cost[a as usize]; let mut how = 0; let (ch, b) = self.chain(a);
        for s in 1..=n { let mut q = ps[n - s..].to_vec(); q.extend(ch); let c = wr * (n - s) as f64 + self.strip(b, &q, if s == n { wt } else { self.tr.w[a as usize] }, &mut None); if c < best - 1e-9 { best = c; how = s } }
        if out.is_some() { let mut z = Some(err()); if how == 0 { z = Some(self.emit(a)) } else { let mut q = ps[n - how..].to_vec(); q.extend(ch); self.strip(b, &q, if how == n { wt } else { self.tr.w[a as usize] }, &mut z); } *out = Some(lams(&ps[..n - how], z.unwrap())) }
        best
    }
}
