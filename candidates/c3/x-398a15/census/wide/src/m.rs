//! Interned ledger data, terms, and a CEK machine that can stop at a hole and be resumed there many times.
use std::collections::HashMap;
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum V { D(u32), L(u32, u32), LP(u32, u32), PC(u32), PM(u32, u32), I(i64), Bo(bool), U, By(u32), K(u32, u32, u32), Clo(u32, u32), Bi(u8, u8, u32), Val(u32), Err, Unk(u32), Ar(u32, u32) }
#[derive(Clone, Copy, Debug)]
pub enum Op { Var(u8), Lam(u8, u32), App(u32, u32), Case(u32, u32, u8), Cons(u8, u32, u8), Bi(u8), Con(V), Err, Hole(u8) }
#[derive(Default)]
pub struct P { pub o: Vec<Op>, pub bl: Vec<u32> }
#[derive(Clone, Copy)]
pub struct Dn { pub k: u8, pub v: i64, pub st: u32, pub len: u32, pub size: u32, pub h: u64 }
#[derive(Default)]
pub struct Db { pub n: Vec<Dn>, pub kids: Vec<u32>, pub by: Vec<Vec<u8>>, pub sha: Vec<u32>, pub scored: usize, bm: HashMap<Vec<u8>, u32>, nm: HashMap<(u8, i64, Vec<u32>), u32> }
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
        let s = std::fs::read_to_string(path).unwrap(); let mut it = s.lines(); let h: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); let mut map = vec![]; self.scored = h[2];
        for _ in 0..h[0] { let l = it.next().unwrap(); let k = l.as_bytes()[0]; let r = l[1..].trim();
            map.push(match k { b'I' => self.node(k, r.parse().unwrap(), vec![]), b'B' => { let b = (0..r.len() / 2).map(|i| u8::from_str_radix(&r[2 * i..2 * i + 2], 16).unwrap()).collect(); let v = self.bytes(b); self.node(k, v as i64, vec![]) }
                _ => { let mut w = r.split_whitespace(); let v = if k == b'C' { w.next().unwrap().parse().unwrap() } else { 0 }; let ks = w.map(|x| map[x.parse::<usize>().unwrap()]).collect(); self.node(k, v, ks) } }) }
        (0..h[1]).map(|_| { let w: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); G { want: w[0] == 1, runs: w[1..].iter().map(|&i| map[i]).collect() } }).collect()
    }
}
pub const BN: [&str; 51] = ["headList", "tailList", "dropList", "mkCons", "unConstrData", "unListData", "unMapData", "unIData", "equalsData", "lessThanEqualsInteger", "lessThanInteger", "constrData", "listData", "iData", "equalsInteger", "nullList", "unBData", "equalsByteString", "addInteger", "subtractInteger", "mkNilData", "chooseList", "ifThenElse", "sha2_256", "bData", "fstPair", "sndPair", "unValueData", "lookupCoin", "valueContains", "lessThanEqualsByteString", "lessThanByteString", "multiplyInteger", "divideInteger", "chooseUnit", "chooseData", "mapData", "mkPairData", "mkNilPairData", "listToArray", "indexArray", "lengthOfArray", "insertCoin", "unionValue", "scaleValue", "valueData", "quotientInteger", "remainderInteger", "modInteger", "lengthOfByteString", "indexByteString"];
pub const FO: [u8; 51] = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2, 1, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0];
pub const AR: [u8; 51] = [1, 1, 2, 2, 1, 1, 1, 1, 2, 2, 2, 2, 1, 1, 2, 1, 1, 2, 2, 2, 1, 3, 3, 1, 1, 1, 1, 1, 3, 2, 2, 2, 2, 2, 2, 6, 1, 2, 1, 1, 2, 1, 4, 2, 2, 1, 2, 2, 2, 1, 2];
#[derive(Clone, Copy)] pub struct Cell { pub v: V, pub up: u32, pub s: u8 }
#[derive(Clone, Copy)] pub enum Fr { Arg(u32, u32, u32), Fun(V, u32), Case(u32, u8, u32, u32), A1(V, u32), A2(V, V, u32), Con1(u8, u32), ConN(u8, u8, u8, u32, u32, u32, u32), Halt }
#[derive(Clone, Copy)] pub enum S { Ev(u32, u32, u32), Ret(V, u32) }
#[derive(Clone, Copy, Debug)] pub enum Out { Done(V), Fail, Hole(u8, u32, u32) }
const DY: u32 = 1 << 31;
#[derive(Clone, Copy)] pub struct Ck(usize, usize, usize, usize, usize);
pub struct Mc { pub env: Vec<Cell>, es: Vec<u64>, args: Vec<V>, dn: Vec<Dn>, dk: Vec<u32>, pub fr: Vec<Fr>, pub steps: u32, pub cpu: u64, pub mem: u64 }
pub const MAXS: u32 = 6000;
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
        match v { V::D(i) => mix(1, self.n(db, i).h), V::PC(i) => mix(2, self.n(db, i).h), V::PM(a, b) => mix(mix(3, self.n(db, a).h), self.n(db, b).h), V::I(i) => mix(4, i as u64), V::Bo(b) => mix(5, b as u64), V::U => 6, V::By(b) => mix(7, b as u64), V::Err => 8, V::Val(i) => mix(mix(15, self.n(db, i).h), 1), V::Unk(i) => mix(14, i as u64),
            V::L(s, n) => { let mut h = 9; for i in 0..n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h } V::LP(s, n) => { let mut h = 10; for i in 0..2 * n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h }
            V::Ar(s, n) => { let mut h = 16; for i in 0..n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h }
            V::K(t, s, n) => { let mut h = mix(11, t as u64); for i in 0..n { let a = self.args[(s + i) as usize]; h = mix(h, self.sig(db, a)) } h } V::Bi(b, n, s) => { let mut h = mix(12, b as u64); for i in 0..n as u32 { let a = self.args[(s + i) as usize]; h = mix(h, self.sig(db, a)) } h }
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
            (15, L(_, n), _) | (15, LP(_, n), _) => { self.c(74433, 32); Bo(n == 0) } (16, _, _) => { let n = self.dat(db, x, b'B')?; self.c(20142, 32); By(n.v as u32) } (17, By(a), By(z)) => { let (p, q) = (bsz(db, a), bsz(db, z)); self.c(if p == q { 28755 + 75 * p } else { 30623 }, 1); Bo(a == z) } (20, U, _) => { self.c(7243, 32); L(0, 0) }
            (23, By(a), _) => { let r = *db.sha.get(a as usize)?; if r == u32::MAX { return None } self.c(270652 + 22588 * bsz(db, a), 4); By(r) }
            (24, By(a), _) => { self.c(11183, 32); let v = self.newd(db, b'B', a as i64, 0, 0); if let D(i) = v { self.dn[(i ^ DY) as usize].size = 4 + bsz(db, a) as u32 } v }
            (25, PC(i), _) => { self.c(141895, 32); I(self.n(db, i).v) } (25, PM(k, _), _) => { self.c(141895, 32); D(k) } (26, PC(i), _) => { self.c(141992, 32); let n = self.n(db, i); L(n.st, n.len) } (26, PM(_, z), _) => { self.c(141992, 32); D(z) }
            (27, D(i), _) => { let v = self.val(db, i)?; let s = 1 + v.iter().fold((0u64, None), |(s, p), x| (s + 2 + if p == Some(x.0) { 0 } else { 2 }, Some(x.0))).0; self.c(1000 + 95933 * s + s * s, 1 + 11 * s); Val(i) }
            (29, Val(a), Val(z)) => { let (p, q) = (self.val(db, a)?, self.val(db, z)?); let (x, y) = (p.len() as u64, q.len() as u64); self.c(if x < y { VC[0] } else { VC[1] + VC[2] * x + VC[3] * y }, 1); if p.iter().chain(&q).any(|t| t.2 < 0) { return None } Bo(q.iter().all(|t| p.iter().find(|u| u.0 == t.0 && u.1 == t.1).map_or(0, |u| u.2) >= t.2)) }
            (30, By(a), By(z)) => { self.c(28999 + 74 * bsz(db, a).min(bsz(db, z)), 1); Bo(db.by[a as usize] <= db.by[z as usize]) } (31, By(a), By(z)) => { self.c(28999 + 74 * bsz(db, a).min(bsz(db, z)), 1); Bo(db.by[a as usize] < db.by[z as usize]) }
            (32, I(a), I(z)) => { self.c(90953, 2); I(a.checked_mul(z)?) } (33, I(a), I(z)) => { self.c(132341, 1); I({ let q = a.checked_div(z)?; if (a % z != 0) && ((a < 0) != (z < 0)) { q - 1 } else { q } }) }
            _ => return None,
        })
    }
    /// the builtins the original doesn't have (census)
    fn bw(&mut self, db: &Db, b: u8, a: &[V]) -> Option<V> {
        use V::*; let bl = |n: u64| (64 - n.leading_zeros()) as u64;
        Some(match (b, a) {
            (34, [U, y]) => { self.c(61462, 4); *y }
            (35, [D(i), c, m, l, z, y]) => { self.c(94375, 32); match self.n(db, *i).k { b'C' => *c, b'M' => *m, b'L' => *l, b'I' => *z, _ => *y } }
            (36, [LP(s, n)]) => { self.c(68246, 32); self.newd(db, b'M', 0, *s, 2 * n) }
            (37, [D(p), D(q)]) => { self.c(11546, 32); PM(*p, *q) } (38, [U]) => { self.c(7391, 32); LP(0, 0) }
            (39, [L(s, n)]) => { self.c(1000 + 24838 * *n as u64, 7 + *n as u64); Ar(*s, *n) }
            (40, [Ar(s, n), I(i)]) => { self.c(232010, 32); if *i < 0 || *i >= *n as i64 { return None } D(self.kid(db, s + *i as u32)) }
            (41, [Ar(_, n)]) => { self.c(231883, 10); I(*n as i64) }
            (42, [By(p), By(t), I(q), Val(v)]) => { let mut v = self.val(db, *v)?; let mut g: Vec<(u32, u64)> = vec![]; for t in &v { match g.last_mut() { Some(l) if l.0 == t.0 => l.1 += 1, _ => g.push((t.0, 1)) } } let d = if v.is_empty() { 0 } else { bl(g.len() as u64) + bl(g.iter().map(|x| x.1).max().unwrap()) }; self.c(356924 + 18413 * d, 45 + 21 * d); v.retain(|x| x.0 != *p || x.1 != *t); if *q != 0 { if db.by[*p as usize].len() > 32 || db.by[*t as usize].len() > 32 { return None } v.push((*p, *t, *q)) } self.mkval(db, v) }
            (43, [Val(x), Val(y)]) => { let (mut p, q) = (self.val(db, *x)?, self.val(db, *y)?); let (m, n) = (p.len() as u64, q.len() as u64); self.c(1000 + 172116 * m + 183150 * n + 6 * m * n, 24 + 21 * (m + n)); for t in q { match p.iter_mut().find(|u| u.0 == t.0 && u.1 == t.1) { Some(u) => u.2 = u.2.saturating_add(t.2), _ => p.push(t) } } p.retain(|x| x.2 != 0); self.mkval(db, p) }
            (44, [I(k), Val(x)]) => { let mut p = self.val(db, *x)?; let m = p.len() as u64; self.c(1000 + 277577 * m, 12 + 21 * m); for u in p.iter_mut() { u.2 = u.2.checked_mul(*k)? } p.retain(|x| x.2 != 0); self.mkval(db, p) }
            (45, [Val(x)]) => { let m = self.val(db, *x)?.len() as u64; self.c(1000 + 38159 * m, 2 + 22 * m); D(*x) }
            (46, [I(x), I(y)]) => { self.c(132341, 1); I(x.checked_div(*y)?) } (47, [I(x), I(y)]) => { self.c(132341, 1); I(x.checked_rem(*y)?) } (48, [I(x), I(y)]) => { self.c(132341, 1); if *y == 0 { return None } I(x.wrapping_rem(*y).wrapping_add(*y).wrapping_rem(*y)) }
            (49, [By(x)]) => { self.c(22100, 10); I(db.by[*x as usize].len() as i64) } (50, [By(x), I(i)]) => { self.c(13169, 4); if *i < 0 { return None } I(*db.by[*x as usize].get(*i as usize)? as i64) }
            _ => return None,
        })
    }
    /// a Value from (policy, name, amount), kept as its Data
    fn mkval(&mut self, db: &Db, mut v: Vec<(u32, u32, i64)>) -> V {
        v.sort_by(|x, y| (&db.by[x.0 as usize], &db.by[x.1 as usize]).cmp(&(&db.by[y.0 as usize], &db.by[y.1 as usize]))); let mut top = vec![]; let mut i = 0;
        let id = |v: V| if let V::D(i) = v { i } else { unreachable!() };
        while i < v.len() { let p = v[i].0; let mut in_ = vec![]; while i < v.len() && v[i].0 == p { let t = self.newb(db, v[i].1); let q = id(self.newd(db, b'I', v[i].2, 0, 0)); in_.push(t); in_.push(q); i += 1 } let s = self.dk.len() as u32 | DY; let n = in_.len() as u32; self.dk.extend(in_); let m = id(self.newd(db, b'M', 0, s, n)); let c = self.newb(db, p); top.push(c); top.push(m) }
        let s = self.dk.len() as u32 | DY; let n = top.len() as u32; self.dk.extend(top); V::Val(id(self.newd(db, b'M', 0, s, n)))
    }
    fn newb(&mut self, db: &Db, a: u32) -> u32 { let v = self.newd(db, b'B', a as i64, 0, 0); if let V::D(i) = v { self.dn[(i ^ DY) as usize].size = 4 + bsz(db, a) as u32; i } else { 0 } }
    /// a Value in the ledger's own form, as (policy, name, amount)
    fn val(&self, db: &Db, i: u32) -> Option<Vec<(u32, u32, i64)>> {
        let n = self.n(db, i); if n.k != b'M' { return None } let mut o = vec![]; let mut lp: Option<u32> = None;
        for j in 0..n.len / 2 { let p = self.n(db, self.kid(db, n.st + 2 * j)); let q = self.n(db, self.kid(db, n.st + 2 * j + 1)); if p.k != b'B' || q.k != b'M' || q.len == 0 || db.by[p.v as usize].len() > 32 { return None } let p = p.v as u32; if lp.map_or(false, |l| db.by[p as usize] <= db.by[l as usize]) { return None } lp = Some(p); let mut lt: Option<u32> = None;
            for l in 0..q.len / 2 { let t = self.n(db, self.kid(db, q.st + 2 * l)); let a = self.n(db, self.kid(db, q.st + 2 * l + 1)); if t.k != b'B' || a.k != b'I' || a.v == 0 || db.by[t.v as usize].len() > 32 { return None } let t = t.v as u32; if lt.map_or(false, |x| db.by[t as usize] <= db.by[x as usize]) { return None } lt = Some(t); o.push((p, t, a.v)) } }
        Some(o)
    }
    /// apply f to x with continuation k: the next state, or None on failure
    #[inline] fn app(&mut self, p: &P, db: &Db, f: V, x: V, k: u32) -> Option<S> {
        match f { V::Clo(l, e) => { let Op::Lam(s, b) = p.o[l as usize] else { unreachable!() }; let e = self.push(x, e, s); Some(S::Ev(b, e, k)) }
            V::Bi(21, n, s) => if n == 2 { let (l, a) = (self.args[s as usize], self.args[s as usize + 1]); self.c(132994, 32); match l { V::L(_, z) | V::LP(_, z) => Some(S::Ret(if z == 0 { a } else { x }, k)), _ => None } } else { let st = self.args.len() as u32; if n == 1 { let a = self.args[s as usize]; self.args.push(a) } self.args.push(x); Some(S::Ret(V::Bi(21, n + 1, st), k)) },
            V::Bi(22, n, s) => if n == 2 { let (l, a) = (self.args[s as usize], self.args[s as usize + 1]); self.c(76049, 1); match l { V::Bo(b) => Some(S::Ret(if b { a } else { x }, k)), _ => None } } else { let st = self.args.len() as u32; if n == 1 { let a = self.args[s as usize]; self.args.push(a) } self.args.push(x); Some(S::Ret(V::Bi(22, n + 1, st), k)) },
            V::Bi(28, n, s) => if n == 2 { let (a, b) = (self.args[s as usize], self.args[s as usize + 1]); match (a, b, x) { (V::By(a), V::By(b), V::Val(v)) => { let v = self.val(db, v)?; let mut c: Vec<(u32, u32)> = vec![]; for t in &v { match c.last_mut() { Some(l) if l.0 == t.0 => l.1 += 1, _ => c.push((t.0, 1)) } } let bl = |n: u32| (32 - n.leading_zeros()) as u64; let d = if v.is_empty() { 0 } else { bl(c.len() as u32) + bl(c.iter().map(|x| x.1).max().unwrap()) }; self.c(219951 + 9444 * d, 1); Some(S::Ret(V::I(v.iter().find(|t| t.0 == a && t.1 == b).map_or(0, |t| t.2)), k)) } _ => None } } else { let st = self.args.len() as u32; if n == 1 { let a = self.args[s as usize]; self.args.push(a) } self.args.push(x); Some(S::Ret(V::Bi(28, n + 1, st), k)) },
            V::Bi(b, n, s) if b >= 34 => { if n + 1 == AR[b as usize] { let mut a = [V::U; 6]; for i in 0..n as usize { a[i] = self.args[s as usize + i] } a[n as usize] = x; Some(S::Ret(self.bw(db, b, &a[..n as usize + 1])?, k)) } else { let st = self.args.len() as u32; for i in 0..n as u32 { let z = self.args[(s + i) as usize]; self.args.push(z) } self.args.push(x); Some(S::Ret(V::Bi(b, n + 1, st), k)) } }
            V::Bi(b, n, s) => if n + 1 == AR[b as usize] { let r = if n == 1 { let a = self.args[s as usize]; self.bi(db, b, a, x)? } else { self.bi(db, b, x, V::U)? }; Some(S::Ret(r, k)) } else { self.args.push(x); Some(S::Ret(V::Bi(b, 1, self.args.len() as u32 - 1), k)) }, _ => None }
    }
    #[inline] pub fn pick(&self, db: &Db, s: V, n: u8) -> Option<(usize, u8, V, V)> {
        let r = match s { V::Bo(b) if n <= 2 => (b as i64, 0, V::U, V::U), V::I(i) => (i, 0, V::U, V::U), V::U if n == 1 => (0, 0, V::U, V::U), V::PC(d) if n == 1 => { let d = self.n(db, d); (0, 2, V::I(d.v), V::L(d.st, d.len)) } V::PM(a, b) if n == 1 => (0, 2, V::D(a), V::D(b)),
            V::L(s, l) if n <= 2 => if l > 0 { (0, 2, V::D(self.kid(db, s)), V::L(s + 1, l - 1)) } else { (1, 0, V::U, V::U) }, V::LP(s, l) if n <= 2 => if l > 0 { (0, 2, V::PM(self.kid(db, s), self.kid(db, s + 1)), V::LP(s + 2, l - 1)) } else { (1, 0, V::U, V::U) },
            V::K(t, s, l) => (t as i64, l as u8, if l > 0 { self.args[s as usize] } else { V::U }, V::U), _ => return None };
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
                    st = match o { Op::Var(s) => { let mut i = e; loop { let c = &self.env[i as usize]; if c.s == s { break S::Ret(c.v, k) } if i == 0 { return Out::Fail } i = c.up } } Op::Lam(..) => S::Ret(V::Clo(t, e), k), Op::App(f, x) => { let k = self.frame(Fr::Arg(x, e, k)); S::Ev(f, e, k) }
                        Op::Case(s, b, n) => { let k = self.frame(Fr::Case(b, n, e, k)); S::Ev(s, e, k) } Op::Cons(t, b, n) => if n == 0 { S::Ret(V::K(t as u32, 0, 0), k) } else if n == 1 { let k = self.frame(Fr::Con1(t, k)); S::Ev(p.bl[b as usize], e, k) } else { let a = self.args.len() as u32; for _ in 0..n { self.args.push(V::U) } let k = self.frame(Fr::ConN(t, 0, n, b, e, a, k)); S::Ev(p.bl[b as usize], e, k) },
                        Op::Bi(b) => { self.steps += FO[b as usize] as u32; S::Ret(V::Bi(b, 0, 0), k) } Op::Con(v) => S::Ret(v, k), _ => unreachable!() };
                }
                S::Ret(v, k) => { let k0 = k; st = match self.fr[k0 as usize] {
                    Fr::Halt => return Out::Done(v), Fr::Arg(x, e, k) => { let k = self.frame(Fr::Fun(v, k)); S::Ev(x, e, k) } Fr::Fun(f, k) => match self.app(p, db, f, v, k) { Some(s) => s, _ => return Out::Fail }, Fr::A1(x, k) => match self.app(p, db, v, x, k) { Some(s) => s, _ => return Out::Fail },
                    Fr::A2(x, y, k) => { let k = self.frame(Fr::A1(y, k)); match self.app(p, db, v, x, k) { Some(s) => s, _ => return Out::Fail } }
                    Fr::Case(b, n, e, k) if matches!(v, V::K(_, _, l) if l > 1) => { let V::K(t, a, l) = v else { unreachable!() }; if t >= n as u32 { return Out::Fail } let mut k = k; for j in (0..l).rev() { let x = self.args[(a + j) as usize]; k = self.frame(Fr::A1(x, k)) } S::Ev(p.bl[(b + t) as usize], e, k) }
                    Fr::Case(b, n, e, k) => match self.pick(db, v, n) { None => return Out::Fail, Some((i, a, x, y)) => { let k = match a { 0 => k, 1 => self.frame(Fr::A1(x, k)), _ => self.frame(Fr::A2(x, y, k)) }; S::Ev(p.bl[b as usize + i], e, k) } },
                    Fr::ConN(t, i, n, b, e, a, k) => { self.args[(a + i as u32) as usize] = v; if i + 1 == n { S::Ret(V::K(t as u32, a, n as u32), k) } else { let k = self.frame(Fr::ConN(t, i + 1, n, b, e, a, k)); S::Ev(p.bl[(b + i as u32 + 1) as usize], e, k) } }
                    Fr::Con1(t, k) => { self.args.push(v); S::Ret(V::K(t as u32, self.args.len() as u32 - 1, 1), k) } } }
            }
        }
    }
    pub fn cons1(&mut self, t: u8, v: V) -> V { self.args.push(v); V::K(t as u32, self.args.len() as u32 - 1, 1) }
    pub fn start(&mut self, root: u32, ctx: u32) -> S { self.reset(); let k = self.frame(Fr::A1(V::D(ctx), 0)); S::Ev(root, 0, k) }
    pub fn cost(&self) -> f64 { (100 + self.mem + 100 * (self.steps as u64 + 2)) as f64 * 0.0577 + (100 + self.cpu + 16000 * (self.steps as u64 + 2)) as f64 * 0.0000721 }
}

