//! Library learning: top-down pattern enumeration (Stitch), holes may use the pattern's own binders, exact prices.
use crate::{moves::Rng, term::{*, N::*}}; use std::collections::HashMap;
pub const STEP: f64 = 5.77 + 1.1536; pub const BIT: f64 = 5.5;
pub struct Nn { pub t: T, lab: u64, ch: Vec<u32>, bits: u32, pub w: f32, fv: Vec<u32>, val: bool, par: u32 }
pub struct Ar { pub n: Vec<Nn> }
fn h64(x: u64) -> u64 { x.wrapping_mul(0x9E3779B97F4A7C15) ^ (x >> 29) }
fn label(t: &T) -> u64 { match &t.n { V(x) => 10 | (*x as u64) << 8, L(..) => 1, A(..) => 2, C(_, b) => 3 | (b.len() as u64) << 8, S(i, b) => 4 | (b.len() as u64) << 8 | (*i as u64) << 16, F(_) => 5, Z(_) => 6, B(b) => 7 | (*b as u64) << 8, E => 8, K(_) => 9 | (h64(hash(t, &mut vec![])) >> 8 << 8) } }
/// number of arguments a term still waits for, as far as is known: 0 when it isn't surely a value
pub fn arity(t: &T, ar: &HashMap<u32, usize>) -> usize { match &t.n { V(x) => *ar.get(x).unwrap_or(&1), L(_, b) => 1 + if matches!(b.n, L(..)) { arity(b, ar) } else { 0 }, B(b) => AR[*b as usize] as usize, A(f, x) => { let a = arity(f, ar); if a > 1 && value(x, ar) { a - 1 } else { 0 } } _ => 0 } }
pub fn value(t: &T, ar: &HashMap<u32, usize>) -> bool { match &t.n { V(_) | L(..) | B(_) | K(_) | Z(_) => true, A(..) => arity(t, ar) > 0, S(_, b) => b.iter().all(|x| value(x, ar)), _ => false } }
pub fn arities(t: &T, ar: &mut HashMap<u32, usize>) { if let A(f, e) = &t.n { if let L(x, _) = &f.n { arities(e, ar); let a = arity(e, ar).max(1); ar.insert(*x, a); arities(f, ar); return } } for k in kids(t) { arities(&k, ar) } }
pub fn eta(t: &T, ar: &mut HashMap<u32, usize>) -> T {
    if let A(f, e) = &t.n { if let L(x, b) = &f.n { let e = eta(e, ar); let a = arity(&e, ar).max(1); ar.insert(*x, a); let b = eta(b, ar); if let A(g, y) = &b.n { if matches!(&y.n, V(z) if z == x) && occurs(*x, g) == 0 && arity(g, ar) > 0 { return app(g.clone(), e) } }
        let n = occurs(*x, &b); if n == 0 && value(&e, ar) { return b } if n == 1 && !knot(*x, &b) && (value(&e, ar) || strict1(&b, *x, 0) == Some(true)) || matches!(e.n, V(_)) { return sub(&b, *x, &e) } return app(lam(*x, b), e) } }
    let t = map(t, &mut |k| eta(k, ar)); if let L(x, b) = &t.n { if let A(f, a) = &b.n { if matches!(&a.n, V(y) if y == x) && occurs(*x, f) == 0 && arity(f, ar) > 0 { return f.clone() } } } t }
