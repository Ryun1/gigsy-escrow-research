//! Interned ledger data, terms, and a CEK machine that can stop at a hole and be resumed there many times.
use std::collections::HashMap;
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum V { Del(u32, u32), Raw(u8, u8), D(u32), L(u32, u32), LP(u32, u32), PC(u32), PM(u32, u32), I(i64), Bo(bool), U, By(u32), K(u32, u32, u32), Clo(u32, u32), Bi(u8, u8, u32), Err, Unk(u32) }
#[derive(Clone, Copy, Debug)]
pub enum Op { Force(u32), Delay(u32), Raw(u8), Var(u8), Lam(u8, u32), App(u32, u32), Case(u32, u32, u8), Cons(u8, u32, u8), Bi(u8), Con(V), Err, Hole(u8) }
#[derive(Default)]
pub struct P { pub o: Vec<Op>, pub bl: Vec<u32> }
#[derive(Clone, Copy)]
pub struct Dn { pub k: u8, pub v: i64, pub st: u32, pub len: u32, pub size: u32, pub h: u64 }
#[derive(Default)]
pub struct Db { pub n: Vec<Dn>, pub kids: Vec<u32>, pub by: Vec<Vec<u8>>, bm: HashMap<Vec<u8>, u32>, nm: HashMap<(u8, i64, Vec<u32>), u32> }
pub struct G { pub want: bool, pub runs: Vec<u32> }
#[inline] pub fn mix(h: u64, x: u64) -> u64 { let z = (h.rotate_left(25) ^ x).wrapping_mul(0x9E3779B97F4A7C15); z ^ (z >> 29) }
impl Db {
    pub fn bytes(&mut self, b: Vec<u8>) -> u32 { if let Some(&i) = self.bm.get(&b) { return i } let i = self.by.len() as u32; self.by.push(b.clone()); self.bm.insert(b, i); i }
    pub fn node(&mut self, k: u8, v: i64, ks: Vec<u32>) -> u32 {
        let key = (k, v, ks); if let Some(&i) = self.nm.get(&key) { return i }
        let size = match k { b'I' => 5, b'B' => { let l = self.by[v as usize].len() as u32; 4 + if l == 0 { 1 } else { (l - 1) / 8 + 1 } } _ => 4 + key.2.iter().map(|&x| self.n[x as usize].size).sum::<u32>() };
        let mut h = mix(mix(k as u64, v as u64), key.2.len() as u64); for &x in &key.2 { h = mix(h, self.n[x as usize].h) }
        let st = self.kids.len() as u32; self.kids.extend(&key.2); let i = self.n.len() as u32; self.n.push(Dn { k, v, st, len: key.2.len() as u32, size, h }); self.nm.insert(key, i); i
    }
    pub fn load(&mut self, path: &str) -> Vec<G> {
        let s = std::fs::read_to_string(path).unwrap(); let mut it = s.lines(); let h: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); let mut map = vec![];
        for _ in 0..h[0] { let l = it.next().unwrap(); let k = l.as_bytes()[0]; let r = l[1..].trim();
            map.push(match k { b'I' => self.node(k, r.parse().unwrap(), vec![]), b'B' => { let b = (0..r.len() / 2).map(|i| u8::from_str_radix(&r[2 * i..2 * i + 2], 16).unwrap()).collect(); let v = self.bytes(b); self.node(k, v as i64, vec![]) }
                _ => { let mut w = r.split_whitespace(); let v = if k == b'C' { w.next().unwrap().parse().unwrap() } else { 0 }; let ks = w.map(|x| map[x.parse::<usize>().unwrap()]).collect(); self.node(k, v, ks) } }) }
        (0..h[1]).map(|_| { let w: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); G { want: w[0] == 1, runs: w[1..].iter().map(|&i| map[i]).collect() } }).collect()
    }
}
pub const BN: [&str; 23] = ["headList", "tailList", "dropList", "mkCons", "unConstrData", "unListData", "unMapData", "unIData", "equalsData", "lessThanEqualsInteger", "lessThanInteger", "constrData", "listData", "iData", "equalsInteger", "nullList", "unBData", "equalsByteString", "addInteger", "subtractInteger", "mkNilData", "chooseList", "ifThenElse"];
pub const FO: [u8; 23] = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2, 1];
pub const AR: [u8; 23] = [1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 1, 1, 2, 2, 2, 1, 3, 3];
#[derive(Clone, Copy)] pub struct Cell { pub v: V, pub up: u32, pub s: u8 }
#[derive(Clone, Copy)] pub enum Fr { Force(u32), Arg(u32, u32, u32), Fun(V, u32), Case(u32, u8, u32, u32), A1(V, u32), A2(V, V, u32), Con1(u8, u32), ConN(u8, u8, u8, u32, u32, u32, u32), Halt }
#[derive(Clone, Copy)] pub enum S { Ev(u32, u32, u32), Ret(V, u32) }
#[derive(Clone, Copy, Debug)] pub enum Out { Done(V), Fail, Hole(u8, u32, u32) }
const DY: u32 = 1 << 31;
#[derive(Clone, Copy)] pub struct Ck(usize, usize, usize, usize, usize);
pub struct Mc { pub env: Vec<Cell>, es: Vec<u64>, args: Vec<V>, dn: Vec<Dn>, dk: Vec<u32>, pub fr: Vec<Fr>, pub steps: u32, pub cpu: u64, pub mem: u64 }
pub const MAXS: u32 = 2000;
impl Mc {
    pub fn new() -> Mc { let mut m = Mc { env: vec![], es: vec![], args: vec![], dn: vec![], dk: vec![], fr: vec![], steps: 0, cpu: 0, mem: 0 }; m.reset(); m }
    pub fn reset(&mut self) { self.env.clear(); self.env.push(Cell { v: V::U, up: 0, s: 255 }); self.es.clear(); self.es.push(77); self.args.clear(); self.dn.clear(); self.dk.clear(); self.fr.clear(); self.fr.push(Fr::Halt); self.steps = 0; self.cpu = 0; self.mem = 0 }
    #[inline] pub fn ck(&self) -> Ck { Ck(self.env.len(), self.args.len(), self.dn.len(), self.dk.len(), self.fr.len()) }
    #[inline] pub fn back(&mut self, c: Ck) { unsafe { self.env.set_len(c.0); self.es.set_len(c.0); self.args.set_len(c.1); self.dn.set_len(c.2); self.dk.set_len(c.3); self.fr.set_len(c.4) } }
    #[inline] fn n(&self, db: &Db, i: u32) -> Dn { if i & DY != 0 { self.dn[(i ^ DY) as usize] } else { db.n[i as usize] } }
    #[inline] fn kid(&self, db: &Db, i: u32) -> u32 { if i & DY != 0 { self.dk[(i ^ DY) as usize] } else { db.kids[i as usize] } }
    #[inline] pub fn push(&mut self, v: V, up: u32, s: u8) -> u32 { self.env.push(Cell { v, up, s }); self.es.push(0); self.env.len() as u32 - 1 }
    #[inline] pub fn frame(&mut self, f: Fr) -> u32 { self.fr.push(f); self.fr.len() as u32 - 1 }
    pub fn sig(&mut self, db: &Db, v: V) -> u64 {
        match v { V::D(i) => mix(1, self.n(db, i).h), V::PC(i) => mix(2, self.n(db, i).h), V::PM(a, b) => mix(mix(3, self.n(db, a).h), self.n(db, b).h), V::I(i) => mix(4, i as u64), V::Bo(b) => mix(5, b as u64), V::U => 6, V::By(b) => mix(7, b as u64), V::Err => 8, V::Unk(i) => mix(14, i as u64),
            V::L(s, n) => { let mut h = 9; for i in 0..n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h } V::LP(s, n) => { let mut h = 10; for i in 0..2 * n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h }
            V::K(t, s, n) => { let mut h = mix(11, t as u64); for i in 0..n { let a = self.args[(s + i) as usize]; h = mix(h, self.sig(db, a)) } h } V::Bi(b, n, s) => { let mut h = mix(12, b as u64); for i in 0..n as u32 { let a = self.args[(s + i) as usize]; h = mix(h, self.sig(db, a)) } h }
            V::Raw(b, n) => mix(mix(15, b as u64), n as u64), V::Del(b, e) => { let h = self.esig(db, e); mix(mix(16, b as u64), h) }
            V::Clo(b, e) => { let h = self.esig(db, e); mix(mix(13, b as u64), h) } }
    }
    fn esig(&mut self, db: &Db, e: u32) -> u64 { if self.es[e as usize] != 0 { return self.es[e as usize] } let c = self.env[e as usize]; let a = self.esig(db, c.up); let b = self.sig(db, c.v); let h = mix(mix(a, b), c.s as u64) | 1; self.es[e as usize] = h; h }
    #[inline] fn c(&mut self, c: u64, m: u64) { self.cpu += c; self.mem += m }
    fn dat(&self, db: &Db, x: V, k: u8) -> Option<Dn> { if let V::D(i) = x { let n = self.n(db, i); if n.k == k { return Some(n) } } None }
    fn newd(&mut self, db: &Db, k: u8, v: i64, s: u32, len: u32) -> V {
        let (mut size, mut h) = (if k == b'I' { 5 } else { 4 }, mix(mix(k as u64, v as u64), len as u64)); for i in 0..len { let n = self.n(db, self.kid(db, s + i)); size += n.size; h = mix(h, n.h) }
        self.dn.push(Dn { k, v, st: s, len, size, h }); V::D((self.dn.len() as u32 - 1) | DY)
    }
    fn bi(&mut self, db: &Db, b: u8, x: V, y: V) -> Option<V> {
        use V::*;
        Some(match (b, x, y) {
            (0, L(s, n), _) if n > 0 => { self.c(83150, 32); D(self.kid(db, s)) } (0, LP(s, n), _) if n > 0 => { self.c(83150, 32); PM(self.kid(db, s), self.kid(db, s + 1)) }
            (1, L(s, n), _) if n > 0 => { self.c(81663, 32); L(s + 1, n - 1) } (1, LP(s, n), _) if n > 0 => { self.c(81663, 32); LP(s + 2, n - 1) }
            (2, I(k), L(s, n)) => { self.c(116711 + 1957 * k.unsigned_abs().min(1 << 40), 4); let d = k.clamp(0, n as i64) as u32; L(s + d, n - d) } (2, I(k), LP(s, n)) => { self.c(116711 + 1957 * k.unsigned_abs().min(1 << 40), 4); let d = k.clamp(0, n as i64) as u32; LP(s + 2 * d, n - d) }
            (3, D(a), L(s, n)) => { self.c(72362, 32); let st = self.dk.len() as u32 | DY; self.dk.push(a); for i in 0..n { let k = self.kid(db, s + i); self.dk.push(k) } L(st, n + 1) }
            (3, PM(a, z), LP(s, n)) => { self.c(72362, 32); let st = self.dk.len() as u32 | DY; self.dk.push(a); self.dk.push(z); for i in 0..2 * n { let k = self.kid(db, s + i); self.dk.push(k) } LP(st, n + 1) }
            (4, D(i), _) => { self.dat(db, x, b'C')?; self.c(24588, 32); PC(i) } (5, _, _) => { let n = self.dat(db, x, b'L')?; self.c(25933, 32); L(n.st, n.len) } (6, _, _) => { let n = self.dat(db, x, b'M')?; self.c(24623, 32); LP(n.st, n.len / 2) } (7, _, _) => { let n = self.dat(db, x, b'I')?; self.c(20744, 32); I(n.v) }
            (8, D(a), D(z)) => { let (p, q) = (self.n(db, a), self.n(db, z)); self.c(898148 + 27279 * p.size.min(q.size) as u64, 1); Bo(p.h == q.h) }
            (9, I(a), I(z)) => { self.c(43837, 1); Bo(a <= z) } (10, I(a), I(z)) => { self.c(45290, 1); Bo(a < z) } (14, I(a), I(z)) => { self.c(52333, 1); Bo(a == z) } (18, I(a), I(z)) => { self.c(101208, 2); I(a.saturating_add(z)) } (19, I(a), I(z)) => { self.c(101208, 2); I(a.saturating_sub(z)) }
            (11, I(t), L(s, n)) => { self.c(22151, 32); self.newd(db, b'C', t, s, n) } (12, L(s, n), _) => { self.c(33852, 32); self.newd(db, b'L', 0, s, n) } (13, I(t), _) => { self.c(15299, 32); self.newd(db, b'I', t, 0, 0) }
            (15, L(_, n), _) | (15, LP(_, n), _) => { self.c(74433, 32); Bo(n == 0) } (16, _, _) => { let n = self.dat(db, x, b'B')?; self.c(20142, 32); By(n.v as u32) } (17, By(a), By(z)) => { self.c(30623, 1); Bo(a == z) } (20, U, _) => { self.c(7243, 32); L(0, 0) }
            _ => return None,
        })
    }
    /// apply f to x with continuation k: the next state, or None on failure
    #[inline] fn app(&mut self, p: &P, db: &Db, f: V, x: V, k: u32) -> Option<S> {
        match f { V::Clo(l, e) => { let Op::Lam(s, b) = p.o[l as usize] else { unreachable!() }; let e = self.push(x, e, s); Some(S::Ev(b, e, k)) }
            V::Bi(g @ 21..=22, n, s) => if n == 2 { let (l, a) = (self.args[s as usize], self.args[s as usize + 1]); if g == 22 { self.c(76049, 1); return if let V::Bo(q) = l { Some(S::Ret(if q { a } else { x }, k)) } else { None } } self.c(132994, 32); match l { V::L(_, z) | V::LP(_, z) => Some(S::Ret(if z == 0 { a } else { x }, k)), _ => None } } else { let st = self.args.len() as u32; if n == 1 { let a = self.args[s as usize]; self.args.push(a) } self.args.push(x); Some(S::Ret(V::Bi(g, n + 1, st), k)) },
            V::Bi(b, n, s) => if n + 1 == AR[b as usize] { let r = if n == 1 { let a = self.args[s as usize]; self.bi(db, b, a, x)? } else { self.bi(db, b, x, V::U)? }; Some(S::Ret(r, k)) } else { self.args.push(x); Some(S::Ret(V::Bi(b, 1, self.args.len() as u32 - 1), k)) }, _ => None }
    }
    #[inline] pub fn pick(&self, db: &Db, s: V, n: u8) -> Option<(usize, u8, V, V)> {
        let r = match s { V::Bo(b) if n <= 2 => (b as i64, 0, V::U, V::U), V::I(i) => (i, 0, V::U, V::U), V::U if n == 1 => (0, 0, V::U, V::U), V::PC(d) if n == 1 => { let d = self.n(db, d); (0, 2, V::I(d.v), V::L(d.st, d.len)) } V::PM(a, b) if n == 1 => (0, 2, V::D(a), V::D(b)),
            V::L(s, l) if n <= 2 => if l > 0 { (0, 2, V::D(self.kid(db, s)), V::L(s + 1, l - 1)) } else { (1, 0, V::U, V::U) }, V::LP(s, l) if n <= 2 => if l > 0 { (0, 2, V::PM(self.kid(db, s), self.kid(db, s + 1)), V::LP(s + 2, l - 1)) } else { (1, 0, V::U, V::U) },
            V::K(t, s, l) if l <= 2 => (t as i64, l as u8, if l > 0 { self.args[s as usize] } else { V::U }, if l > 1 { self.args[s as usize + 1] } else { V::U }), _ => return None };
        if r.0 < 0 || r.0 >= n as i64 { None } else { Some((r.0 as usize, r.1, r.2, r.3)) }
    }
    /// runs until done, failed, or the first evaluation of a hole numbered `stop` or higher; lower holes are filled from h
    pub fn run(&mut self, p: &P, db: &Db, h: &[u32], stop: u8, mut st: S) -> Out {
        let lim = self.steps + MAXS;
        loop {
            match st {
                S::Ev(t, e, k) => {
                    let o = p.o[t as usize];
                    match o { Op::Hole(r) => { if r >= stop || h[r as usize] == u32::MAX { return Out::Hole(r, e, k) } st = S::Ev(h[r as usize], e, k); continue } Op::Err => return Out::Fail, _ => {} }
                    self.steps += 1; if self.steps > lim { return Out::Fail }
                    st = match o { Op::Var(s) => { let mut i = e; loop { let c = &self.env[i as usize]; if c.s == s { break S::Ret(c.v, k) } if i == 0 { return Out::Fail } i = c.up } } Op::Lam(..) => S::Ret(V::Clo(t, e), k), Op::Delay(..) => S::Ret(V::Del(t, e), k), Op::Raw(b) => S::Ret(V::Raw(b, FO[b as usize]), k), Op::Force(x) => { let k = self.frame(Fr::Force(k)); S::Ev(x, e, k) } Op::App(f, x) => { let k = self.frame(Fr::Arg(x, e, k)); S::Ev(f, e, k) }
                        Op::Case(s, b, n) => { let k = self.frame(Fr::Case(b, n, e, k)); S::Ev(s, e, k) } Op::Cons(t, b, n) => if n == 0 { S::Ret(V::K(t as u32, 0, 0), k) } else if n == 1 { let k = self.frame(Fr::Con1(t, k)); S::Ev(p.bl[b as usize], e, k) } else { let a = self.args.len() as u32; for _ in 0..n { self.args.push(V::U) } let k = self.frame(Fr::ConN(t, 0, n, b, e, a, k)); S::Ev(p.bl[b as usize], e, k) },
                        Op::Bi(b) => { self.steps += FO[b as usize] as u32; S::Ret(V::Bi(b, 0, 0), k) } Op::Con(v) => S::Ret(v, k), _ => unreachable!() };
                }
                S::Ret(v, k) => { let k0 = k; st = match self.fr[k0 as usize] {
                    Fr::Halt => return Out::Done(v), Fr::Force(k) => match v { V::Del(t, e) => { let Op::Delay(b) = p.o[t as usize] else { unreachable!() }; S::Ev(b, e, k) } V::Raw(b, n) => S::Ret(if n == 1 { V::Bi(b, 0, 0) } else { V::Raw(b, n - 1) }, k), _ => return Out::Fail }, Fr::Arg(x, e, k) => { let k = self.frame(Fr::Fun(v, k)); S::Ev(x, e, k) } Fr::Fun(f, k) => match self.app(p, db, f, v, k) { Some(s) => s, _ => return Out::Fail }, Fr::A1(x, k) => match self.app(p, db, v, x, k) { Some(s) => s, _ => return Out::Fail },
                    Fr::A2(x, y, k) => { let k = self.frame(Fr::A1(y, k)); match self.app(p, db, v, x, k) { Some(s) => s, _ => return Out::Fail } }
                    Fr::Case(b, n, e, k) => match self.pick(db, v, n) { None => return Out::Fail, Some((i, a, x, y)) => { let k = match a { 0 => k, 1 => self.frame(Fr::A1(x, k)), _ => self.frame(Fr::A2(x, y, k)) }; S::Ev(p.bl[b as usize + i], e, k) } },
                    Fr::ConN(t, i, n, b, e, a, k) => { let a2 = self.args.len() as u32; for j in 0..n as u32 { let x = if j == i as u32 { v } else { self.args[(a + j) as usize] }; self.args.push(x) } if i + 1 == n { S::Ret(V::K(t as u32, a2, n as u32), k) } else { let k = self.frame(Fr::ConN(t, i + 1, n, b, e, a2, k)); S::Ev(p.bl[(b + i as u32 + 1) as usize], e, k) } }
                    Fr::Con1(t, k) => { self.args.push(v); S::Ret(V::K(t as u32, self.args.len() as u32 - 1, 1), k) } } }
            }
        }
    }
    pub fn cons1(&mut self, t: u8, v: V) -> V { self.args.push(v); V::K(t as u32, self.args.len() as u32 - 1, 1) }
    pub fn cons2(&mut self, t: u8, v: V, w: V) -> V { self.args.push(v); self.args.push(w); V::K(t as u32, self.args.len() as u32 - 2, 2) }
    pub fn start(&mut self, root: u32, ctx: u32) -> S { self.reset(); let k = self.frame(Fr::A1(V::D(ctx), 0)); S::Ev(root, 0, k) }
    pub fn cost(&self) -> f64 { (100 + self.mem + 100 * (self.steps as u64 + 2)) as f64 * 0.0577 + (100 + self.cpu + 16000 * (self.steps as u64 + 2)) as f64 * 0.0000721 }
}
