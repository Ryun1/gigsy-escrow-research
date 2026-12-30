// Bottom-up synthesis of UPLC sub-terms by cost, with observational equivalence on examples.
// synth JOBFILE MAXCOST [lov] [secs] : terms are open terms over the job's variables.
// Grammar: vars, builtins (with forces), constants, error, application, let, case with 0-2 lambdas per branch.
use std::collections::HashMap;
use std::hash::{BuildHasherDefault, Hasher};
use std::time::Instant;
#[derive(Default, Clone, Copy)]
struct FxH(u64);
impl Hasher for FxH {
    fn finish(&self) -> u64 { self.0 ^ (self.0 >> 29) }
    fn write(&mut self, b: &[u8]) { for x in b { self.write_u64(*x as u64) } }
    fn write_u32(&mut self, x: u32) { self.write_u64(x as u64) }
    fn write_u8(&mut self, x: u8) { self.write_u64(x as u64) }
    fn write_usize(&mut self, x: usize) { self.write_u64(x as u64) }
    fn write_u64(&mut self, x: u64) { self.0 = (self.0.rotate_left(5) ^ x).wrapping_mul(0x517cc1b727220a95) }
}
type HM<K, V> = HashMap<K, V, BuildHasherDefault<FxH>>;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
enum V {
    X, F, DC(u32, Vec<u32>), DL(Vec<u32>), DM(Vec<(u32, u32)>), DI(i64), DB(Vec<u8>),
    Int(i64), Bool(bool), Unit, Bytes(Vec<u8>), Pair(u32, u32), List(Vec<u32>), Value(Vec<(u32, u32, i64)>), Pap(u8, Vec<u32>),
}
const X: u32 = 0; const F: u32 = 1;
// name, bits, forces, arity
const BI: &[(&str, u32, u32, usize)] = &[
    ("headList", 15, 1, 1), ("tailList", 15, 1, 1), ("dropList", 15, 1, 2), ("unConstrData", 11, 0, 1), ("unListData", 11, 0, 1),
    ("unIData", 11, 0, 1), ("unBData", 11, 0, 1), ("unMapData", 11, 0, 1), ("equalsData", 11, 0, 2), ("listData", 11, 0, 1),
    ("constrData", 11, 0, 2), ("mkCons", 15, 1, 2), ("fstPair", 19, 2, 1), ("sndPair", 19, 2, 1), ("nullList", 15, 1, 1),
    ("unValueData", 11, 0, 1), ("lessThanEqualsInteger", 11, 0, 2), ("lessThanInteger", 11, 0, 2), ("equalsInteger", 11, 0, 2),
    ("equalsByteString", 11, 0, 2), ("chooseUnit", 15, 1, 2), ("ifThenElse", 15, 1, 3), ("lookupCoin", 11, 0, 3), ("iData", 11, 0, 1),
    ("bData", 11, 0, 1), ("subtractInteger", 11, 0, 2), ("valueContains", 11, 0, 2), ("chooseList", 19, 2, 3),
    ("mapData", 11, 0, 1), ("mkNilPairData", 11, 0, 1), ("mkNilData", 11, 0, 1), ("mkPairData", 11, 0, 2), ("unionValue", 11, 0, 2), ("insertCoin", 11, 0, 4), ("scaleValue", 11, 0, 2), ("valueData", 11, 0, 1),
    ("f0", 12, 0, 1), ("f1", 12, 0, 1), ("lov", 12, 0, 1), ("need", 12, 0, 9), ("need2", 12, 0, 9), ("rec", 12, 0, 5), ("tab", 12, 0, 3), ("srch", 12, 0, 7)];
