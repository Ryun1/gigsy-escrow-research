//! refill CASES PROGRAM.tok MODE..: cut a region out of a program and refill it exhaustively by size. See inbox/Q50-x8.md.
mod m; mod t;
use m::*; use t::*; use std::collections::HashSet; use std::rc::Rc; use std::time::Instant;
#[derive(Clone, Copy)] struct Ent { id: u32, b: i32, fun: bool, noerr: bool }
struct Tab { cs: Vec<usize>, en: Vec<u32>, pos: Vec<u32>, e: Vec<Ent>, v: Vec<V>, st: Vec<usize>, tmax: i32 }
impl Tab { fn val(&self, e: usize, i: usize) -> V { self.v[e * self.cs.len() + i] } fn upto(&self, b: i32) -> usize { if b < 0 { 0 } else { self.st[(b as usize + 1).min(self.st.len() - 1)] } } }
type St = (usize, u32, u32);
struct K { t: T, fr: Vec<u8> }
struct Cx { p: P, db: &'static Db, gs: Vec<G>, sharp: Vec<(u32, bool)>, mc: Vec<Mc>, sm: Mc, h: [u32; 64], d0: u8, ks: Vec<K>, end: f64, out: bool, trunc: bool, lost: i32, tests: u64, tabs: u64, cap: usize, lx: i32, nk: u8, memo: u64, aw: Vec<u32>, lim: usize, hide: u8, blt: Vec<u8>, ints: Vec<i64> }
extern "C" { fn clock() -> u64; }
fn cpu() -> f64 { unsafe { clock() as f64 / 1e6 } }
const HOLE_SIB: u8 = 250; const W: u8 = 255;
fn isfun(v: V) -> bool { matches!(v, V::Clo(..) | V::Bi(..) | V::Unk(_)) }
impl Cx {
    fn late(&mut self) -> bool { if self.out { return true } if cpu() > self.end { self.out = true } self.out }
    /// all terms up to tmax bits with different values on the given environments
    fn build(&mut self, d: u8, cs: Vec<usize>, en: Vec<u32>, tmax: i32, nest: u8) -> Tab {
        self.tabs += 1; let n = cs.len(); let db = self.db; let cap = if nest == 0 { self.cap } else { self.cap / 8 }; let mut pos = vec![u32::MAX; self.sharp.len()]; for (i, &c) in cs.iter().enumerate() { pos[c] = i as u32 }
        let mut t = Tab { cs, en, pos, e: vec![], v: vec![], st: vec![0; 5], tmax }; let mut seen: HashSet<u64> = HashSet::new(); let mut pend: Vec<Vec<(u32, Vec<V>)>> = (0..=tmax.max(20) as usize + 1).map(|_| vec![]).collect(); let mut xs: Vec<Vec<u32>> = vec![vec![]; tmax.max(20) as usize + 1];
        let mut atoms: Vec<(i32, u32)> = vec![(4, { self.p.o.push(Op::Err); self.p.o.len() as u32 - 1 })];
        for s in self.hide..d { self.p.o.push(Op::Var(s)); atoms.push((12, self.p.o.len() as u32 - 1)) }
        for i in 0..self.blt.len() { let b = self.blt[i]; self.p.o.push(Op::Bi(b)); atoms.push((11 + 4 * FO[b as usize] as i32, self.p.o.len() as u32 - 1)) }
        for (b, v) in [(10, V::U), (11, V::Bo(false)), (11, V::Bo(true)), (18, V::I(0)), (18, V::I(1)), (18, V::I(2)), (18, V::I(3)), (18, V::I(6)), (18, V::I(7)), (18, V::I(8)), (18, V::I(9))] { self.p.o.push(Op::Con(v)); atoms.push((b, self.p.o.len() as u32 - 1)) }
        for i in 0..self.ints.len() { let v = self.ints[i]; self.p.o.push(Op::Con(V::I(v))); atoms.push((bits(&T::I(v), 0) as i32, self.p.o.len() as u32 - 1)) }
        for (_, n, v) in KT.read().unwrap().iter() { self.p.o.push(Op::Con(*v)); atoms.push((match n { Some(n) => 19 + 8 * *n as i32 + 8 * n.div_ceil(255) as i32, None => 21 }, self.p.o.len() as u32 - 1)) }
        for i in 0..self.ks.len() { let f = self.ks[i].fr.clone(); let w = (d - self.d0) as usize; if f.is_empty() || w > 0 { for c in 0..w.pow(f.len() as u32) { let mut c = c; let mut m = vec![]; for &x in &f { m.push((x, self.d0 + (c % w) as u8)); c /= w } let mut hi = 100; let k = ren(&self.ks[i].t, &mut m, &mut hi); let id = add(&mut self.p, &k); atoms.push((4, id)) } } }
        let mut buf: Vec<V> = vec![V::Err; n];
        macro_rules! ins { ($b:expr, $op:expr) => {{ let mut h = 5u64; let mut any = false; for i in 0..n { let v = buf[i]; any |= v != V::Err; h = mix(h, self.mc[t.cs[i]].sig(db, v)) } if any && seen.insert(h) || t.e.is_empty() { let id = $op; let fun = buf.iter().any(|&v| isfun(v)); let noerr = buf.iter().all(|&v| v != V::Err); t.e.push(Ent { id, b: $b, fun, noerr }); t.v.extend(&buf); true } else { false } }} }
        for b in 4..=tmax {
            if self.late() { self.trunc = true; t.tmax = b - 1; break }
            for k in 0..atoms.len() { let (ab, id) = atoms[k]; if ab != b { continue } let cks: Vec<Ck> = t.cs.iter().map(|&c| self.mc[c].ck()).collect(); for i in 0..n { let c = t.cs[i]; buf[i] = match self.mc[c].run(&self.p, db, &self.h, 0, S::Ev(id, t.en[i], 0)) { Out::Done(v) => v, Out::Fail => V::Err, _ => V::Unk(id) } } if !ins!(b, id) { for i in 0..n { self.mc[t.cs[i]].back(cks[i]) } } }
            for (id, vs) in std::mem::take(&mut pend[b as usize]) { buf.copy_from_slice(&vs); ins!(b, id); }
            // applications
            for bf in 4..(b - 7).max(4) { let bx = b - 4 - bf; if bx < 4 || bx as usize + 1 >= t.st.len() || bf as usize + 1 >= t.st.len() { continue }
                for f in t.st[bf as usize]..t.st[bf as usize + 1] { if !t.e[f].fun { continue }
                    for x in t.st[bx as usize]..t.st[bx as usize + 1] {
                        if x == 0 { continue } let mut any = false; let nid = self.p.o.len() as u32;
                        let mut done = 0; let cks: Vec<Ck> = Vec::new(); let _ = cks; for i in 0..n { self.ckb(i, t.cs[i]) }
                        for i in 0..n { let (fv, xv) = (t.val(f, i), t.val(x, i)); buf[i] = if fv == V::Err || xv == V::Err { V::Err } else if matches!(fv, V::Unk(_)) || matches!(xv, V::Unk(_)) { V::Unk(nid) } else if !isfun(fv) { V::Err } else { let m = &mut self.mc[t.cs[i]]; let k = m.frame(Fr::Fun(fv, 0)); match m.run(&self.p, db, &self.h, 0, S::Ret(xv, k)) { Out::Done(v) => v, Out::Fail => V::Err, _ => V::Unk(nid) } }; any |= buf[i] != V::Err; done = i }
                        let _ = done; if !any || !ins!(b, { self.p.o.push(Op::App(t.e[f].id, t.e[x].id)); nid }) { for i in 0..n { let c = self.ckg(i); self.mc[t.cs[i]].back(c) } }
                    } } }
            // case with one or two branches whose values are known
            for nb in 1..=2usize { for bs in 11..(b - 4 - nb as i32) { let rest = b - 5 - nb as i32 - bs; if rest < 4 { break } if bs as usize + 1 >= t.st.len() { break }
                for s in t.st[bs as usize]..t.st[bs as usize + 1] { let mut mask = 0; for i in 0..n { match t.val(s, i) { V::Unk(_) => mask |= 7, v => if let Some((j, a, _, _)) = self.mc[t.cs[i]].pick(db, v, nb as u8) { mask |= 1 << j; if a > 0 { mask |= 4 } } } } if mask == 0 || nb == 2 && mask & 3 != 3 { continue }
                    let splits: Vec<(i32, i32)> = if nb == 1 { vec![(rest, 0)] } else { (4..=rest - 4).map(|a| (a, rest - a)).collect() };
                    for (b0, b1) in splits { if b0 as usize + 1 >= t.st.len() || b1 as usize + 1 >= t.st.len() { continue } let r1 = if nb == 1 { 0..1 } else { t.st[b1 as usize]..t.st[b1 as usize + 1] };
                        for x0 in t.st[b0 as usize]..t.st[b0 as usize + 1] { if mask & 4 != 0 && !t.e[x0].fun { continue } if nb == 1 && x0 == 0 { continue } for x1 in r1.clone() {
                            if nb == 2 && x0 == x1 { continue } let nid = self.p.o.len() as u32; let mut any = false; for i in 0..n { self.ckb(i, t.cs[i]) }
                            for i in 0..n { let sv = t.val(s, i); let m = &mut self.mc[t.cs[i]]; buf[i] = if let V::Unk(_) = sv { V::Unk(nid) } else { match m.pick(db, sv, nb as u8) { None => V::Err, Some((j, a, p, q)) => { let bv = t.val(if j == 0 { x0 } else { x1 }, i); if a == 0 || bv == V::Err { bv } else if let V::Unk(_) = bv { V::Unk(nid) } else { let k = if a == 1 { m.frame(Fr::A1(p, 0)) } else { m.frame(Fr::A2(p, q, 0)) }; match m.run(&self.p, db, &self.h, 0, S::Ret(bv, k)) { Out::Done(v) => v, Out::Fail => V::Err, _ => V::Unk(nid) } } } } }; any |= buf[i] != V::Err }
                            if !any || !ins!(b, { let st = self.p.bl.len() as u32; self.p.bl.push(t.e[x0].id); if nb == 2 { self.p.bl.push(t.e[x1].id) } self.p.o.push(Op::Case(t.e[s].id, st, nb as u8)); nid }) { for i in 0..n { let c = self.ckg(i); self.mc[t.cs[i]].back(c) } }
                        } } } } } }
            // functions: constant ones from the table, others from a syntactic list over the new variable
            if b >= 8 { let (lo, hi) = if (b as usize - 4) + 1 < t.st.len() { (t.st[b as usize - 4], t.st[b as usize - 3]) } else { (0, 0) }; for x in lo..hi { let id = self.p.o.len() as u32; for i in 0..n { buf[i] = V::Clo(id, t.en[i]) } let tid = t.e[x].id; ins!(b, { self.p.o.push(Op::Lam(W, tid)); id }); }
                if b >= 16 { for j in 0..xs[b as usize - 4].len() { let u = xs[b as usize - 4][j]; let id = self.p.o.len() as u32; for i in 0..n { buf[i] = V::Clo(id, t.en[i]) } ins!(b, { self.p.o.push(Op::Lam(d, u)); id }); } } }
            if b >= 26 { let bx = b as usize - 14; for x in t.st[bx]..t.st[bx + 1] { for tag in 0..2u8 { let id = self.p.o.len() as u32; for i in 0..n { let c = t.cs[i]; let v = t.val(x, i); buf[i] = if v == V::Err { v } else if let V::Unk(_) = v { V::Unk(id) } else { self.mc[c].cons1(tag, v) } } let tid = t.e[x].id; ins!(b, { let st = self.p.bl.len() as u32; self.p.bl.push(tid); self.p.o.push(Op::Cons(tag, st, 1)); id }); } } }
            t.st.push(t.e.len()); debug_assert!(t.st.len() == b as usize + 2);
            if b <= self.lx && b < tmax - 3 { let mut o = vec![]; let mut nw = |p: &mut P, op: Op| { p.o.push(op); o.push(p.o.len() as u32 - 1) }; if b == 12 { nw(&mut self.p, Op::Var(d)) } if b >= 26 { for j in 0..xs[b as usize - 14].len() { let u = xs[b as usize - 14][j]; if !matches!(self.p.o[u as usize], Op::Lam(..)) { for tag in 0..2 { let st = self.p.bl.len() as u32; self.p.bl.push(u); nw(&mut self.p, Op::Cons(tag, st, 1)) } } } } if b >= 16 { for j in 0..xs[b as usize - 4].len() { let u = xs[b as usize - 4][j]; nw(&mut self.p, Op::Lam(W, u)) } }
                for bu in 12..=(b - 8) { let bt = b - 4 - bu; if bt < 4 { continue } for j in 0..xs[bu as usize].len() { let u = xs[bu as usize][j]; let ulam = matches!(self.p.o[u as usize], Op::Lam(..)); for x in t.st[bt as usize]..t.st[bt as usize + 1] { if x == 0 { continue } let e = t.e[x]; if e.fun { nw(&mut self.p, Op::App(e.id, u)) } if !ulam { nw(&mut self.p, Op::App(u, e.id)) } } if !ulam { for l in 0..xs[bt as usize].len() { let w = xs[bt as usize][l]; nw(&mut self.p, Op::App(u, w)) } if bt >= 6 { for x in t.st[bt as usize - 2]..t.st[bt as usize - 1] { let e = t.e[x]; if e.fun { let st = self.p.bl.len() as u32; self.p.bl.push(e.id); nw(&mut self.p, Op::Case(u, st, 1)) } } } } } }
                let nt = t.e.len(); let scr: Vec<bool> = (0..nt).map(|x| (0..n).any(|i| matches!(t.val(x, i), V::Unk(_)) || self.mc[t.cs[i]].pick(db, t.val(x, i), 1).is_some() || self.mc[t.cs[i]].pick(db, t.val(x, i), 2).is_some())).collect(); let rg = |z: i32| if z < 0 || z as usize + 1 >= t.st.len() { 0..0 } else { t.st[z as usize]..t.st[z as usize + 1] };
                for bu in 12..=(b - 15) { for j in 0..xs[bu as usize].len() { let u = xs[bu as usize][j]; let ulam = matches!(self.p.o[u as usize], Op::Lam(..)); let rest = b - 7 - bu;
                    if !ulam { for b0 in 4..=rest - 4 { for x0 in rg(b0) { for x1 in rg(rest - b0) { if x0 == x1 { continue } let st = self.p.bl.len() as u32; self.p.bl.extend([t.e[x0].id, t.e[x1].id]); self.p.o.push(Op::Case(u, st, 2)); o.push(self.p.o.len() as u32 - 1) } } } }
                    for x in rg(b - 6 - bu) { if scr[x] { let st = self.p.bl.len() as u32; self.p.bl.push(u); self.p.o.push(Op::Case(t.e[x].id, st, 1)); o.push(self.p.o.len() as u32 - 1) } }
                    for bs in 11..=rest - 4 { for x in rg(bs) { if !scr[x] { continue } for y in rg(rest - bs) { for w in 0..2 { let st = self.p.bl.len() as u32; if w == 0 { self.p.bl.extend([u, t.e[y].id]) } else { self.p.bl.extend([t.e[y].id, u]) } self.p.o.push(Op::Case(t.e[x].id, st, 2)); o.push(self.p.o.len() as u32 - 1) } } } } } }
                xs[b as usize] = o }
            // case s (\a b. body): the body's own table
            if nest < 2 { let (lo, hi) = (t.st[b as usize], t.st[b as usize + 1]); let bb = tmax - b - 14; if bb >= 12 { for s in lo..hi {
                let mut cs = vec![]; let mut en = vec![]; let mut ix = vec![]; for i in 0..n { if let Some((0, 2, x, y)) = self.mc[t.cs[i]].pick(db, t.val(s, i), 1).filter(|p| p.1 == 2) { let m = &mut self.mc[t.cs[i]]; let e = m.push(x, t.en[i], d); let e = m.push(y, e, d + 1); cs.push(t.cs[i]); en.push(e); ix.push(i) } }
                if cs.is_empty() { continue } let sub = self.build(d + 2, cs, en, bb, nest + 1); let l2 = if t.e[s].noerr { 0 } else { 0 }; let _ = l2;
                for x in 1..sub.e.len() { let mut vs = vec![V::Err; n]; for (j, &i) in ix.iter().enumerate() { vs[i] = sub.val(x, j) } let l1 = self.p.o.len() as u32; self.p.o.push(Op::Lam(d + 1, sub.e[x].id)); self.p.o.push(Op::Lam(d, l1)); let st = self.p.bl.len() as u32; self.p.bl.push(l1 + 1); self.p.o.push(Op::Case(t.e[s].id, st, 1)); let tot = (b + 14 + sub.e[x].b) as usize; if tot <= tmax as usize { pend[tot].push((l1 + 2, vs)) } }
            } } }
            if t.e.len() > cap && b < tmax { t.tmax = b; if nest == 0 { self.trunc = true; self.lost = self.lost.max(tmax - b) } break }
        }
        while t.st.len() < tmax as usize + 2 { let l = t.e.len(); t.st.push(l) } t
    }
    #[inline] fn ckb(&mut self, i: usize, c: usize) { let k = self.mc[c].ck(); CKS.with(|v| { let v = unsafe { &mut *v.get() }; if v.len() <= i { v.resize(i + 1, k) } v[i] = k }) }
    #[inline] fn ckg(&self, i: usize) -> Ck { CKS.with(|v| unsafe { (&*v.get())[i] }) }
    /// fills hole r with op, goes on to the next hole in every state; None when an answer is already wrong
    fn expand(&mut self, st: &[St], r: u8, id: u32) -> Option<Vec<(St, u8)>> {
        self.h[r as usize] = id; let mut o = vec![];
        for &(c, e, k) in st { match self.mc[c].run(&self.p, self.db, &self.h, r + 1, S::Ev(id, e, k)) { Out::Hole(j, e, k) => if j < 200 || j == HOLE_SIB { o.push(((c, e, k), j)) }, x => if matches!(x, Out::Done(V::U)) != self.sharp[c].1 { return None } } } Some(o)
    }
    fn op(&mut self, o: Op) -> u32 { self.p.o.push(o); self.p.o.len() as u32 - 1 }
    fn solve(&mut self, st: &[St], d: u8, b: i32, r: u8, mode: u8, tab: Option<Rc<Tab>>) -> Vec<(T, i32)> {
        let mut res: Vec<(T, i32)> = vec![]; if b < 4 || self.late() { return res } if !st.iter().any(|s| self.sharp[s.0].1) { return vec![(T::E, 4)] }
        let fin = tab.as_ref().map_or(false, |t| b <= 35 && b <= t.tmax) && self.ks.iter().all(|k| k.fr.is_empty()); if fin && mode == 1 { return res }
        let db = self.db; let cks: Vec<Ck> = st.iter().map(|s| self.mc[s.0].ck()).collect(); let (l0, l1) = (self.p.o.len(), self.p.bl.len()); let own = tab.is_none();
        macro_rules! undo { () => { for (i, s) in st.iter().enumerate() { self.mc[s.0].back(cks[i]) } } }
        // C: a function
        if b >= 8 && !fin { let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let hole = self.op(Op::Hole(r + 1)); let id = self.op(Op::Lam(d, hole)); if let Some(n) = self.expand(st, r, id) { let n: Vec<St> = n.iter().map(|x| x.0).collect(); for (x, c) in self.solve(&n, d + 1, b - 4, r + 1, 0, None) { res.push((T::L(d, Box::new(x)), c + 4)) } } undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1) }
        if mode == 2 { return res }
        let tab = match tab { Some(t) => t, None => { let mx = b.min((b - 15).max(18)); Rc::new(self.build(d, st.iter().map(|s| s.0).collect(), st.iter().map(|s| s.1).collect(), mx, 0)) } };
        let cks: Vec<Ck> = st.iter().map(|s| self.mc[s.0].ck()).collect(); macro_rules! undo { () => { for (i, s) in st.iter().enumerate() { self.mc[s.0].back(cks[i]) } } }
        let ix: Vec<usize> = st.iter().map(|s| tab.pos[s.0] as usize).collect(); let mut ord: Vec<usize> = (0..st.len()).collect(); ord.sort_by_key(|&i| !self.sharp[st[i].0].1); let tr: Vec<usize> = ix.iter().enumerate().filter(|(i, _)| self.sharp[st[*i].0].1).map(|(_, &x)| x).collect();
        let good: Vec<bool> = (0..tab.e.len()).map(|e| tr.iter().all(|&i| tab.val(e, i) != V::Err)).collect(); let gfun: Vec<bool> = (0..tab.e.len()).map(|e| good[e] && tr.iter().all(|&i| isfun(tab.val(e, i)))).collect();
        if mode == 0 {
            // A: known values
            for e in 0..tab.upto(b) { if !good[e] { continue } self.tests += 1; self.h[r as usize] = tab.e[e].id; let mut ok = true;
                for q in 0..ord.len() { let i = ord[q]; let (c, en, k) = st[i]; let v = tab.val(e, ix[i]); let ck = self.mc[c].ck(); let o = match v { V::Err => Out::Fail, V::Unk(_) => self.mc[c].run(&self.p, db, &self.h, r + 1, S::Ev(tab.e[e].id, en, k)), _ => self.mc[c].run(&self.p, db, &self.h, r + 1, S::Ret(v, k)) }; self.mc[c].back(ck); if !matches!(o, Out::Hole(..)) && matches!(o, Out::Done(V::U)) != self.sharp[c].1 { ok = false; if q > 0 { ord.swap(q, q / 2) } break } }
                if ok { res.push((get(&self.p, tab.e[e].id, &[]), tab.e[e].b)) } }
            if fin { return res }
            // B: applications
            let xm = tab.upto(b); let id = self.op(Op::Err);
            for f in 1..tab.upto(b - 8) { if !gfun[f] { continue } if self.late() { break } let lim = tab.upto(b - 4 - tab.e[f].b).min(xm); let skip = if tab.e[f].b + 8 <= tab.tmax { tab.upto(tab.tmax - 4 - tab.e[f].b) } else { 0 };
                for x in skip.max(1)..lim { if !good[x] { continue } self.tests += 1; self.p.o[id as usize] = Op::App(tab.e[f].id, tab.e[x].id); self.h[r as usize] = id; let mut ok = true;
                    for q in 0..ord.len() { let i = ord[q]; let (c, en, k) = st[i]; let (fv, xv) = (tab.val(f, ix[i]), tab.val(x, ix[i])); let m = &mut self.mc[c]; let ck = m.ck(); let o = if fv == V::Err || xv == V::Err { Out::Fail } else if matches!(fv, V::Unk(_)) || matches!(xv, V::Unk(_)) { m.run(&self.p, db, &self.h, r + 1, S::Ev(id, en, k)) } else { let k = m.frame(Fr::Fun(fv, k)); m.run(&self.p, db, &self.h, r + 1, S::Ret(xv, k)) }; m.back(ck); if !matches!(o, Out::Hole(..)) && matches!(o, Out::Done(V::U)) != self.sharp[c].1 { ok = false; if q > 0 { ord.swap(q, q / 2) } break } }
                    if ok { res.push((get(&self.p, id, &[]), 4 + tab.e[f].b + tab.e[x].b)); if res.len() > 400 { break } } } }
        }
        // D: case on a known value
        for s in 1..tab.upto(b - 10) { if !good[s] { continue } if self.late() { break } let sb = tab.e[s].b; let sid = tab.e[s].id;
            for nb in 1..=2u8 { let left = b - 5 - nb as i32 - sb; if left < 4 * nb as i32 { continue }
                let mut seen = [0usize; 2]; let mut args = false; let mut bad = false; for (q, &i) in ix.iter().enumerate() { match tab.val(s, i) { V::Unk(_) => { seen[0] += 1; seen[1] += 1; args = true } v => match self.mc[st[q].0].pick(db, v, nb) { None => if self.sharp[st[q].0].1 { bad = true; break }, Some((j, a, _, _)) => { seen[j] += 1; args |= a > 0 } } } }
                if bad || nb == 2 && (seen[0] == 0 || seen[1] == 0) || nb == 1 && !args && seen[0] == st.len() { continue } if mode == 1 && left < 12 { continue }
                let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let hole = self.op(Op::Hole(r + 1)); let bs = self.p.bl.len() as u32; self.p.bl.push(hole); if nb == 2 { let q = self.op(Op::Hole(HOLE_SIB)); self.p.bl.push(q) } let id = self.op(Op::Case(sid, bs, nb));
                if let Some(n) = self.expand(st, r, id) { let n0: Vec<St> = n.iter().filter(|x| x.1 == r + 1).map(|x| x.0).collect();
                    if nb == 1 { let sm = if mode == 1 && left <= tab.tmax { 1 } else { 0 }; for (x, c) in self.solve(&n0, d, left, r + 1, sm, Some(tab.clone())) { res.push((T::C(Box::new(get(&self.p, sid, &[])), vec![x]), c + 6 + sb)) } }
                    else { let mut s0 = self.solve(&n0, d, left - 4, r + 1, 0, Some(tab.clone())); s0.sort_by_key(|x| x.1); s0.truncate(12); if !s0.is_empty() { undo!(); let f0 = add(&mut self.p, &s0[0].0); let hole = self.op(Op::Hole(r + 1)); let bs = self.p.bl.len() as u32; self.p.bl.push(f0); self.p.bl.push(hole); let id = self.op(Op::Case(sid, bs, 2));
                        if let Some(n) = self.expand(st, r, id) { let n1: Vec<St> = n.iter().filter(|x| x.1 == r + 1).map(|x| x.0).collect(); let same = n1.iter().all(|x| tab.pos[x.0] != u32::MAX && tab.en[tab.pos[x.0] as usize] == x.1); let mut s1 = self.solve(&n1, d, left - s0[0].1, r + 1, 0, if same { Some(tab.clone()) } else { None }); s1.sort_by_key(|x| x.1); s1.truncate(12); for (x, c) in &s0 { for (y, e) in &s1 { if c + e <= left { res.push((T::C(Box::new(get(&self.p, sid, &[])), vec![x.clone(), y.clone()]), c + e + 7 + sb)) } } } } } } }
                undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1);
            } }
        // E: a known function on a new argument; F: a new function on a known argument; G: a new thing to case on, with small branches
        let nt = tab.upto(b - 16);
        for f in 1..nt { if !good[f] { continue } if self.late() { break } let fb = tab.e[f].b; let left = b - 4 - fb;
            if gfun[f] && left >= 12 { let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let hole = self.op(Op::Hole(r + 1)); let id = self.op(Op::App(tab.e[f].id, hole)); if let Some(n) = self.expand(st, r, id) { let n: Vec<St> = n.iter().map(|x| x.0).collect(); let sm = if left <= tab.tmax { 1 } else { 0 }; for (x, c) in self.solve(&n, d, left, r + 1, sm, Some(tab.clone())) { res.push((T::A(Box::new(get(&self.p, tab.e[f].id, &[])), Box::new(x)), c + 4 + fb)) } } undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1) }
            if fb >= 33 && left >= 32 || fb >= 23 && left >= 48 { let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let hole = self.op(Op::Hole(r + 1)); let id = self.op(Op::App(hole, tab.e[f].id)); if let Some(n) = self.expand(st, r, id) { let n: Vec<St> = n.iter().map(|x| x.0).collect(); for (x, c) in self.solve(&n, d, left, r + 1, 2, Some(tab.clone())) { res.push((T::A(Box::new(x), Box::new(get(&self.p, tab.e[f].id, &[]))), c + 4 + fb)) } } undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1) }
        }
        let small: Vec<usize> = (0..tab.upto((b - 18).min(15))).collect(); let mut brs: Vec<Vec<usize>> = small.iter().filter(|&&e| tab.e[e].fun).map(|&e| vec![e]).collect(); for &x in &small { for &y in &small { if x != y && tab.e[x].b <= 11 && tab.e[y].b <= 11 { brs.push(vec![x, y]) } } }
        for br in brs { if self.late() { break } let c0 = 5 + br.iter().map(|&e| 1 + tab.e[e].b).sum::<i32>(); let left = b - c0; if left < 12 { continue } let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let bs = self.p.bl.len() as u32; for &e in &br { self.p.bl.push(tab.e[e].id) } let hole = self.op(Op::Hole(r + 1)); let id = self.op(Op::Case(hole, bs, br.len() as u8));
            if let Some(n) = self.expand(st, r, id) { let n: Vec<St> = n.iter().map(|x| x.0).collect(); let sm = if left <= tab.tmax { 1 } else { 0 }; for (x, c) in self.solve(&n, d, left, r + 1, sm, Some(tab.clone())) { res.push((T::C(Box::new(x), br.iter().map(|&e| get(&self.p, tab.e[e].id, &[])).collect()), c + c0)) } } undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1) }
        if own { self.p.o.truncate(l0); self.p.bl.truncate(l1); for (i, s) in st.iter().enumerate() { let _ = i; let _ = s; } }
        res
    }
    /// first group with a wrong answer
    fn full(&mut self, t: &T, sharp_only: bool) -> Option<Result<usize, usize>> {
        let (a, b) = (self.p.o.len(), self.p.bl.len()); let id = add(&mut self.p, t); let mut r = None; let db = self.db;
        for (i, &(c, w)) in self.sharp.iter().enumerate() { let s = self.sm.start(id, c); if matches!(self.sm.run(&self.p, db, &[], 0, s), Out::Done(V::U)) != w { r = Some(Err(i)); break } }
        if r.is_none() && !sharp_only { for (i, g) in self.gs.iter().enumerate().take(self.lim) { let mut ok = true; for &c in &g.runs { let s = self.sm.start(id, c); if !matches!(self.sm.run(&self.p, db, &[], 0, s), Out::Done(V::U)) { ok = false; break } } if ok != g.want { r = Some(Ok(i)); break } } }
        self.p.o.truncate(a); self.p.bl.truncate(b); r
    }
    fn addcase(&mut self, g: usize) -> bool { let g = &self.gs[g]; if g.want { for &c in &g.runs { if !self.sharp.contains(&(c, true)) { self.sharp.push((c, true)); self.mc.push(Mc::new()) } } true } else if g.runs.len() == 1 { self.sharp.push((g.runs[0], false)); self.mc.push(Mc::new()); true } else { false } }
    fn price(&mut self, t: &T) -> (f64, u32, f64) { let (a, b) = (self.p.o.len(), self.p.bl.len()); let id = add(&mut self.p, t); let mut s = 0.; let mut n = 0.; let db = self.db; let nt = db.scored as f64; for i in 0..self.aw.len() { let c = self.aw[i]; let st = self.sm.start(id, c); if !matches!(self.sm.run(&self.p, db, &[], 0, st), Out::Done(V::U)) { s = 1e9 } s += self.sm.cost(); n += self.sm.steps as f64 + 3. } self.p.o.truncate(a); self.p.bl.truncate(b); let bt = bits(t, 24); let by = bt / 8 + 1; let by = by + if by < 24 { 1 } else if by < 256 { 2 } else { 3 }; (44. * by as f64 + s / nt, bt, n / nt) }
    /// refill one region; returns the better programs and whether the search was complete
    fn region(&mut self, prog: &T, path: &[usize], kept: &[Vec<usize>], b: i32, slack: i32, secs: f64) -> (Vec<(f64, u32, T)>, bool, i32) {
        let base = self.price(prog); let d0 = depth(prog, path); let ctx = put(prog, path, T::H(0)); self.d0 = d0; self.end = cpu() + secs; self.out = false; self.trunc = false; self.lost = 0; let mut good = vec![]; let mut nsol; let mut dead: HashSet<String> = HashSet::new();
        self.ks = kept.iter().map(|k| { let t = at(prog, k).clone(); let mut f = vec![]; free(&t, &mut vec![], &mut f); K { fr: f.into_iter().filter(|&s| s >= d0).collect(), t } }).collect();
        loop {
            self.p.o.clear(); self.p.bl.clear(); let root = add(&mut self.p, &ctx); let mut st = vec![]; for c in 0..self.sharp.len() { let s = self.mc[c].start(root, self.sharp[c].0); match self.mc[c].run(&self.p, self.db, &self.h, 0, s) { Out::Hole(0, e, k) => st.push((c, e, k)), _ => {} } }
            let sols = self.solve(&st, d0, b, 0, 0, None); nsol = sols.len() as i32; let mut dirty = false; let mut c: Vec<(f64, u32, T)> = vec![];
            for (s, _) in sols { let t = norm(&put(prog, path, s), &mut vec![]); let bt = bits(&t, 24); if bt as i32 > base.1 as i32 + slack || t == *prog { continue } let p = self.price(&t); if p.0 < base.0 - 0.3 || bt < base.1 { c.push((p.0, bt, t)) } }
            c.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap()); c.dedup_by(|a, b| a.2 == b.2); good.clear();
            for x in c.into_iter().take(3000) { let k = show(&x.2); if dead.contains(&k) { continue } match self.full(&x.2, false) { None => { good.push(x); if good.len() > 20 { break } } Some(Ok(g)) => { dead.insert(k); if self.addcase(g) { dirty = true } } Some(Err(_)) => { dead.insert(k); } } }
            if !dirty || self.out { break }
        }
        (good, !self.out && !self.trunc, nsol)
    }
    /// Program = [(\ old. [(\ new. body) changed definition]) old definition], every use calling `old`. Moves the uses over to `new` one at a time, outermost first,
    /// each time refilling the region round the use at least cost with the whole program's answers as the only test. Gives the program without `old`, or None.
    fn moved(&mut self, prog: &T, up: usize, lim: i32, orig: i32, wrap: i32, spare: i32, secs: f64) -> Option<T> {
        fn has(t: &T) -> bool { matches!(t, T::V(0)) || kids(t).iter().any(|k| has(k)) }
        fn walk(t: &T, on: Option<&[usize]>, at: &mut Vec<usize>, o: &mut Vec<(Vec<usize>, i32)>) { let end = matches!(on, Some([])); if end { return } if on.is_none() && (has(t) || bits(t, 0) > 23) { o.push((at.clone(), bits(t, 0) as i32)); return } for (i, k) in kids(t).iter().enumerate() { at.push(i); walk(k, match on { Some(r) if r[0] == i => Some(&r[1..]), _ => None }, at, o); at.pop(); } }
        let mut cur = prog.clone(); let mut first = true;
        loop {
            let mut ps = vec![]; paths(&cur, &mut vec![], &mut ps); let Some(u) = ps.iter().filter(|p| matches!(at(&cur, p), T::V(0))).min_by_key(|p| p.len()).cloned() else { break };
            let now = bits(&cur, 24) as i32 - wrap; if now > orig + spare { return None } let mut best: Option<(Vec<usize>, Vec<Vec<usize>>, i32)> = None; let mut q = u.clone();
            for _ in 0..up { q.pop(); if q.len() < 5 { break } let mut w = vec![]; walk(at(&cur, &q), Some(&u[q.len()..]), &mut vec![], &mut w); let only = bits(at(&cur, &q), 0) as i32 - w.iter().map(|x| x.1 - 4).sum::<i32>(); if only > lim { break } best = Some((q.clone(), w.into_iter().map(|x| { let mut f = q.clone(); f.extend(x.0); f }).collect(), only)) }
            let (q, kept, only) = best?; let b = only + (orig - now + spare).min(24); let v = self.sols(&cur, &q, &kept, b, secs); if v.is_empty() { return None } let lo = v[0].1; let mut c: Vec<(f64, T)> = vec![]; for (t, z) in v.into_iter().filter(|x| x.1 <= lo + 8).take(24) { let _ = z; if ps.iter().filter(|p| matches!(at(&cur, p), T::V(0))).count() <= { let mut pt = vec![]; paths(&t, &mut vec![], &mut pt); pt.iter().filter(|p| matches!(at(&t, p), T::V(0))).count() } { continue } let p = self.price(&t).0; c.push((p, t)) }
            c.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap()); cur = c.into_iter().next()?.1; first = false;
        }
        let _ = first;
        if let T::A(f, _) = &cur { if let T::L(_, b) = &**f { return Some(norm(b, &mut vec![])) } } None
    }
    /// several small holes at once: each is filled from the atoms in scope, in the order in which a transaction that must pass reaches them
    fn holes(&mut self, skel: &T, opts: &[(i32, T)], lim: i32, out: &mut Vec<T>) {
        let mut ps = vec![]; paths(skel, &mut vec![], &mut ps); let mut hs: Vec<(u8, u8)> = vec![]; for p in &ps { if let T::H(j) = at(skel, p) { hs.push((*j, depth(skel, p))) } } let base = bits(skel, 24) as i32; if base + 4 * hs.len() as i32 > lim { return }
        self.p.o.clear(); self.p.bl.clear(); let root = add(&mut self.p, skel); let lim = lim + 7; let ids: Vec<(i32, u32, i32)> = opts.iter().map(|(b, t)| (*b, add(&mut self.p, t), { let mut f = vec![]; free(t, &mut vec![], &mut f); f.iter().map(|&x| x as i32).max().unwrap_or(-1) })).collect(); for h in self.h.iter_mut() { *h = u32::MAX }
        let mut st = vec![]; for c in 0..self.sharp.len() { let s = self.mc[c].start(root, self.sharp[c].0); match self.mc[c].run(&self.p, self.db, &self.h, 60, s) { Out::Hole(j, e, k) => st.push((c, j, e, k)), x => if matches!(x, Out::Done(V::U)) != self.sharp[c].1 { return } } }
        let mut got = vec![]; self.dfs(&st, &hs, &ids, base, lim, hs.len() as i32, &mut got); for g in got { let mut t = skel.clone(); for p in &ps { if let T::H(j) = at(skel, p) { if let Some(x) = g.iter().find(|x: &&(u8, usize)| x.0 == *j) { t = put(&t, p, opts[x.1].1.clone()) } else { t = put(&t, p, T::E) } } } out.push(norm(&t, &mut vec![])) }
        for h in self.h.iter_mut() { *h = 0 }
    }
    fn dfs(&mut self, st: &[(usize, u8, u32, u32)], hs: &[(u8, u8)], ids: &[(i32, u32, i32)], cost: i32, lim: i32, left: i32, got: &mut Vec<Vec<(u8, usize)>>) {
        if st.is_empty() { got.push((0..60u8).filter_map(|j| { let v = self.h[j as usize]; if v == u32::MAX { None } else { ids.iter().position(|x| x.1 == v).map(|i| (j, i)) } }).collect()); return }
        let j = st.iter().find(|s| self.sharp[s.0].1).unwrap_or(&st[0]).1; let d = hs.iter().find(|h| h.0 == j).unwrap().1 as i32; let mut here: Vec<_> = st.iter().filter(|s| s.1 == j).copied().collect(); here.sort_by_key(|s| !self.sharp[s.0].1); let rest: Vec<_> = st.iter().filter(|s| s.1 != j).copied().collect(); let cks: Vec<Ck> = here.iter().map(|s| self.mc[s.0].ck()).collect();
        for &(b, id, v) in ids { if cost + b + 4 * (left - 1) > lim { continue } if v >= d { continue } self.h[j as usize] = id; self.tests += 1; let mut n = rest.clone(); let mut ok = true; let mut upto = 0;
            for (q, &(c, _, e, k)) in here.iter().enumerate() { upto = q + 1; match self.mc[c].run(&self.p, self.db, &self.h, 60, S::Ev(id, e, k)) { Out::Hole(j, e, k) => n.push((c, j, e, k)), x => if matches!(x, Out::Done(V::U)) != self.sharp[c].1 { ok = false; break } } }
            if ok { self.dfs(&n, hs, ids, cost + b, lim, left - 1, got) } for q in 0..upto { self.mc[here[q].0].back(cks[q]) } if got.len() > 500 { break } }
        self.h[j as usize] = u32::MAX;
    }
    fn sols(&mut self, prog: &T, path: &[usize], kept: &[Vec<usize>], b: i32, secs: f64) -> Vec<(T, i32)> {
        let d0 = depth(prog, path); let ctx = put(prog, path, T::H(0)); self.d0 = d0; self.end = cpu() + secs; self.out = false; self.trunc = false;
        self.ks = kept.iter().map(|k| { let t = at(prog, k).clone(); let mut f = vec![]; free(&t, &mut vec![], &mut f); K { fr: f.into_iter().filter(|&s| s >= d0).collect(), t } }).collect();
        self.p.o.clear(); self.p.bl.clear(); let root = add(&mut self.p, &ctx); let mut st = vec![]; for c in 0..self.sharp.len() { let s = self.mc[c].start(root, self.sharp[c].0); if let Out::Hole(0, e, k) = self.mc[c].run(&self.p, self.db, &self.h, 0, s) { st.push((c, e, k)) } }
        if !st.iter().any(|s| self.sharp[s.0].1) { return vec![] } let mut v: Vec<(T, i32)> = self.solve(&st, d0, b, 0, 0, None).into_iter().map(|(s, c)| (norm(&put(prog, path, s), &mut vec![]), c)).collect(); v.sort_by_key(|x| x.1); v
    }
}
thread_local! { static CKS: std::cell::UnsafeCell<Vec<Ck>> = const { std::cell::UnsafeCell::new(vec![]) }; }
fn mutants(t: &T) -> Vec<T> { mutants_at(t, 0, false) }
fn mutants_at(t: &T, dd: u8, more: bool) -> Vec<T> {
    let mut ps = vec![]; paths(t, &mut vec![], &mut ps); let mut o = vec![]; for p in ps { let s = at(t, &p); let d = dd + depth(t, &p); let mut c = vec![T::E, T::U, T::Bo(false), T::Bo(true), T::I(0), T::B(0), T::B(1), T::L(W, Box::new(T::U)), T::L(W, Box::new(T::L(W, Box::new(T::U))))]; c.extend(kids(s).into_iter().cloned()); for v in 0..d { c.push(T::V(v)); c.push(T::L(W, Box::new(T::V(v)))) } if let T::C(x, b) = s { if b.len() == 2 { c.push(T::C(x.clone(), vec![b[0].clone()])); c.push(T::C(x.clone(), vec![b[1].clone(), b[0].clone()])) } } if let T::A(f, x) = s { c.push(T::A(x.clone(), f.clone())) } if more { for b in 2..12 { c.push(T::B(b)) } for v in 0..d { c.push(T::A(Box::new(s.clone()), Box::new(T::V(v)))); c.push(T::A(Box::new(T::V(v)), Box::new(s.clone()))) } for b in [0u8, 1, 4, 5, 6, 7] { c.push(T::A(Box::new(T::B(b)), Box::new(s.clone()))) } c.push(T::L(W, Box::new(s.clone()))); if let T::L(x, b) = s { if let T::L(y, e) = &**b { c.push(T::L(*y, Box::new(T::L(*x, e.clone())))); } } if let T::C(x, b) = s { if b.len() == 2 { c.push(T::C(x.clone(), vec![b[0].clone(), T::U])); c.push(T::C(x.clone(), vec![T::E, b[1].clone()])) } else if b.len() == 1 { c.push(T::C(x.clone(), vec![b[0].clone(), T::U])); c.push(T::C(x.clone(), vec![b[0].clone(), T::Bo(false)])) } } } for x in c { if x != *s { o.push(put(t, &p, x)) } } } o
}
fn main() {
    let a: Vec<String> = std::env::args().collect(); let mut db = Db::default(); let mut gs = db.load(&a[1]);
    let ns = db.scored; let aw: Vec<u32> = gs[..ns].iter().flat_map(|g| g.runs.iter().copied()).collect(); assert!(gs[..ns].iter().all(|g| g.want)); db.hashes();
    { let hx = |x: &str| (0..x.len() / 2).map(|i| u8::from_str_radix(&x[2 * i..2 * i + 2], 16).unwrap()).collect::<Vec<u8>>(); let src = std::fs::read_to_string(&a[2]).unwrap() + " " + &a.iter().position(|x| x == "--consts").map(|i| a[i + 1].clone()).unwrap_or_default(); let mut w = src.split_whitespace(); let mut o = vec![];
      while let Some(k) = w.next() { let (s, n, v) = match k { "kn" => ("kn x".to_string(), None, V::L(0, 0)), "ky" => { let x = w.next().unwrap(); let y = hx(&x[1..]); (format!("ky {x}"), Some(y.len() as u32), V::By(db.bytes(y))) } "kd" => { let x = w.next().unwrap(); let y = hx(x); let mut p = 0; let i = db.cbor(&y, &mut p); (format!("kd {x}"), Some(y.len() as u32), V::D(i)) } _ => continue }; if !o.iter().any(|z: &(String, Option<u32>, V)| z.0 == s) { o.push((s, n, v)) } } *KT.write().unwrap() = o; let n = db.by.len(); db.sha.resize(n, u32::MAX); }
    let mut z = 12345u64; for i in (1..gs.len()).rev() { z = mix(z, i as u64); gs.swap(i, (z % (i as u64 + 1)) as usize) } let db: &'static Db = Box::leak(Box::new(db));
    let prog = read(&std::fs::read_to_string(&a[2]).unwrap()); let get = |k: &str, d: f64| a.iter().position(|x| x == k).map(|i| a[i + 1].parse().unwrap()).unwrap_or(d);
    let mut cx = Cx { p: P::default(), db, gs, sharp: vec![], mc: vec![], sm: Mc::new(), h: [0; 64], d0: 0, ks: vec![], end: 0., out: false, trunc: false, lost: 0, tests: 0, tabs: 0, cap: get("--cap", 30000.) as usize, lx: get("--lx", 31.) as i32, nk: 0, memo: 0, aw, lim: 25000, hide: 0, blt: vec![0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 21], ints: vec![] }; let _ = (cx.nk, cx.memo);
    if a.iter().any(|x| x == "--more") { cx.blt.extend([14, 15, 16, 17, 18, 19]) } if a.iter().any(|x| x == "--wide") { for b in 0..BN.len() as u8 { if ![23u8, 29].contains(&b) && !cx.blt.contains(&b) { cx.blt.push(b) } } } if let Some(i) = a.iter().position(|x| x == "--with") { for w in a[i + 1].split(',') { let b = BN.iter().position(|b| *b == w).unwrap_or_else(|| panic!("no builtin {w}")) as u8; if !cx.blt.contains(&b) { cx.blt.push(b) } } }
    { let mut ps = vec![]; paths(&prog, &mut vec![], &mut ps); for p in &ps { match at(&prog, p) { T::B(b) => if !cx.blt.contains(b) { cx.blt.push(*b) }, T::I(i) => if !cx.ints.contains(i) { cx.ints.push(*i) }, _ => {} } } cx.ints.retain(|i| ![0, 1, 2, 3, 6, 7, 8, 9].contains(i)); }
    if a.iter().any(|x| x == "--verdicts") { cx.lim = usize::MAX; let mut ord: Vec<usize> = (0..cx.gs.len()).collect(); ord.sort_by_key(|&g| cx.gs[g].runs[0]); for line in std::fs::read_to_string(&a[2]).unwrap().lines() { let t = read(line); cx.p.o.clear(); cx.p.bl.clear(); let id = add(&mut cx.p, &t); let mut o = String::new(); for &g in &ord { for r in 0..cx.gs[g].runs.len() { let c = cx.gs[g].runs[r]; let s = cx.sm.start(id, c); let y = matches!(cx.sm.run(&cx.p, db, &[], 0, s), Out::Done(V::U)); o += &format!("{c}:{} ", y as u8) } } println!("{o}") } return }
    // --rank [N]: one line a program, "LINE PRICE BITS ok|wrong|dear". Tests the cheapest first, and stops at N right ones: the rest are only priced ("dear")
    if let Some(i) = a.iter().position(|x| x == "--rank") {
        cx.lim = usize::MAX; let most: usize = a.get(i + 1).and_then(|x| x.parse().ok()).unwrap_or(usize::MAX);
        let ts: Vec<_> = std::fs::read_to_string(&a[2]).unwrap().lines().map(|l| read(l)).collect();
        let mut ps: Vec<_> = ts.iter().enumerate().map(|(n, t)| (cx.price(t), n)).collect(); ps.sort_by(|x, y| x.0.0.partial_cmp(&y.0.0).unwrap()); let mut good = 0;
        for (pr, n) in ps { let w = if pr.0 > 1e7 { "wrong" } else if good >= most { "dear" } else if cx.full(&ts[n], false).is_some() { "wrong" } else { good += 1; "ok" }; println!("{n} {:.1} {} {w}", pr.0, pr.1) }
        return
    }
    // --cover: for a file of wrong programs, the transactions that catch them all, one number a line ("-" for a program nothing catches)
    if a.iter().any(|x| x == "--cover") {
        cx.lim = usize::MAX; let mut seen = HashSet::new();
        for (n, l) in std::fs::read_to_string(&a[2]).unwrap().lines().enumerate() { match cx.full(&read(l), false) { None => println!("- {n}"), Some(Err(_)) => {} Some(Ok(g)) => { cx.addcase(g); if seen.insert(g) { println!("{g}") } } } }
        return
    }
    if a.iter().any(|x| x == "--check") { cx.lim = usize::MAX; let gn = cx.gs.len(); let na = cx.gs.iter().filter(|g| g.want).count(); for (ln, line) in std::fs::read_to_string(&a[2]).unwrap().lines().enumerate() { let t = read(line); let t1 = Instant::now(); let pr = cx.price(&t); cx.p.o.clear(); cx.p.bl.clear(); let id = add(&mut cx.p, &t); let (mut lets, mut refuses) = (0, 0); let mut first = String::new(); for g in 0..gn { let mut ok = true; for r in 0..cx.gs[g].runs.len() { let c = cx.gs[g].runs[r]; let s = cx.sm.start(id, c); if !matches!(cx.sm.run(&cx.p, db, &[], 0, s), Out::Done(V::U)) { ok = false; break } } if ok != cx.gs[g].want { if ok { lets += 1 } else { refuses += 1 } if first.is_empty() { let c = cx.gs[g].runs[0]; let n = db.n[c as usize]; let rd = db.n[db.kids[n.st as usize + 1] as usize]; first = format!(" first: group {g}, redeemer kind {} tag {} with {} fields", rd.k as char, rd.v, rd.len) } } } println!("program {ln}: approx {:.1} bits {} steps {:.1} | {} of {gn} wrong ({na} allowed): lets out {lets}, refuses {refuses}{first} [{:.1}s]", pr.0, pr.1, pr.2, lets + refuses, t1.elapsed().as_secs_f64()) } return }
    let t0 = Instant::now(); let mut first = cx.aw.clone(); first.sort(); first.dedup(); first.truncate(6); for c in first { cx.sharp.push((c, true)); cx.mc.push(Mc::new()) }
    cx.lim = usize::MAX; let fix = a.iter().any(|x| x == "--fix"); let bad = if fix { None } else { cx.full(&prog, false) }; let pr = cx.price(&prog); println!("base price {:.1} bits {} steps {:.1} wrong {:?} in {:?}", pr.0, pr.1, pr.2, bad, t0.elapsed()); if bad.is_some() { return }
    let cf = match a.iter().position(|x| x == "--sharp") { Some(i) => a[i + 1].clone(), None => format!("{}.{}.sharp", a[1], a[2].replace('/', "_")) }; if let Ok(s) = std::fs::read_to_string(&cf) { cx.sharp.clear(); cx.mc.clear(); for l in s.lines() { let (c, w) = l.split_once(' ').unwrap(); cx.sharp.push((c.parse().unwrap(), w == "1")); cx.mc.push(Mc::new()) } }
    let ms = if std::path::Path::new(&cf).exists() { vec![] } else { mutants(&prog) }; cx.lim = 25000; let mut alive = 0; let mut cheap = vec![]; let nm = ms.len(); for m in ms { if t0.elapsed().as_secs() > 400 { break } match cx.full(&m, false) { None => { alive += 1; let p = cx.price(&m); if p.0 < pr.0 { cheap.push((p, m)) } } Some(Ok(g)) => { cx.addcase(g); } _ => {} } }
    println!("{nm} mutants, {alive} exact, {} cheaper; {} sharp cases ({} allowed) in {:?}", cheap.len(), cx.sharp.len(), cx.sharp.iter().filter(|c| c.1).count(), t0.elapsed()); for (p, m) in cheap { println!("CHEAPER MUTANT {:.1} {} {}", p.0, p.1, show(&m)) }
    let _ = std::fs::write(&cf, cx.sharp.iter().map(|c| format!("{} {}\n", c.0, c.1 as u8)).collect::<String>()); cx.lim = usize::MAX;
    if fix { let lim = get("--lim", 1483.) as i32; let below = get("--below", 11123.); let climb = get("--climb", 1.) as usize; let nl = get("--leaves", 2.) as usize; let stop = get("--total", 800.); let edits = get("--edits", 1.) as usize; let from = get("--skip", 0.) as usize; let every = get("--every", 1.) as usize;
        for _ in 0..40 { match cx.full(&prog, false) { Some(Ok(g)) => { let r = &cx.gs[g]; println!("wrong on a case: want {}", r.want); let n = cx.sharp.len(); if !cx.addcase(g) { break } if n == cx.sharp.len() { break } } _ => break } }
        let mut wrong = 0; { let id = { cx.p.o.clear(); cx.p.bl.clear(); add(&mut cx.p, &prog) }; let gn = cx.gs.len(); let mut kinds: HashSet<u64> = HashSet::new(); for g in 0..gn { let mut ok = true; for r in 0..cx.gs[g].runs.len() { let c = cx.gs[g].runs[r]; let s = cx.sm.start(id, c); if !matches!(cx.sm.run(&cx.p, db, &[], 0, s), Out::Done(V::U)) { ok = false; break } } if ok != cx.gs[g].want { wrong += 1; let c = cx.gs[g].runs[0]; let n = db.n[c as usize]; let rd = db.n[db.kids[n.st as usize + 1] as usize]; let mut h = mix(rd.v as u64, rd.len as u64); for i in 0..rd.len.min(4) { let x = db.n[db.kids[(rd.st + i) as usize] as usize]; h = mix(h, mix(x.k as u64, x.v as u64 % 3)) } if kinds.insert(h) && kinds.len() <= 12 { cx.addcase(g); } } } println!("the seed is wrong on {wrong} groups of {} kinds; {} sharp cases", kinds.len(), cx.sharp.len()); }
        let mut ps = vec![]; paths(&prog, &mut vec![], &mut ps); let red = a.iter().position(|x| x == "--red").map(|i| a[i + 1].parse::<u8>().unwrap()).unwrap_or(5); let mut rp = ps.iter().find(|p| *at(&prog, p) == T::A(Box::new(T::B(4)), Box::new(T::V(red)))).unwrap().clone(); for _ in 0..climb { rp.pop(); } let reg = at(&prog, &rp).clone(); let dr = depth(&prog, &rp); println!("region: {}", show(&reg));
        let mut opts: Vec<(i32, T)> = vec![(4, T::E), (10, T::U), (11, T::Bo(false)), (11, T::Bo(true)), (18, T::I(0)), (18, T::I(1)), (14, T::L(W, Box::new(T::U))), (18, T::L(W, Box::new(T::L(W, Box::new(T::U)))))]; for b in (0..12u8).chain([21]) { opts.push((11 + 4 * FO[b as usize] as i32, T::B(b))) } for v in 0..60 { opts.push((12, T::V(v))); opts.push((16, T::L(W, Box::new(T::V(v))))) }
        opts.push((19, T::L(W, Box::new(T::B(0))))); opts.push((23, T::L(W, Box::new(T::L(W, Box::new(T::B(0))))))); for v in 20..36 { opts.push((27, T::A(Box::new(T::B(4)), Box::new(T::V(v))))); for w in 20..36 { opts.push((28, T::A(Box::new(T::V(v)), Box::new(T::V(w))))) } }
        fn bx(t: &T) -> Box<T> { Box::new(t.clone()) }
        let edit = |t: &T, h: u8| -> Vec<T> { let mut ps = vec![]; paths(t, &mut vec![], &mut ps); let mut o = vec![]; for p in &ps { let s = at(t, p); let mut c: Vec<T> = vec![T::L(W, bx(s)), T::H(h), T::A(bx(s), bx(&T::H(h))), T::A(bx(&T::H(h)), bx(s)), T::C(bx(s), vec![T::H(h)]), T::C(bx(s), vec![T::H(h), T::H(h + 1)]), T::C(bx(&T::H(h)), vec![s.clone()]), T::C(bx(&T::H(h)), vec![s.clone(), T::H(h + 1)]), T::C(bx(&T::H(h)), vec![T::H(h + 1), s.clone()])];
            match s { T::C(x, b) => { let mut e = b.clone(); e.push(T::H(h)); c.push(T::C(x.clone(), e)); let mut e = b.clone(); e.insert(0, T::H(h)); c.push(T::C(x.clone(), e)); c.push((**x).clone()); if b.len() == 2 { c.push(T::C(x.clone(), vec![b[1].clone(), b[0].clone()])); c.push(T::C(x.clone(), vec![b[0].clone()])); c.push(b[0].clone()); c.push(b[1].clone()) } } T::A(f, x) => { c.push((**f).clone()); c.push((**x).clone()); c.push(T::A(x.clone(), f.clone())) } _ => {} } for x in c { o.push(put(t, p, x)) } } o };
        let mut sk: Vec<T> = vec![reg.clone()]; let mut all = vec![reg.clone()]; for e in 0..edits { let mut n = vec![]; for t in &sk { n.extend(edit(t, 40 + 2 * e as u8)) } all.extend(n.iter().cloned()); sk = n } let mut keys = HashSet::new(); let rb = bits(&reg, 0) as i32; all.retain(|t| bits(t, 0) as i32 <= rb + 14 + 40 && keys.insert(show(t))); if edits > 1 { all.sort_by_key(|t| bits(t, 0)) } println!("{} skeletons, limit {lim} bits", all.len()); let mut seen = HashSet::new(); let mut cost: Vec<(f64, u32, String)> = vec![]; let mut subs = 0u64;
        for (si, sk) in all.iter().enumerate() { if si < from || si % every != 0 && si > 0 { continue } if t0.elapsed().as_secs_f64() > stop { println!("stopped before skeleton {si}"); break }
            let whole = put(&prog, &rp, sk.clone()); let mut lp = vec![]; paths(sk, &mut vec![], &mut lp); lp.retain(|p| matches!(at(sk, p), T::V(_) | T::B(_) | T::E | T::U | T::Bo(_) | T::I(_))); let mut sets: Vec<Vec<usize>> = vec![vec![]]; let mut last = sets.clone(); let nk = if si == 0 { nl + 1 } else { nl }; for _ in 0..nk { let mut n = vec![]; for s in &last { for i in s.last().map_or(0, |x| x + 1)..lp.len() { let mut z = s.clone(); z.push(i); n.push(z) } } sets.extend(n.iter().cloned()); last = n }
            for z in sets { let mut t = whole.clone(); for (h, &i) in z.iter().enumerate() { let mut f = rp.clone(); f.extend(&lp[i]); t = put(&t, &f, T::H(h as u8)) } let _ = dr; subs += 1; let mut out = vec![]; cx.holes(&t, &opts, lim, &mut out); for t in out { let k = show(&t); if !seen.insert(k.clone()) { continue } let p = cx.price(&t); if p.0 > below + 60. { continue } match cx.full(&t, false) { None => { if p.0 < below { println!("FOUND {:.1} {} skeleton {si} {}", p.0, p.1, k); let _ = std::fs::write(format!("found/{:.0}-{}-f{si}.src", p.0, p.1), k.clone() + "\n"); } cost.push((p.0, p.1, k)) } Some(Ok(g)) => { cx.addcase(g); } _ => {} } } if subs % 64 == 0 && t0.elapsed().as_secs_f64() > stop { break } } }
        cost.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap()); for c in cost.iter().take(12) { println!("exact {:.1} {} {}", c.0, c.1, c.2) } println!("{subs} hole sets, {} fillings, {} passed the sharp cases, {} exact, {} sharp cases, cpu {:.0}s {:?}", cx.tests, seen.len(), cost.len(), cx.sharp.len(), cpu(), t0.elapsed()); return }
    if let Some(i) = a.iter().position(|x| x == "--multi") { let h: u8 = a[i + 1].parse().unwrap(); let up = get("--up", 1.) as usize; let secs = get("--secs", 1.); let stop = get("--total", 800.); let lim = get("--region", 60.) as i32; let from = get("--skip", 0.) as usize; let mut ps = vec![]; paths(&prog, &mut vec![], &mut ps);
        let dp = ps.iter().find(|p| matches!(at(&prog, p), T::A(f, _) if matches!(&**f, T::L(s, _) if *s == h))).unwrap().clone(); let mut def = dp.clone(); def.push(1); let mut body = dp.clone(); body.push(0);
        cx.hide = 1; let d0 = at(&prog, &def).clone(); let dd = depth(&prog, &def); let mut vs = vec![d0.clone()]; vs.extend(mutants_at(&d0, dd, true)); if a.iter().any(|x| x == "--twice") { let mut w = vec![]; for v in &vs[1..] { if bits(v, 0) <= bits(&d0, 0) + 4 { w.extend(mutants_at(v, dd, false)) } } vs = w } let mut keys = HashSet::new(); vs.retain(|v| keys.insert(show(v))); let spare = get("--spare", 12.) as i32; vs.retain(|v| bits(v, 0) <= bits(&d0, 0) + 24); println!("{} definitions", vs.len()); let orig = bits(&prog, 24) as i32; let mut done = 0; let mut alive = 0; let mut seen = HashSet::new(); let mut cost: Vec<(f64, u32, String)> = vec![];
        // the use of h in the body renamed to the outer binder 99
        fn re(t: &T, h: u8) -> T { match t { T::V(s) if *s == h => T::V(99), T::V(_) => t.clone(), _ => { let mut u = t.clone(); for i in 0..kids(t).len() { let k = kids(t)[i].clone(); *kid_mut(&mut u, i) = re(&k, h) } u } } }
        let T::L(_, inner) = at(&prog, &body).clone() else { panic!() }; let outer = re(&inner, h);
        for (vi, v) in vs.iter().enumerate() { if vi < from { continue } if t0.elapsed().as_secs_f64() > stop { println!("stopped before definition {vi}"); break }
            let mut shell = prog.clone(); shell = put(&shell, &body, T::L(h, Box::new(outer.clone()))); shell = put(&shell, &def, v.clone()); let two = norm(&T::A(Box::new(T::L(99, Box::new(shell))), Box::new(d0.clone())), &mut vec![]); let wrap = 8 + bits(&d0, 0) as i32; done += 1;
            for _ in 0..3 { let Some(t) = cx.moved(&two, up, lim, orig, wrap, spare, secs) else { break }; let p = cx.price(&t); alive += 1; if t == prog { println!("  (the original comes back, definition {vi})"); break } if !seen.insert(show(&t)) { break } if p.0 > pr.0 + 100. { break } match cx.full(&t, false) { None => { if p.0 < pr.0 - 0.3 || (p.1 as i32) < orig { println!("FOUND {:.1} {} {}", p.0, p.1, show(&t)); let _ = std::fs::write(format!("found/{:.0}-{}-m{h}-{vi}.src", p.0, p.1), show(&t) + "\n"); } cost.push((p.0, p.1, show(&t))); break } Some(Ok(g)) => { if !cx.addcase(g) { break } } _ => { break } } } }
        cost.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap()); for c in cost.iter().take(12) { println!("exact {:.1} {} {}", c.0, c.1, c.2) }
        println!("{done} definitions tried, {alive} led to programs passing the sharp cases, cpu {:.0}s, {:?}", cpu(), t0.elapsed()); return }
    let mut ps = vec![]; paths(&prog, &mut vec![], &mut ps); let sz = |p: &Vec<usize>| bits(at(&prog, p), 0) as i32; let (lo, hi) = (get("--lo", 12.) as i32, get("--hi", 60.) as i32); let nk = get("--kept", 0.) as usize; let secs = get("--secs", 20.); let slack = get("--slack", 0.) as i32; let stop = get("--total", 800.); let step = get("--step", 100.) as i32;
    let mut jobs: Vec<(i32, Vec<usize>, Vec<Vec<usize>>)> = vec![]; for p in &ps { let s = sz(p); let subs: Vec<&Vec<usize>> = ps.iter().filter(|q| q.len() > p.len() && q.starts_with(p) && sz(q) >= 16).collect();
        if nk == 0 { if s >= lo && s <= hi { jobs.push((s, p.clone(), vec![])) } } else if nk == 1 { for q in subs { let l = s - sz(q); if l >= lo && l <= hi { jobs.push((l + 4, p.clone(), vec![q.clone()])) } } } else { for (i, q) in subs.iter().enumerate() { for w in &subs[i + 1..] { if w.starts_with(q) || q.starts_with(w) { continue } let l = s - sz(q) - sz(w); if l >= lo && l <= hi { jobs.push((l + 8, p.clone(), vec![(*q).clone(), (*w).clone()])) } } } } }
    if let Some(i) = a.iter().position(|x| x == "--node") { let nd: Vec<usize> = a[i + 1].split(',').filter(|x| !x.is_empty()).map(|x| x.parse().unwrap()).collect(); jobs.retain(|(_, p, k)| nd.starts_with(p) && !k.iter().any(|q| nd.starts_with(q))); }
    jobs.sort(); let skip = get("--skip", 0.) as usize; println!("{} regions", jobs.len()); let only = get("--only", -1.); let mut n = 0; let mut full = 0;
    for (ji, (l, p, k)) in jobs.iter().enumerate() { if ji < skip || only >= 0. && only as usize != ji { continue } if t0.elapsed().as_secs_f64() > stop { println!("stopped before region {ji}"); break }
        let mut b = if step >= 100 { *l + slack } else { (*l - 3 * step).max(20) }; let mut done = 0; let t1 = cpu(); let mut best = vec![]; let mut ns; cx.tests = 0; cx.tabs = 0; loop { let left = secs - (cpu() - t1); if left <= 0. { ns = -1; break } let (g, c, s) = cx.region(&prog, p, k, b, slack, left); ns = s; if c { done = b } if !g.is_empty() { best = g; break } if !c || b >= *l + slack { break } b = (b + step).min(*l + slack) }
        n += 1; full += (done >= *l + slack) as usize; let txt = |t: &T| { let s = show(t); if s.len() > 150 { format!("{}..", &s[..150]) } else { s } };
        println!("#{ji} region {l} bits, searched to {done}{} {:.1}s tests {} tabs {} sols {ns} sharp {} | {} | keep {}", if done >= *l + slack { " COMPLETE" } else { "" }, (cpu() - t1), cx.tests, cx.tabs, cx.sharp.len(), txt(at(&prog, p)), k.iter().map(|q| txt(at(&prog, q))).collect::<Vec<_>>().join(" ~ "));
        for (pr, bt, t) in best.iter().take(4) { println!("  FOUND {:.1} {} bits: {}", pr, bt, show(t)); let _ = std::fs::write(format!("found/{:.0}-{}-{}.src", pr, bt, ji), show(t) + "\n"); }
    }
    println!("{n} regions tried, {full} complete, {:?}", t0.elapsed());
}