fn bsz(db: &Db, b: u32) -> u64 { let l = db.by[b as usize].len() as u64; if l == 0 { 1 } else { (l - 1) / 8 + 1 } }
const VC: [u64; 4] = [213283, 618401, 1998, 28258];
impl Db {
    /// the SHA-256 of every byte string in the transactions, worked out once
    pub fn hashes(&mut self) { let n = self.by.len(); let mut r = vec![]; for i in 0..n { let h = sha256(&self.by[i]); r.push(self.bytes(h)) } r.resize(self.by.len(), u32::MAX); self.sha = r }
}
pub fn sha256(m: &[u8]) -> Vec<u8> {
    let mut p = vec![]; let mut x = 2u64; while p.len() < 64 { if (2..x).take_while(|d| d * d <= x).all(|d| x % d != 0) { p.push(x) } x += 1 }
    let root = |x: u64, c: bool| -> u32 { let (mut lo, mut hi) = (0u128, 1u128 << 37); while lo + 1 < hi { let z = (lo + hi) / 2; let (t, s) = if c { (z * z * z, 96) } else { (z * z, 64) }; if t <= (x as u128) << s { lo = z } else { hi = z } } lo as u32 };
    let k: Vec<u32> = p.iter().map(|&x| root(x, true)).collect(); let mut h: Vec<u32> = p[..8].iter().map(|&x| root(x, false)).collect();
    let mut b = m.to_vec(); b.push(128); while b.len() % 64 != 56 { b.push(0) } b.extend((m.len() as u64 * 8).to_be_bytes());
    for c in b.chunks(64) { let mut w: Vec<u32> = c.chunks(4).map(|x| u32::from_be_bytes([x[0], x[1], x[2], x[3]])).collect(); for i in 16..64 { let (a, z) = (w[i - 15], w[i - 2]); let s0 = a.rotate_right(7) ^ a.rotate_right(18) ^ a >> 3; let s1 = z.rotate_right(17) ^ z.rotate_right(19) ^ z >> 10; w.push(w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1)) }
        let mut v = h.clone(); for i in 0..64 { let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25); let ch = v[4] & v[5] ^ !v[4] & v[6]; let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(k[i]).wrapping_add(w[i]); let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22); let mj = v[0] & v[1] ^ v[0] & v[2] ^ v[1] & v[2]; let t2 = s0.wrapping_add(mj); v = vec![t1.wrapping_add(t2), v[0], v[1], v[2], v[3].wrapping_add(t1), v[4], v[5], v[6]] } for i in 0..8 { h[i] = h[i].wrapping_add(v[i]) } }
    h.iter().flat_map(|x| x.to_be_bytes()).collect()
}
impl Db {
    /// a Data constant from its CBOR
    pub fn cbor(&mut self, b: &[u8], p: &mut usize) -> u32 {
        fn head(b: &[u8], p: &mut usize) -> (u8, u64, bool) { let x = b[*p]; *p += 1; let i = x & 31; if i < 24 { return (x >> 5, i as u64, false) } if i == 31 { return (x >> 5, 0, true) } let n = 1usize << (i - 24); let mut v = 0u64; for _ in 0..n { v = v << 8 | b[*p] as u64; *p += 1 } (x >> 5, v, false) }
        let (k, n, open) = head(b, p);
        match k { 0 => self.node(b'I', n as i64, vec![]), 1 => self.node(b'I', -1 - n as i64, vec![]),
            2 => { let y = if open { let mut y = vec![]; while b[*p] != 255 { let (_, n, _) = head(b, p); y.extend(&b[*p..*p + n as usize]); *p += n as usize } *p += 1; y } else { let y = b[*p..*p + n as usize].to_vec(); *p += n as usize; y }; let v = self.bytes(y); self.node(b'B', v as i64, vec![]) }
            4 | 5 => { let mut v = vec![]; let m = if k == 5 { 2 * n } else { n }; if open { while b[*p] != 255 { v.push(self.cbor(b, p)) } *p += 1 } else { for _ in 0..m { v.push(self.cbor(b, p)) } } self.node(if k == 4 { b'L' } else { b'M' }, 0, v) }
            6 => { let (t, i) = if n == 102 { let _ = head(b, p); let (_, t, _) = head(b, p); (t as i64, self.cbor(b, p)) } else { (if n < 1280 { n as i64 - 121 } else { n as i64 - 1280 + 7 }, self.cbor(b, p)) }; let x = self.n[i as usize]; let v = self.kids[x.st as usize..(x.st + x.len) as usize].to_vec(); self.node(b'C', t, v) }
            _ => panic!("a Data constant this can't read") }
    }
}