const RUN: &[u32] = &[8, 8, 9, 4, 4, 3, 3, 4, 67, 4, 4, 7, 12, 12, 7, 45, 3, 3, 4, 2, 5, 6, 17, 3, 3, 7, 20, 11, 6, 3, 3, 4, 20, 20, 20, 10, 45, 50, 60, 0, 0, 0, 0, 0];
#[derive(Clone, Copy)]
enum T { Var(u32), B(u8), C(u8), Err, App(u32, u32), Let(u32, u32, u32), Case(u32, u32) } // Case(s, index into cases)
#[derive(Clone)]
struct Br { mask: u32, nl: u8, a: u32, b: u32, t: u32 } // t = u32::MAX: error filler
struct Ctx { env: Vec<u32>, mask: u32, seen: HM<u32, ()>, lv: Vec<Vec<(u32, u32)>>, fun: Vec<Vec<(u32, u32)>>, scr: Vec<Vec<(u32, u32)>> }
struct BT { cs: [usize; 3], a: u32, b: u32, args: bool, seen: HM<u32, ()>, lv: Vec<Vec<(u32, u8, u32)>> }
struct W { var: usize, lam: usize, app: usize, case: usize, br: usize, err: usize }
struct E {
    m: usize, vals: Vec<V>, vi: HM<V, u32>, memo: HM<(u32, u32), u32>, vecs: Vec<u32>, vx: HM<Vec<u32>, u32>, rmemo: HM<(u32, u32), u32>,
    ts: Vec<T>, cases: Vec<Vec<Br>>, ctx: Vec<Ctx>, ck: HM<(u32, Vec<u32>), usize>, bts: Vec<BT>, bk: HM<(usize, u32, u32, u32), usize>,
    mayfail: u32, w: W, bcost: Vec<usize>, consts: Vec<(u32, usize, &'static str)>, tmp: Vec<u32>, tried: u64, start: Instant, secs: u64, stop: bool, building: bool, nb: usize, limit: usize,
}
impl E {
    fn v(&mut self, x: V) -> u32 { if let Some(i) = self.vi.get(&x) { return *i } let i = self.vals.len() as u32; self.vals.push(x.clone()); self.vi.insert(x, i); i }
    fn vec(&mut self, x: &[u32]) -> u32 { if let Some(i) = self.vx.get(x) { return *i } let i = (self.vecs.len() / self.m) as u32; self.vecs.extend_from_slice(x); self.vx.insert(x.to_vec(), i); i }
    fn at(&self, v: u32, i: usize) -> u32 { self.vecs[v as usize * self.m + i] }
    fn key(&self, x: u32) -> Vec<u8> { if let V::DB(b) = &self.vals[x as usize] { b.clone() } else { vec![] } }
    fn vok(&self, o: &[(u32, u32, i64)]) -> bool { o.iter().all(|z| z.2 != 0 && matches!(self.vals[z.0 as usize], V::DB(_)) && matches!(self.vals[z.1 as usize], V::DB(_))) && o.windows(2).all(|w| (self.key(w[0].0), self.key(w[0].1)) < (self.key(w[1].0), self.key(w[1].1))) }
    fn put(o: &mut Vec<(u32, u32, i64)>, c: u32, t: u32, n: i64, add: bool) { if let Some(z) = o.iter_mut().find(|z| z.0 == c && z.1 == t) { z.2 = if add { z.2 + n } else { n } } else { o.push((c, t, n)) } }
    fn vnorm(&self, mut o: Vec<(u32, u32, i64)>) -> V { o.retain(|z| z.2 != 0); o.sort_by_key(|z| (self.key(z.0), self.key(z.1))); V::Value(o) }
    fn isdata(&self, x: u32) -> bool { matches!(self.vals[x as usize], V::DC(..) | V::DL(_) | V::DM(_) | V::DI(_) | V::DB(_)) }
    fn tyok(&self, b: u8, n: usize, x: u32) -> bool {
        let v = &self.vals[x as usize]; let d = self.isdata(x);
        match (BI[b as usize].0, n) {
            ("headList" | "tailList" | "nullList" | "listData" | "chooseList", 0) => matches!(v, V::List(_)), ("dropList", 0) => matches!(v, V::Int(_)), ("dropList", 1) => matches!(v, V::List(_)),
            ("unConstrData", _) | ("f0", _) | ("f1", _) | ("lov", _) => matches!(v, V::DC(..)), ("unListData", _) => matches!(v, V::DL(_)), ("unIData", _) => matches!(v, V::DI(_)), ("unBData", _) => matches!(v, V::DB(_)),
            ("unMapData" | "unValueData", _) => matches!(v, V::DM(_)), ("equalsData", _) => d, ("constrData", 0) => matches!(v, V::Int(_)), ("constrData", 1) => matches!(v, V::List(_)),
            ("mapData", 0) => matches!(v, V::List(_)), ("mkNilPairData" | "mkNilData", _) => matches!(v, V::Unit), ("mkPairData", _) => d, ("unionValue", _) | ("insertCoin", 3) | ("scaleValue", 1) | ("valueData", _) => matches!(v, V::Value(_)),
            ("insertCoin", 0 | 1) => matches!(v, V::Bytes(_)), ("insertCoin", 2) | ("scaleValue", 0) => matches!(v, V::Int(_)), ("mkCons", 1) => matches!(v, V::List(_)), ("fstPair" | "sndPair", _) => matches!(v, V::Pair(..)),
            ("lessThanEqualsInteger" | "lessThanInteger" | "equalsInteger" | "iData" | "subtractInteger", _) => matches!(v, V::Int(_)), ("equalsByteString" | "bData", _) => matches!(v, V::Bytes(_)),
            ("chooseUnit", 0) => matches!(v, V::Unit), ("ifThenElse", 0) => matches!(v, V::Bool(_)), ("lookupCoin", 0 | 1) => matches!(v, V::Bytes(_)), ("lookupCoin", 2) | ("valueContains", _) => matches!(v, V::Value(_)),
            _ => true,
        }
    }
    fn apply(&mut self, f: u32, x: u32) -> u32 {
        if f == X || x == X { return X } if f == F || (x == F && !self.building) { return F }
        if let Some(r) = self.memo.get(&(f, x)) { return *r }
        let r = self.apply0(f, x); self.memo.insert((f, x), r); r
    }
    fn apply0(&mut self, f: u32, x: u32) -> u32 {
        let (b, mut a) = if let V::Pap(b, a) = &self.vals[f as usize] { (*b, a.clone()) } else { return F };
        if !self.tyok(b, a.len(), x) { return F }
        a.push(x); if a.len() < BI[b as usize].3 { return self.v(V::Pap(b, a)) }
        let g = |i: usize, s: &E| s.vals[a[i] as usize].clone();
        let r = match (BI[b as usize].0, g(0, self)) {
            ("rec", _) => { let me = self.v(V::Pap(b, a[..2].to_vec())); if a[2] != me { return F } if let (V::List(mut t), V::List(l)) = (g(4, self), g(1, self)) { t.insert(0, a[3]); return if t == l { a[0] } else { F } } return F }
            ("tab", _) => return if a[2] == a[0] { a[1] } else { F },
            ("srch", _) => return if a[3] == a[0] && a[5] == a[1] { a[2] } else { F },
            ("headList", V::List(l)) => return *l.first().unwrap_or(&F),
            ("tailList", V::List(l)) => if l.is_empty() { return F } else { V::List(l[1..].to_vec()) },
            ("dropList", V::Int(n)) => if let V::List(l) = g(1, self) { V::List(l[(n.max(0) as usize).min(l.len())..].to_vec()) } else { return F },
            ("nullList", V::List(l)) => V::Bool(l.is_empty()), ("chooseList", V::List(l)) => return if l.is_empty() { a[1] } else { a[2] },
            ("unConstrData", V::DC(t, l)) => { let p = self.v(V::Int(t as i64)); let q = self.v(V::List(l)); V::Pair(p, q) }
            ("f0", V::DC(_, l)) => return *l.first().unwrap_or(&F), ("f1", V::DC(_, l)) => return *l.get(1).unwrap_or(&F),
            ("unListData", V::DL(l)) => V::List(l), ("unIData", V::DI(n)) => V::Int(n), ("unBData", V::DB(n)) => V::Bytes(n),
            ("unMapData", V::DM(l)) => { let mut o = vec![]; for (p, q) in l { o.push(self.v(V::Pair(p, q))) } V::List(o) }
            ("equalsData" | "equalsByteString" | "equalsInteger", _) => V::Bool(a[0] == a[1]),
            ("listData", V::List(l)) => { if l.iter().any(|q| !self.isdata(*q)) { return F } V::DL(l) }
            ("constrData", V::Int(n)) => if let V::List(l) = g(1, self) { if n < 0 || l.iter().any(|q| !self.isdata(*q)) { return F } V::DC(n as u32, l) } else { return F },
            ("mkCons", _) => if let V::List(mut l) = g(1, self) { if let Some(q) = l.first() { if self.isdata(*q) != self.isdata(a[0]) { return F } } else if !self.isdata(a[0]) && !matches!(self.vals[a[0] as usize], V::Pair(..)) { return F } l.insert(0, a[0]); V::List(l) } else { return F },
            ("fstPair", V::Pair(p, _)) => return p, ("sndPair", V::Pair(_, q)) => return q,
            ("unValueData" | "lov", w) => {
                let m = if let V::DM(m) = w { m } else if let V::DC(_, l) = w { if l.len() < 2 { return F } if let V::DM(m) = self.vals[l[1] as usize].clone() { m } else { return F } } else { return F };
                let mut o = vec![]; for (c, q) in m { if let V::DM(q) = self.vals[q as usize].clone() { for (t, n) in q { if let V::DI(n) = self.vals[n as usize] { o.push((c, t, n)) } else { return F } } } else { return F } }
                if BI[b as usize].0 == "lov" { let e = self.v(V::DB(vec![])); V::Int(o.iter().find(|q| q.0 == e && q.1 == e).map_or(0, |q| q.2)) } else { if !self.vok(&o) { return F } V::Value(o) }
            }
            ("mapData", V::List(l)) => { let mut o = vec![]; for q in l { if let V::Pair(x, y) = self.vals[q as usize] { if !self.isdata(x) || !self.isdata(y) { return F } o.push((x, y)) } else { return F } } V::DM(o) }
            ("mkNilPairData" | "mkNilData", _) => V::List(vec![]), ("mkPairData", _) => V::Pair(a[0], a[1]),
            ("unionValue", V::Value(p)) => if let V::Value(q) = g(1, self) { let mut o = p; for z in q { Self::put(&mut o, z.0, z.1, z.2, true) } self.vnorm(o) } else { return F },
            ("scaleValue", V::Int(k)) => if let V::Value(q) = g(1, self) { let o = q.iter().map(|z| (z.0, z.1, z.2 * k)).collect(); self.vnorm(o) } else { return F },
            ("insertCoin", V::Bytes(c)) => if let (V::Bytes(t), V::Int(n), V::Value(mut o)) = (g(1, self), g(2, self), g(3, self)) { let (c, t) = (self.v(V::DB(c)), self.v(V::DB(t))); Self::put(&mut o, c, t, n, false); self.vnorm(o) } else { return F },
            ("valueData", V::Value(o)) => { let mut m: Vec<(u32, Vec<(u32, u32)>)> = vec![]; for (c, t, n) in o { let n = self.v(V::DI(n)); if m.last().map_or(true, |l| l.0 != c) { m.push((c, vec![])) } m.last_mut().unwrap().1.push((t, n)) } let m = m.into_iter().map(|(c, l)| (c, self.v(V::DM(l)))).collect(); V::DM(m) }
            ("lookupCoin", V::Bytes(c)) => { let c = self.v(V::DB(c)); let t = if let V::Bytes(t) = g(1, self) { self.v(V::DB(t)) } else { return F }; if let V::Value(o) = g(2, self) { V::Int(o.iter().find(|q| q.0 == c && q.1 == t).map_or(0, |q| q.2)) } else { return F } }
            ("valueContains", V::Value(p)) => if let V::Value(q) = g(1, self) { if p.iter().chain(q.iter()).any(|z| z.2 < 0) { return F } V::Bool(q.iter().all(|y| p.iter().any(|z| z.0 == y.0 && z.1 == y.1 && z.2 >= y.2))) } else { return F },
            (n @ ("lessThanEqualsInteger" | "lessThanInteger" | "subtractInteger"), V::Int(p)) => if let V::Int(q) = g(1, self) { match n { "lessThanInteger" => V::Bool(p < q), "subtractInteger" => V::Int(p - q), _ => V::Bool(p <= q) } } else { return F },
            ("chooseUnit", _) => return a[1], ("ifThenElse", V::Bool(c)) => return if c { a[1] } else { a[2] },
            ("iData", V::Int(n)) => V::DI(n), ("bData", V::Bytes(n)) => V::DB(n), _ => return F,
        };
        self.v(r)
    }
    // vector apply; None if a must-succeed example fails or nothing succeeds
    fn vapp(&mut self, f: u32, x: u32) -> Option<u32> {
        self.tried += 1; let mut o = std::mem::take(&mut self.tmp); o.clear(); let mut live = false; let mut ok = true;
        for i in 0..self.m { let r = self.apply(self.at(f, i), self.at(x, i)); if r == F && self.mayfail >> i & 1 == 0 { ok = false; break } live |= r > F; o.push(r) }
        let r = if ok && live { Some(self.vec(&o)) } else { None }; self.tmp = o; r
    }
    fn restrict(&mut self, v: u32, mask: u32) -> u32 {
        if let Some(r) = self.rmemo.get(&(v, mask)) { return *r }
        let o: Vec<u32> = (0..self.m).map(|i| if mask >> i & 1 == 1 { self.at(v, i) } else { X }).collect(); let r = self.vec(&o); self.rmemo.insert((v, mask), r); r
    }
    fn mkctx(&mut self, env: &[u32], mask: u32) -> usize {
        let mut e: Vec<u32> = env.iter().map(|v| self.restrict(*v, mask)).collect(); e.sort(); e.dedup();
        if let Some(c) = self.ck.get(&(mask, e.clone())) { return *c }
        let c = self.ctx.len(); self.ck.insert((mask, e.clone()), c); self.ctx.push(Ctx { env: e, mask, seen: HM::default(), lv: vec![], fun: vec![], scr: vec![] }); c
    }
    fn add(&mut self, c: usize, n: usize, v: u32, t: T) {
        if self.ctx[c].seen.insert(v, ()).is_some() { return }
        let i = self.ts.len() as u32; self.ts.push(t); let mut f = true; let mut s = true; let m = self.ctx[c].mask;
        for k in 0..self.m { if m >> k & 1 == 1 { let z = self.at(v, k); if z == F { continue } match &self.vals[z as usize] { V::Pap(..) => s = false, V::Bool(_) | V::Unit | V::Pair(..) | V::List(_) => f = false, V::Int(q) => { f = false; if *q < 0 || *q > 3 { s = false } } _ => { f = false; s = false } } } }
        let x = &mut self.ctx[c]; x.lv[n].push((v, i)); if f { x.fun[n].push((v, i)) } if s { x.scr[n].push((v, i)) }
    }
    fn adv(&mut self, c: usize, n: usize) { while self.ctx[c].lv.len() <= n && !self.stop { let k = self.ctx[c].lv.len(); let x = &mut self.ctx[c]; x.lv.push(vec![]); x.fun.push(vec![]); x.scr.push(vec![]); self.level(c, k) } }
    fn level(&mut self, c: usize, n: usize) {
        if self.start.elapsed().as_secs() > self.secs || self.ts.len() > 60_000_000 { self.stop = true; return }
        let mask = self.ctx[c].mask;
        if n == self.w.var { for v in self.ctx[c].env.clone() { self.add(c, n, v, T::Var(v)) } }
        for b in 0..self.nb { if self.bcost[b] == n { let x = self.v(V::Pap(b as u8, vec![])); let o: Vec<u32> = (0..self.m).map(|i| if mask >> i & 1 == 1 { x } else { X }).collect(); let v = self.vec(&o); self.add(c, n, v, T::B(b as u8)) } }
        for k in 0..self.consts.len() { let (x, w, _) = self.consts[k]; if w == n { let o: Vec<u32> = (0..self.m).map(|i| if mask >> i & 1 == 1 { x } else { X }).collect(); let v = self.vec(&o); self.add(c, n, v, T::C(k as u8)) } }
        if n == self.w.err && mask & !self.mayfail == 0 { let o: Vec<u32> = (0..self.m).map(|i| if mask >> i & 1 == 1 { F } else { X }).collect(); let v = self.vec(&o); self.add(c, n, v, T::Err) }
        // application
        if n > self.w.app { for a in 1..n - self.w.app {
            if self.ctx[c].fun[a].is_empty() { continue } let b = n - self.w.app - a; if self.ctx[c].lv[b].is_empty() { continue }
            let fs = std::mem::take(&mut self.ctx[c].fun[a]); let xs = std::mem::take(&mut self.ctx[c].lv[b]);
            'o: for (f, ft) in &fs { for (x, xt) in &xs { if let Some(v) = self.vapp(*f, *x) { self.add(c, n, v, T::App(*ft, *xt)) } } if self.start.elapsed().as_secs() > self.secs { self.stop = true; break 'o } }
            self.ctx[c].fun[a] = fs; self.ctx[c].lv[b] = xs;
        } }
        // let: cheapest useful bound term is an application
        let lw = self.w.app + self.w.lam; let mn = self.w.var;
        if n > lw + 2 * mn { for a in self.w.var + 1..n - lw - mn {
            for k in 0..self.ctx[c].lv[a].len() {
                let (v, t) = self.ctx[c].lv[a][k]; if matches!(self.ts[t as usize], T::B(_)) { continue }
                let mut e = self.ctx[c].env.clone(); e.push(v); let d = self.mkctx(&e, mask); if d == c { continue }
                let r = n - lw - a; self.adv(d, r); if self.stop { return }
                for j in 0..self.ctx[d].lv[r].len() { let (q, u) = self.ctx[d].lv[r][j]; self.add(c, n, q, T::Let(v, t, u)) }
            }
        } }
        // case
        let cw = self.w.case; if n > cw + self.w.br + self.w.err + self.w.var { for a in 1..n - cw - self.w.br {
            for k in 0..self.ctx[c].scr[a].len() {
                let (v, t) = self.ctx[c].scr[a][k]; if matches!(self.ts[t as usize], T::C(_)) { continue }
                let mut ms = [0u32; 4]; let mut ar = [0u8; 4]; let mut va = vec![X; self.m]; let mut vb = va.clone(); let mut fm = 0;
                for i in 0..self.m { if mask >> i & 1 == 0 { continue } let z = self.at(v, i); let (j, q) = match &self.vals[z as usize] {
                    V::F => { fm |= 1 << i; continue } V::Bool(b) => (*b as usize, 1), V::Unit => (0, 1), V::Int(q) => (*q as usize, 1), V::Pair(p, q) => { va[i] = *p; vb[i] = *q; (0, 2) }
                    V::List(l) => if l.is_empty() { (1, 1) } else { va[i] = l[0]; vb[i] = u32::MAX; (0, 2) }, _ => unreachable!() };
                    if vb[i] == u32::MAX { let l = if let V::List(l) = &self.vals[z as usize] { l[1..].to_vec() } else { unreachable!() }; vb[i] = self.v(V::List(l)) }
                    ms[j] |= 1 << i; ar[j] |= q }
                if ar.contains(&3) { continue } let nb = (0..4).rev().find(|j| ms[*j] != 0).map_or(0, |j| j + 1); if nb == 0 { continue }
                let (a_, b_) = (self.vec(&va), self.vec(&vb)); let env = self.ctx[c].env.clone();
                let mut bt = [usize::MAX; 4]; for j in 0..nb { if ms[j] != 0 { bt[j] = self.mkbt(c, &env, ms[j], a_, b_, ar[j] == 2) } }
                if n < cw + a + nb * self.w.br { continue } let r = n - cw - a - nb * self.w.br;
                // a trailing branch whose examples may all fail can be left out
                for nn in 1..=nb { if (nn..nb).any(|j| ms[j] & !self.mayfail != 0) { continue } let r = r + (nb - nn) * self.w.br; let mut base = vec![X; self.m]; for i in 0..self.m { if fm >> i & 1 == 1 || (nn..nb).any(|j| ms[j] >> i & 1 == 1) { base[i] = F } }
                    self.combine(c, n, t, &bt, &ms, nn, 0, r, &mut base, &mut vec![], a_, b_); if self.stop { return } }
            }
        } }
    }
    fn combine(&mut self, c: usize, n: usize, s: u32, bt: &[usize; 4], ms: &[u32; 4], nb: usize, j: usize, r: usize, acc: &mut Vec<u32>, br: &mut Vec<Br>, a: u32, b: u32) {
        if j == nb { if r != 0 || acc.iter().all(|x| *x <= F) { return } let v = self.vec(acc); if self.ctx[c].seen.contains_key(&v) { return } let k = self.cases.len() as u32; self.cases.push(br.clone()); self.add(c, n, v, T::Case(s, k)); return }
        if bt[j] == usize::MAX { if r >= self.w.err { br.push(Br { mask: 0, nl: 0, a, b, t: u32::MAX }); self.combine(c, n, s, bt, ms, nb, j + 1, r - self.w.err, acc, br, a, b); br.pop(); } return }
        let (lo, hi) = if j + 1 == nb { (r, r) } else { (1, r.saturating_sub(self.w.err)) };
        for q in lo..=hi { self.advb(bt[j], q); if self.stop { return }
            for k in 0..self.bts[bt[j]].lv.get(q).map_or(0, |l| l.len()) { let (v, nl, t) = self.bts[bt[j]].lv[q][k]; self.tried += 1;
                for i in 0..self.m { if ms[j] >> i & 1 == 1 { acc[i] = self.at(v, i) } }
                br.push(Br { mask: ms[j], nl, a, b, t }); self.combine(c, n, s, bt, ms, nb, j + 1, r - q, acc, br, a, b); br.pop(); } }
    }
    fn mkbt(&mut self, _c: usize, env: &[u32], mask: u32, a: u32, b: u32, args: bool) -> usize {
        let c0 = self.mkctx(env, mask); let (a, b) = if args { (self.restrict(a, mask), self.restrict(b, mask)) } else { (0, 0) }; let key = (c0, a, b, args as u32);
        if let Some(i) = self.bk.get(&key) { return *i }
        let mut cs = [c0; 3]; if args { let mut e = env.to_vec(); e.push(a); cs[1] = self.mkctx(&e, mask); e.push(b); cs[2] = self.mkctx(&e, mask) }
        let i = self.bts.len(); self.bk.insert(key, i); self.bts.push(BT { cs, a, b, args, seen: HM::default(), lv: vec![] }); i
    }
    fn advb(&mut self, i: usize, n: usize) {
        while self.bts[i].lv.len() <= n && !self.stop {
            let k = self.bts[i].lv.len(); let (cs, a, b, args) = { let x = &self.bts[i]; (x.cs, x.a, x.b, x.args) }; let mut o = vec![];
            for nl in 0..(if args { 3 } else { 1 }) { let q = nl * self.w.lam; if k <= q { continue } let r = k - q; self.adv(cs[nl], r); if self.stop { return }
                let l = if args && nl < 2 { &self.ctx[cs[nl]].fun[r] } else { &self.ctx[cs[nl]].lv[r] }.clone();
                for (v, t) in l { let z = if !args || nl == 2 { Some(v) } else if nl == 1 { self.vapp(v, b) } else { self.vapp(v, a).and_then(|z| self.vapp(z, b)) };
                    if let Some(z) = z { if self.bts[i].seen.insert(z, ()).is_none() { o.push((z, nl as u8, t)) } } } }
            self.bts[i].lv.push(o);
        }
    }
    // [equalsData A B] with A, B up to l bits each. good = examples to accept; elsewhere a failure of A or B also rejects.
    // pol 0: reject when equal. pol 1: accept when equal.
    fn eqjoin(&mut self, c: usize, l: usize, sc: &Vec<(String, u32)>, keep: usize) {
        let mut done = 0; for q in 0..=l { self.adv(c, q); if self.stop { break } done = q } println!("tables exhaustive to {done} bits a side, {} terms, {}s", self.ts.len(), self.start.elapsed().as_secs()); self.stop = false;
        let bad: Vec<usize> = (0..self.m).filter(|i| self.mayfail >> i & 1 == 1).collect(); let good: Vec<usize> = (0..self.m).filter(|i| self.mayfail >> i & 1 == 0).collect();
        let mut d: Vec<(usize, u32, u32, u32)> = vec![]; // cost, vec, term, fail mask over bad
        for q in 0..=done { for (v, t) in &self.ctx[c].lv[q] { if (0..self.m).all(|i| { let z = self.at(*v, i); z == F || self.isdata(z) }) { let mut f = 0; for (j, i) in bad.iter().enumerate() { if self.at(*v, *i) == F { f |= 1 << j } } d.push((q, *v, *t, f)) } } }
        println!("{} data-valued classes", d.len()); let mut out: Vec<(usize, u32, u32, u8)> = vec![];
        for pol in 0..2u8 {
            let mut by: HM<u32, Vec<usize>> = HM::default(); for (i, x) in d.iter().enumerate() { by.entry(x.3).or_default().push(i) }
            let ks: Vec<u32> = by.keys().cloned().collect();
            for ma in &ks { for mb in &ks { if ma > mb { continue }
                let on: Vec<usize> = if pol == 1 { good.clone() } else { bad.iter().enumerate().filter(|(j, _)| (ma | mb) >> j & 1 == 0).map(|x| *x.1).collect() };
                let off: Vec<usize> = if pol == 1 { bad.iter().enumerate().filter(|(j, _)| (ma | mb) >> j & 1 == 0).map(|x| *x.1).collect() } else { good.clone() };
                let mut h: HM<Vec<u32>, Vec<usize>> = HM::default(); for i in &by[ma] { h.entry(on.iter().map(|k| self.at(d[*i].1, *k)).collect()).or_default().push(*i) }
                let lim = |o: &Vec<(usize, u32, u32, u8)>| if o.len() >= keep { o[keep - 1].0 } else { usize::MAX };
                for j in &by[mb] { if self.start.elapsed().as_secs() > self.secs + 60 { println!("join cut short"); break }
                    let k: Vec<u32> = on.iter().map(|k| self.at(d[*j].1, *k)).collect(); if let Some(l) = h.get(&k) { for i in l { let w = d[*i].0 + d[*j].0; if w >= lim(&out) { break }
                        if off.iter().all(|k| self.at(d[*i].1, *k) != self.at(d[*j].1, *k)) { out.push((w, d[*i].2, d[*j].2, pol)); out.sort(); out.truncate(keep); break } } } }
            } }
        }
        for (w, a, b, p) in out { println!("  {w} {} : {}   ==   {}", if p == 0 { "reject-if-equal" } else { "accept-if-equal" }, self.show(a, sc), self.show(b, sc)) }
        println!("eqjoin done {}s", self.start.elapsed().as_secs());
    }
    // Beam over binder chains: total = binder overhead + sum(uses x cheapest term for each needed value). max = deepest term looked up.
    fn beam(&mut self, c: usize, us: &[(usize, u32)], sc: &Vec<(String, u32)>, l: usize, width: usize) {
        let mut fr: Vec<(usize, usize, usize, Vec<(String, u32)>, String)> = vec![(0, 0, c, sc.clone(), String::new())]; let mut best = usize::MAX; let full = self.ctx[c].mask;
        for depth in 0..9 { let mut nx: HM<usize, (usize, usize, usize, Vec<(String, u32)>, String)> = HM::default();
            for (_, ov, c, sc, tr) in &fr { self.adv(*c, 54); if self.stop { println!("time"); return }
                for a in self.w.var..54 { for k in 0..self.ctx[*c].lv[a].len() { let (v, t) = self.ctx[*c].lv[a][k]; let z = self.at(v, 0); if matches!(self.ts[t as usize], T::B(_) | T::C(_)) { continue }
                    let x = self.vals[z as usize].clone(); if matches!(x, V::Pap(..) | V::Int(_) | V::Bool(_) | V::Unit | V::Value(_)) { continue }
                    for kind in 0..2 { let (mut e, mut s2, mut o) = (self.ctx[*c].env.clone(), sc.clone(), *ov + a + self.w.app + self.w.lam); let n = sc.len();
                        if kind == 0 { if a <= self.w.var { continue } e.push(v); s2.push((format!("l{n}"), v)); } else {
                            let mut p = vec![]; let mut q = vec![]; let mut good = true;
                            for i in 0..self.m { let y = self.at(v, i); match self.vals[y as usize].clone() { V::Pair(a, b) => { p.push(a); q.push(b) } V::List(l) if !l.is_empty() => { p.push(l[0]); let r = self.v(V::List(l[1..].to_vec())); q.push(r) } _ => { good = false; break } } }
                            if !good { continue } let (p, q) = (self.vec(&p), self.vec(&q)); e.push(p); e.push(q); s2.push((format!("a{n}"), p)); s2.push((format!("b{n}"), q)); o = *ov + a + self.w.case + self.w.br + 2 * self.w.lam }
                        let d = self.mkctx(&e, full); if d == *c || nx.get(&d).map_or(false, |x| x.1 <= o) { continue }
                        self.adv(d, l); if self.stop { println!("time"); return }
                        let mut tot = o; for (w, g) in us { let mut f = l + 14; 'f: for q in 0..=l { for (x, _) in &self.ctx[d].lv[q] { if x == g { f = q; break 'f } } } tot += w * f }
                        let tr2 = format!("{tr} {}{} = {};", if kind == 0 { format!("l{n}") } else { format!("(a{n} b{n})") }, "", self.show(t, sc)); nx.insert(d, (tot, o, d, s2, tr2)); } } } }
            let mut v: Vec<_> = nx.into_values().collect(); v.sort_by_key(|x| x.0); v.truncate(width); if v.is_empty() { break }
            println!("depth {} best {} overhead {} :{}", depth + 1, v[0].0, v[0].1, v[0].4); for x in v.iter().skip(1).take(3) { println!("     {} {}", x.0, x.4) } best = best.min(v[0].0); fr = v }
        println!("beam best {best} {}s", self.start.elapsed().as_secs());
    }
    fn show(&mut self, t: u32, sc: &Vec<(String, u32)>) -> String {
        match self.ts[t as usize] {
            T::Var(v) => sc.iter().rev().find(|x| x.1 == v).map_or("?".into(), |x| x.0.clone()), T::B(b) => format!("#{}", BI[b as usize].0), T::C(k) => self.consts[k as usize].2.into(), T::Err => "error".into(),
            T::App(f, x) => { let (a, b) = (self.show(f, sc), self.show(x, sc)); if matches!(self.ts[f as usize], T::App(..)) { format!("{} {b}]", &a[..a.len() - 1]) } else { format!("[{a} {b}]") } }
            T::Let(v, e, b) => { let n = format!("l{}", sc.len()); let e = self.show(e, sc); let mut s = sc.clone(); s.push((n.clone(), v)); format!("(let ({n} {e}) {})", self.show(b, &s)) }
            T::Case(s, k) => { let mut o = format!("(case {}", self.show(s, sc)); for b in self.cases[k as usize].clone() { if b.t == u32::MAX { o += " error"; continue }
                let mut q: Vec<(String, u32)> = sc.iter().map(|x| (x.0.clone(), x.1)).collect(); let mut h = String::new();
                if b.nl > 0 { q.push((format!("a{}", sc.len()), b.a)); h += &format!("a{}", sc.len()) } if b.nl > 1 { q.push((format!("b{}", sc.len()), b.b)); h += &format!(" b{}", sc.len()) }
                for x in q.iter_mut() { x.1 = self.restrict(x.1, b.mask) } let z = self.show(b.t, &q); o += &if b.nl > 0 { format!(" (\\ {h} {z})") } else { format!(" {z}") } } o + ")" }
        }
    }
    fn parse(&mut self, s: &mut std::iter::Peekable<std::vec::IntoIter<String>>) -> u32 {
        let t = s.next().unwrap(); let kids = |e: &mut E, s: &mut std::iter::Peekable<std::vec::IntoIter<String>>| { let mut o = vec![]; if s.peek().map_or(false, |x| x == "(") { s.next(); while s.peek().unwrap() != ")" { o.push(e.parse(s)) } s.next(); } o };
        let hex = |h: &str| (0..h.len() / 2).map(|i| u8::from_str_radix(&h[2 * i..2 * i + 2], 16).unwrap()).collect::<Vec<u8>>();
        if t == "X" || t == "F" { return if t == "X" { X } else { F } } if t == "true" || t == "false" { return self.v(V::Bool(t == "true")) } if t == "unit" { return self.v(V::Unit) }
        if let Some(b) = t.strip_prefix('#') { let i = BI.iter().position(|x| x.0 == b).unwrap() as u8; let mut f = self.v(V::Pap(i, vec![])); for k in kids(self, s) { f = self.apply(f, k) } return f }
        let r = &t[1..]; let v = match &t[..1] { "C" => V::DC(r.parse().unwrap(), kids(self, s)), "L" => V::DL(kids(self, s)), "M" => V::DM(kids(self, s).chunks(2).map(|x| (x[0], x[1])).collect()), "I" => V::DI(r.parse().unwrap()), "B" => V::DB(hex(r)),
            "i" => V::Int(r.parse().unwrap()), "b" => V::Bytes(hex(r)), "l" => V::List(kids(self, s)), "v" => { let k = kids(self, s); V::Value(k.chunks(3).map(|z| (z[0], z[1], if let V::Int(n) = self.vals[z[2] as usize] { n } else { panic!() })).collect()) } "p" => { let k = kids(self, s); V::Pair(k[0], k[1]) } _ => panic!("{t}") }; self.v(v)
    }
}
fn main() {
    let a: Vec<String> = std::env::args().collect(); let src = std::fs::read_to_string(&a[1]).unwrap(); let max: usize = a[2].parse().unwrap();
    let lov = a.iter().any(|x| x == "lov"); let mult: f64 = a.iter().find_map(|x| x.strip_prefix("mult=").map(|y| y.parse().unwrap())).unwrap_or(1.0); let secs = a.iter().find_map(|x| x.strip_prefix("secs=").map(|y| y.parse().unwrap())).unwrap_or(280);
    let keep: usize = a.iter().find_map(|x| x.strip_prefix("keep=").map(|y| y.parse().unwrap())).unwrap_or(1);
    let k = |b: u32, s: u32, r: u32| if lov { (5.5 * b as f64 + mult * (6.92 * s as f64 + r as f64)).round() as usize } else { b as usize };
    let mut e = E { m: 1, vals: vec![], vi: HM::default(), memo: HM::default(), vecs: vec![], vx: HM::default(), rmemo: HM::default(), ts: vec![], cases: vec![], ctx: vec![], ck: HM::default(), bts: vec![], bk: HM::default(), mayfail: 0,
        w: W { var: k(12, 1, 0), lam: k(4, 1, 0), app: k(4, 1, 0), case: k(5, 1, 0), br: if lov { 6 } else { 1 }, err: k(4, 0, 0) }, bcost: BI.iter().zip(RUN).map(|(b, r)| k(b.1, b.2 + 1, *r)).collect(), consts: vec![], tmp: vec![], tried: 0, start: Instant::now(), secs, stop: false, building: true, nb: 36, limit: 0 };
    e.v(V::X); e.v(V::F);
    let toks = |s: &str| s.replace('(', " ( ").replace(')', " ) ").split_whitespace().map(|x| x.to_string()).collect::<Vec<_>>().into_iter().peekable();
    let mut vars = vec![]; let mut goal: Vec<Option<u32>> = vec![]; let mut no: Vec<String> = vec![]; let mut distinct = false; let mut eqmode = false; let mut uses: Vec<(usize, Vec<u32>)> = vec![]; let mut neg: u32 = 0; let mut anyf: u32 = 0;
    for l in src.lines() { let l = l.trim(); if l.is_empty() || l.starts_with(';') { continue } let (h, r) = l.split_once(' ').unwrap_or((l, ""));
        match h { "var" => { let (n, r) = r.trim().split_once(' ').unwrap(); let vs: Vec<u32> = r.split('|').map(|x| e.parse(&mut toks(x))).collect(); e.m = vs.len(); vars.push((n.to_string(), vs)) }
            "goal" => goal = r.split('|').enumerate().map(|(i, x)| if x.trim() == "*" { None } else if x.trim() == "?" { anyf |= 1 << i; None } else { let x = x.trim(); if x.starts_with('!') { neg |= 1 << i } Some(e.parse(&mut toks(x.trim_start_matches('!')))) }).collect(), "without" => no = r.split_whitespace().map(|x| x.to_string()).collect(), "split" => distinct = true, "accept" => { goal = r.split_whitespace().map(|x| if x == "1" { None } else { Some(F) }).collect(); eqmode = true }, "use" => { let (w, r) = r.trim().split_once(' ').unwrap(); let vs: Vec<u32> = r.split('|').map(|x| e.parse(&mut toks(x))).collect(); goal = vs.iter().map(|x| Some(*x)).collect(); uses.push((w.parse::<usize>().unwrap(), vs)) } _ => panic!("{h}") } }
    // vars were parsed before m was known to vec(): intern now
    let mut sc = vec![]; for (n, vs) in &vars { let vs: Vec<u32> = if vs.len() == 1 { vec![vs[0]; goal.len()] } else { vs.clone() }; e.m = goal.len(); let v = e.vec(&vs); sc.push((n.clone(), v)) }
    for (i, g) in goal.iter().enumerate() { if *g == Some(F) { e.mayfail |= 1 << i } }
    e.mayfail |= anyf; for n in no { let i = BI.iter().position(|x| x.0 == n).unwrap(); e.bcost[i] = usize::MAX }
    for (v, b, r, n) in [(V::Unit, 10, 0, "unit"), (V::Bool(true), 11, 0, "true"), (V::Bool(false), 11, 0, "false"), (V::Int(0), 18, 0, "0"), (V::Int(1), 18, 0, "1"), (V::Bytes(vec![]), 19, 0, "$"), (V::Value(vec![]), 11, 0, "EMPTYVALUE")] { let i = e.v(v); e.consts.push((i, k(b, 1, r), n)) }
    e.building = false; let env: Vec<u32> = sc.iter().map(|x| x.1).collect(); let c = e.mkctx(&env, (1u32 << e.m) - 1);
    if eqmode { e.eqjoin(c, max, &sc, keep); return }
    if !uses.is_empty() { let us: Vec<(usize, u32)> = uses.iter().map(|(w, v)| (*w, e.vec(v))).collect(); e.beam(c, &us, &sc, max, keep); return } let mut found = 0; let _ = e.limit;
    println!("== {} m={} vars={} mode={}", a[1], e.m, sc.len(), if lov { "lovelace" } else { "bits" });
    for n in 0..=max { e.adv(c, n); if e.stop { println!("STOP inside level {n}: exhaustive to {}  tried {} terms {} {}s", n - 1, e.tried, e.ts.len(), e.start.elapsed().as_secs()); return }
        for j in 0..e.ctx[c].lv[n].len() { let (v, t) = e.ctx[c].lv[n][j];
            let hit = if distinct { let p: Vec<u32> = (0..e.m).filter(|i| goal[*i].is_some()).map(|i| e.at(v, i)).collect(); // split: goal labels only say which examples must agree / differ
                    let q: Vec<u32> = goal.iter().flatten().cloned().collect(); (0..p.len()).all(|x| (0..x).all(|y| (p[x] == p[y]) == (q[x] == q[y]))) && p.iter().all(|x| matches!(e.vals[*x as usize], V::Bool(_)))
                } else { (0..e.m).all(|i| goal[i].map_or(true, |g| if neg >> i & 1 == 1 { g != e.at(v, i) && e.at(v, i) != F && e.isdata(e.at(v, i)) } else { g == e.at(v, i) })) };
            if hit { println!("cost {n}: {}", e.show(t, &sc)); found += 1; if found >= keep { println!("exhaustive to {n}  tried {} terms {} ctx {} {}s", e.tried, e.ts.len(), e.ctx.len(), e.start.elapsed().as_secs()); return } } } }
    println!("none up to {max}; tried {} terms {} ctx {} {}s", e.tried, e.ts.len(), e.ctx.len(), e.start.elapsed().as_secs());
}