impl Ar {
    pub fn new(t: &T, w: &[f32], ar: &HashMap<u32, usize>) -> Ar { let mut a = Ar { n: Vec::with_capacity(t.sz as usize) }; a.add(t, w, ar); a }
    fn add(&mut self, t: &T, w: &[f32], ar: &HashMap<u32, usize>) -> u32 { let i = self.n.len(); self.n.push(Nn { t: t.clone(), lab: label(t), ch: vec![], bits: 0, w: w[i], fv: vec![], val: value(t, ar), par: u32::MAX }); let mut ch = vec![]; let mut fv: Vec<u32> = vec![]; let mut b = bits(&match &t.n { V(_) | B(_) | K(_) | E => t.clone(), _ => err() }, 24) - 24;
        for k in kids(t) { let c = self.add(&k, w, ar); self.n[c as usize].par = i as u32; b += self.n[c as usize].bits; for x in &self.n[c as usize].fv { if !fv.contains(x) { fv.push(*x) } } ch.push(c) }
        match &t.n { V(x) => fv.push(*x), L(x, _) => fv.retain(|y| y != x), C(_, bs) => b += 1 + bs.len() as u32, S(_, bs) => b += 9 + bs.len() as u32, _ => {} }
        let n = &mut self.n[i]; n.ch = ch; n.fv = fv; n.bits = b; i as u32 }
}
#[derive(Clone, Copy, Debug, PartialEq)] pub enum Tk { Op(u64), Bv(u8), Arg(u8) }
#[derive(Clone, Copy)] struct Sv<const Q: usize> { a: [u32; Q], n: u8 }
impl<const Q: usize> Sv<Q> { fn new() -> Self { Sv { a: [0; Q], n: 0 } } #[inline] fn push(&mut self, x: u32) -> bool { if self.n as usize == Q { return false } self.a[self.n as usize] = x; self.n += 1; true } #[inline] fn pop(&mut self) -> Option<u32> { if self.n == 0 { None } else { self.n -= 1; Some(self.a[self.n as usize]) } } }
impl<const Q: usize> std::ops::Deref for Sv<Q> { type Target = [u32]; #[inline] fn deref(&self) -> &[u32] { &self.a[..self.n as usize] } }
#[derive(Clone, Copy)] struct Site { root: u32, open: Sv<20>, bn: Sv<16>, args: Sv<4> }
#[derive(Clone)] pub struct Pat { pub u: f64, pub toks: Vec<Tk>, pub ex: u32, pub masks: Vec<u32>, pub thunk: Vec<bool>, pub sites: Vec<(u32, Vec<u32>, Vec<u32>)> }
pub struct Find<'a> { a: &'a Ar, pub top: Vec<Pat>, k: usize, floor: f64, maxarg: usize, pub exp: u64, pub done: u64, cap: u64, ex: Vec<u32>, spec: bool }
fn etas(a: &Ar, mut n: u32, bn: &[u32]) -> i32 { let mut s = 0; for b in bn.iter().rev() { let x = &a.n[n as usize]; if x.lab & 255 != 2 { break } let (f, y) = (x.ch[0], x.ch[1]); if a.n[y as usize].lab == (10 | (*b as u64) << 8) && !a.n[f as usize].fv.contains(b) { s += 20; n = f } else { break } } s }
impl<'a> Find<'a> {
    pub fn run(a: &'a Ar, k: usize, floor: f64, maxarg: usize, cap: u64, spec: bool) -> Find<'a> {
        let mut f = Find { a, top: vec![], k, floor, maxarg, exp: 0, done: 0, cap, ex: vec![], spec };
        let sites: Vec<Site> = (0..a.n.len() as u32).filter(|&i| !matches!(a.n[i as usize].lab & 255, 7..=10) ).map(|i| { let mut open = Sv::new(); open.push(i); Site { root: i, open, bn: Sv::new(), args: Sv::new() } }).collect();
        f.go(&sites, &mut vec![(true, 0)], &mut vec![], 0, &mut vec![], 0.0); f
    }
    fn bound(&self, sites: &[Site], skel: u32) -> f64 { // the matched part is the same size at every site that is kept
        let mut c: Vec<(u32, f32)> = Vec::with_capacity(sites.len()); for s in sites { c.push((skel + s.open.iter().map(|&o| self.a.n[o as usize].bits).sum::<u32>(), 0.0)) } c.sort_unstable_by(|a, b| b.0.cmp(&a.0)); let mut best = -1e9; let mut st = 0.0;
        for (i, x) in c.iter().enumerate() { st += x.1 as f64 * STEP * 1.0; if i > 0 { let u = BIT * (i as f64 * x.0 as f64 - 12.0 * (i + 1) as f64 - 8.0) - st * 0.0 - 2.0 * STEP; if u > best { best = u } } } best }
    fn thr(&self) -> f64 { if self.top.len() < self.k { self.floor } else { self.top.last().unwrap().u } }
    fn go(&mut self, sites: &[Site], hs: &mut Vec<(bool, u8)>, toks: &mut Vec<Tk>, skel: u32, args: &mut Vec<bool>, ovh: f64) {
        self.exp += 1; if self.exp > self.cap { return }
        let Some((st, ap)) = hs.pop() else { self.fin(sites, toks, args); return };
        if !toks.is_empty() && self.bound(sites, skel) - ovh <= self.thr() { hs.push((st, ap)); return }
        // expand the hole
        let mut gr: Vec<(u64, u8, Vec<Site>)> = vec![];
        for s in sites { let o = *s.open.last().unwrap(); let n = &self.a.n[o as usize]; let mut lab = n.lab; let mut bv = 255u8; if lab & 255 == 10 { if let Some(i) = s.bn.iter().position(|&b| b as u64 == lab >> 8) { bv = i as u8; lab = 0 } }
            let mut z = s.clone(); z.open.pop(); if let L(x, _) = &n.t.n { if !z.bn.push(*x) { continue } } if !n.ch.iter().rev().all(|&c| z.open.push(c)) { continue } match gr.iter_mut().find(|g| g.0 == lab && g.1 == bv) { Some(g) => g.2.push(z), None => gr.push((lab, bv, vec![z])) } }
        gr.sort_by_key(|g| std::cmp::Reverse(g.2.len()));
        for (lab, bv, zs) in gr { if zs.len() < 2 { continue } let base = hs.len(); let n = &self.a.n[*sites.iter().find(|s| s.root == zs[0].root).unwrap().open.last().unwrap() as usize]; let own = n.bits - n.ch.iter().map(|&c| self.a.n[c as usize].bits).sum::<u32>();
            match lab & 255 { _ if bv != 255 => {} 1 => hs.push((st && ap > 0, ap.saturating_sub(1))), 2 => { hs.push((st, 0)); hs.push((st, ap + 1)) } 3 => { let nb = n.ch.len() - 1; for _ in 0..nb { hs.push(if nb == 1 { (st, ap + 2) } else { (false, 0) }) } hs.push((st, 0)) } 4 => for _ in &n.ch { hs.push((st, 0)) }, 5 => hs.push((st, 0)), 6 => hs.push((false, 0)), _ => {} }
            toks.push(if bv != 255 { Tk::Bv(bv) } else { Tk::Op(lab) }); let ex = self.ex.len(); self.ex.push(0); self.go(&zs, hs, toks, skel + own, args, ovh); self.ex.truncate(ex); toks.pop(); hs.truncate(base); }
        if !toks.is_empty() {
            for j in 0..args.len() { let zs: Vec<Site> = sites.iter().filter(|s| self.same(s.args[j], *s.open.last().unwrap())).map(|s| { let mut z = s.clone(); z.open.pop(); z }).collect(); if zs.len() < 2 || self.a.n[*sites[0].open.last().unwrap() as usize].bits < 5 { continue } let mn = zs.iter().map(|z| self.a.n[z.args[j] as usize].bits).min().unwrap(); let was = args[j]; args[j] = was || st; toks.push(Tk::Arg(j as u8)); self.go(&zs, hs, toks, skel + mn.max(12) - 12, args, ovh); toks.pop(); args[j] = was; }
            if args.len() < self.maxarg { let zs: Vec<Site> = sites.iter().map(|s| { let mut z = s.clone(); let o = z.open.pop().unwrap(); z.args.push(o); z }).collect(); toks.push(Tk::Arg(args.len() as u8)); args.push(st); self.go(&zs, hs, toks, skel, args, ovh + BIT * (4.0 + 12.0 + 8.0)); args.pop(); toks.pop(); }
        }
        hs.push((st, ap));
    }
    fn same(&self, a: u32, b: u32) -> bool { a == b || (self.a.n[a as usize].bits == self.a.n[b as usize].bits && eq(&self.a.n[a as usize].t, &self.a.n[b as usize].t)) }
    fn fin(&mut self, sites: &[Site], toks: &[Tk], strict: &[bool]) {
        self.done += 1; let na = strict.len(); let mut masks = vec![0u32; na]; let mut thunk = vec![false; na];
        for s in sites { for j in 0..na { for x in &self.a.n[s.args[j] as usize].fv { if let Some(i) = s.bn.iter().position(|b| b == x) { if i > 31 { return } masks[j] |= 1 << i } } } }
        for j in 0..na { if masks[j] == 0 && !strict[j] && !self.spec && sites.iter().any(|s| !self.a.n[s.args[j] as usize].val) { thunk[j] = true } }
        // body size
        let s0 = &sites[0]; let mut body = self.a.n[s0.root as usize].bits as i32; let mut cnt = vec![0; na]; for t in toks { if let Tk::Arg(j) = t { cnt[*j as usize] += 1 } } for j in 0..na { body -= cnt[j] * self.a.n[s0.args[j] as usize].bits as i32; body += cnt[j] * (12 + 16 * masks[j].count_ones() as i32 + 4 * thunk[j] as i32) }
        let mut keep = vec![]; let mut tot = -BIT * (8 + 4 * na as i32 + body) as f64 - 3.0 * STEP;
        for s in sites { let b = self.a.n[s.root as usize].bits as i32; let w = self.a.n[s.root as usize].w as f64; let mut us = 12; let mut stp = 1.0 + 2.0 * na as f64; for j in 0..na { let mut bn = Sv::<16>::new(); for i in 0..16 { if masks[j] >> i & 1 == 1 { bn.push(s.bn[i]); } } us += 4 + self.a.n[s.args[j] as usize].bits as i32 + 4 * bn.len() as i32 + 4 * thunk[j] as i32 - etas(self.a, s.args[j], &bn); stp += 1.0 + 3.0 * bn.len() as f64 * 0.7 }
            let pa = self.a.n[s.root as usize].par; if pa != u32::MAX { if let L(x, _) = &self.a.n[pa as usize].t.n { let vl = 10 | (*x as u64) << 8; if (0..na).any(|j| self.a.n[s.args[j] as usize].lab == vl) && (0..na).filter(|&j| self.a.n[s.args[j] as usize].fv.contains(x)).count() == 1 { us -= 20; stp -= 2.0 } } }
            let g = BIT * (b - us) as f64 - w * stp * STEP; if g > 0.0 { tot += g; keep.push((s.root, s.bn.to_vec(), s.args.to_vec())) } }
        if keep.len() < 2 || tot <= self.thr() { return }
        let p = Pat { u: tot, toks: toks.to_vec(), ex: 0, masks, thunk, sites: keep }; let i = self.top.partition_point(|q| q.u >= tot); self.top.insert(i, p); self.top.truncate(self.k);
    }
}
pub fn perms(n: usize) -> Vec<Vec<usize>> { match n { 0 => vec![vec![]], 1 => vec![vec![0]], 2 => vec![vec![0, 1], vec![1, 0]], 3 => vec![vec![0, 1, 2], vec![0, 2, 1], vec![1, 0, 2], vec![1, 2, 0], vec![2, 0, 1], vec![2, 1, 0]], _ => { let mut o = vec![]; for p in perms(n - 1) { for i in 0..n { let mut q = p.clone(); q.insert(i, n - 1); o.push(q) } } o } } }
/// the program with the pattern pulled out: (helper's name, its definition, the rest). `rev`: arguments that take the pattern's binders in reverse
pub fn pull(a: &Ar, p: &Pat, perm: &[usize], rev: u32) -> (u32, T, T) {
    let h = fresh(base("g")); let ps: Vec<u32> = p.masks.iter().map(|_| fresh(base("p"))).collect(); let ord = |j: usize| { let mut v: Vec<usize> = (0..32).filter(|i| p.masks[j] >> i & 1 == 1).collect(); if rev >> j & 1 == 1 { v.reverse() } v };
    fn body(a: &Ar, id: u32, tk: &mut std::slice::Iter<Tk>, bs: &mut Vec<u32>, f: &dyn Fn(usize, &[u32]) -> T) -> T { match tk.next().unwrap() { Tk::Arg(j) => f(*j as usize, bs), Tk::Bv(i) => v(bs[*i as usize]), Tk::Op(_) => { let n = &a.n[id as usize]; if let L(x, _) = &n.t.n { let y = fresh(*x); bs.push(y); return lam(y, body(a, n.ch[0], tk, bs, f)) } if n.ch.is_empty() { return n.t.clone() } let k = n.ch.iter().map(|&c| body(a, c, tk, bs, f)).collect(); with(&n.t, k) } } }
    let b = body(a, p.sites[0].0, &mut p.toks.iter(), &mut vec![], &|j, bs| { let r = apps(v(ps[j]), &ord(j).iter().map(|&i| v(bs[i])).collect::<Vec<_>>()); if p.thunk[j] { mk(F(r)) } else { r } });
    let def = lams(&perm.iter().map(|&i| ps[i]).collect::<Vec<_>>(), b);
    let m: HashMap<u32, usize> = p.sites.iter().enumerate().map(|(i, s)| (s.0, i)).collect();
    fn go(a: &Ar, id: u32, m: &HashMap<u32, usize>, p: &Pat, f: &dyn Fn(usize, &dyn Fn(u32) -> T) -> T) -> T { if let Some(&i) = m.get(&id) { return f(i, &|c| go(a, c, m, p, f)) } let n = &a.n[id as usize]; if n.ch.is_empty() { return n.t.clone() } let k = n.ch.iter().map(|&c| go(a, c, m, p, f)).collect(); with(&n.t, k) }
    let rest = go(a, 0, &m, p, &|i, rec| { let s = &p.sites[i]; apps(v(h), &perm.iter().map(|&j| { let c = rec(s.2[j]); let bn: Vec<u32> = ord(j).iter().map(|&i| s.1[i]).collect(); if p.thunk[j] { mk(Z(c)) } else { lams(&bn, c) } }).collect::<Vec<_>>()) });
    (h, def, rest)
}
/// every place (outermost, innermost) where `let x = e` can go
pub fn binds(root: &T, x: u32, e: &T) -> Vec<T> {
    let tot = occurs(x, root); if tot == 0 { return vec![] } let need = free(e); let mut sc: Vec<u32> = vec![]; let mut t = root.clone(); let mut i = 0u32; let mut ok = vec![]; let mut infn = false;
    loop { if need.iter().all(|n| sc.contains(n)) && !infn { ok.push((i, t.clone())) }
        // not between a let's lambda and its argument
        infn = matches!(&t.n, A(f, _) if matches!(f.n, L(..)));
        if let L(y, _) = &t.n { sc.push(*y) } i += 1; let mut nx = None; let mut fst = true; for k in kids(&t) { if occurs(x, &k) == tot { nx = Some(k); break } i += k.sz; fst = false } infn = infn && fst; match nx { Some(k) => t = k, None => break } }
    let mut o = vec![]; for (n, (i, t)) in ok.iter().enumerate() { if n == 0 || n + 1 == ok.len() || n + 2 == ok.len() || n == ok.len() / 2 { o.push(put(root, *i, &let_(x, e.clone(), t.clone()))) } } o
}
/// x applied to something that already holds x: a recursion's knot
fn knot(x: u32, t: &T) -> bool { match &t.n { A(f, a) => (matches!(&a.n, V(y) if *y == x) && occurs(x, f) > 0) || knot(x, f) || knot(x, a), _ => kids(t).iter().any(|k| knot(x, k)) } }
/// all helpers written out; `pick` chooses which lets go
pub fn inline(t: &T, pick: &mut dyn FnMut(u32) -> bool, ar: &mut HashMap<u32, usize>) -> T {
    if let A(f, e) = &t.n { let f = inline(f, pick, ar); let e = inline(e, pick, ar); 
        if let L(x, b) = &f.n { if !knot(*x, b) && value(&e, ar) && !matches!(e.n, K(crate::term::K::D1)) && pick(*x) { let mut m = b.clone(); let n = occurs(*x, b); for _ in 0..n { m = sub1(&m, *x, &uniq(&e, &mut vec![])) } return inline_top(&m, ar) } let a = arity(&e, ar).max(1); ar.insert(*x, a); }
        return app(f, e) }
    map(t, &mut |k| inline(k, pick, ar))
}
fn sub1(t: &T, x: u32, e: &T) -> T { fn go(t: &T, x: u32, e: &T, d: &mut bool) -> T { if *d { return t.clone() } if let V(y) = &t.n { if *y == x { *d = true; return e.clone() } } map(t, &mut |k| go(k, x, e, d)) } go(t, x, e, &mut false) }
/// beta steps made possible by a substitution
fn inline_top(t: &T, ar: &mut HashMap<u32, usize>) -> T {
    if let A(f, e) = &t.n { let f = inline_top(f, ar); let e = inline_top(e, ar); if let L(x, b) = &f.n { let n = occurs(*x, b); if !knot(*x, b) && (matches!(e.n, V(_) | B(_) | L(..)) || value(&e, ar) && n <= 1 || matches!(e.n, A(..)) && value(&e, ar) || n == 1 && strict1(b, *x, 0) == Some(true)) { let mut m = b.clone(); for _ in 0..n { m = sub1(&m, *x, &uniq(&e, &mut vec![])) } return inline_top(&m, ar) } } return app(f, e) }
    map(t, &mut |k| inline_top(k, ar))
}
/// is the single use of x surely evaluated?
pub fn strict1(t: &T, x: u32, ap: u32) -> Option<bool> { match &t.n { V(y) => if *y == x { Some(true) } else { None }, L(_, b) => strict1(b, x, ap.saturating_sub(1)).map(|s| s && ap > 0), A(f, a) => strict1(f, x, ap + 1).or_else(|| strict1(a, x, 0)), C(s, bs) => strict1(s, x, 0).or_else(|| bs.iter().find_map(|b| strict1(b, x, if bs.len() == 1 { ap + 2 } else { 0 })).map(|s| s && bs.len() == 1)), S(_, b) => b.iter().find_map(|b| strict1(b, x, 0)), F(b) => strict1(b, x, 0), Z(b) => strict1(b, x, 0).map(|_| false), _ => None } }
pub fn all_inline(t: &T) -> T { let mut t = t.clone(); for _ in 0..12 { let u = uniq(&inline(&t, &mut |_| true, &mut HashMap::new()), &mut vec![]); if eq(&u, &t) { break } t = u } t }
/// the rewrite at one place, repeated wherever the surroundings look the same
pub fn everywhere(root: &T, r: &mut Rng, f: &dyn Fn(&T, &mut Rng) -> Vec<T>) -> Option<T> {
    fn shape(t: &T, d: u32) -> u64 { if d == 0 { return 7 } let mut h = match &t.n { V(_) => 10, K(_) => 9, _ => label(t) }; for k in kids(t) { h = h64(h.rotate_left(7) ^ shape(&k, d - 1)) } h }
    let i = r.n(root.sz as usize) as u32; let t = at(root, i, &mut vec![]); let sd = r.u() | 1; let o = f(&t, &mut Rng(sd)); if o.is_empty() { return None } let j = r.n(o.len()); let d = 2 + r.n(3) as u32; let sh = shape(&t, d); let l = o.len();
    fn go(t: &T, sh: u64, d: u32, l: usize, j: usize, sd: u64, f: &dyn Fn(&T, &mut Rng) -> Vec<T>) -> T { let t = map(t, &mut |k| go(k, sh, d, l, j, sd, f)); if shape(&t, d) == sh { let o = f(&t, &mut Rng(sd)); if o.len() == l { return o[j].clone() } } t }
    Some(go(root, sh, d, l, j, sd, f))
}

pub fn every_at(root: &T, i: u32, j: usize, d: u32, f: &dyn Fn(&T) -> Vec<T>) -> T {
    fn shape(t: &T, d: u32) -> u64 { if d == 0 { return 7 } let mut h = match &t.n { V(_) => 10, K(_) => 9, _ => label(t) }; for k in kids(t) { h = h64(h.rotate_left(7) ^ shape(&k, d - 1)) } h }
    let t = at(root, i, &mut vec![]); let sh = shape(&t, d); let l = f(&t).len();
    fn go(t: &T, sh: u64, d: u32, l: usize, j: usize, f: &dyn Fn(&T) -> Vec<T>) -> T { let t = map(t, &mut |k| go(k, sh, d, l, j, f)); if shape(&t, d) == sh { let o = f(&t); if o.len() == l { return o[j].clone() } } t }
    go(root, sh, d, l, j, f)
}
