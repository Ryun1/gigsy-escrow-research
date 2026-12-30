//! Costed evaluator over compiled terms. Checked against lab/uplc.py by check.py.
use crate::data::*; use crate::term::{self, K, N, T, AR, FO};
#[derive(Clone, Copy, Debug)]
pub enum V { D(u32), L(u32, u32), LP(u32, u32), PC(u32), PM(u32, u32), I(i64), Bo(bool), By(u32), U, Val(u32), K(u32, u32, u32), Clo(u32, u32), Del(u32, u32), Bi(u8, u8, u8, u32) }
#[derive(Clone, Copy)]
pub enum Op { Var(u32), Lam(u32), App(u32, u32), Case(u32, u32, u32), Constr(u32, u32, u32), Force(u32), Delay(u32), Bi(u8), Con(V), Nil, Err }
pub struct Code { pub ops: Vec<Op>, pub bl: Vec<u32>, pub root: u32 }
const DY: u32 = 1 << 31;
pub struct M { pub db: &'static Db, env: Vec<(V, u32)>, args: Vec<V>, dn: Vec<Dn>, dk: Vec<u32>, db_: Vec<Vec<u8>>, pub steps: u32, pub cpu: u64, pub mem: u64, pub max: u32, depth: u32, d1: u32 }
type R = Result<V, ()>;
pub fn compile(t: &T, db: &'static Db) -> Option<Code> {
    fn go(t: &T, sc: &mut Vec<u32>, c: &mut Code, db: &'static Db) -> Option<u32> {
        let o = match &t.n {
            N::V(x) => Op::Var(sc.iter().rev().position(|y| y == x)? as u32),
            N::L(x, b) => { sc.push(*x); let r = go(b, sc, c, db); sc.pop(); Op::Lam(r?) }
            N::A(f, x) => { let f = go(f, sc, c, db)?; Op::App(f, go(x, sc, c, db)?) }
            N::C(s, b) => { let s = go(s, sc, c, db)?; let mut v = vec![]; for x in b { v.push(go(x, sc, c, db)?) } let st = c.bl.len() as u32; c.bl.extend(&v); Op::Case(s, st, v.len() as u32) }
            N::S(i, b) => { let mut v = vec![]; for x in b { v.push(go(x, sc, c, db)?) } let st = c.bl.len() as u32; c.bl.extend(&v); Op::Constr(*i, st, v.len() as u32) }
            N::F(b) => Op::Force(go(b, sc, c, db)?), N::Z(b) => Op::Delay(go(b, sc, c, db)?), N::B(b) => Op::Bi(*b), N::E => Op::Err,
            N::K(k) => match k { K::I(n) => Op::Con(V::I(*n)), K::Y(y) => Op::Con(V::By(db.bytes.iter().position(|b| b == y)? as u32)), K::U => Op::Con(V::U), K::B(b) => Op::Con(V::Bo(*b)), K::Nil => Op::Con(V::L(0, 0)), K::D1 => Op::Con(V::D(u32::MAX)) },
        };
        c.ops.push(o); Some(c.ops.len() as u32 - 1)
    }
    let mut c = Code { ops: Vec::with_capacity(t.sz as usize), bl: vec![], root: 0 }; c.root = go(t, &mut vec![], &mut c, db)?; Some(c)
}
fn bl(n: u32) -> u64 { (32 - n.leading_zeros()) as u64 }
impl M {
    pub fn new(db: &'static Db) -> M { let d1 = db.n.iter().position(|n| n.k == b'L' && n.len == 2 && { let a = db.n[db.kids[n.st as usize] as usize]; let b = db.n[db.kids[n.st as usize + 1] as usize]; a.k == b'C' && a.v == 0 && a.len == 0 && b.k == b'C' && b.v == 1 && b.len == 0 }).unwrap() as u32; M { db, env: vec![], args: vec![], dn: vec![], dk: vec![], db_: vec![], steps: 0, cpu: 0, mem: 0, max: 6000, depth: 0, d1 } }
    #[inline] fn n(&self, i: u32) -> Dn { if i & DY != 0 { self.dn[(i ^ DY) as usize] } else { self.db.n[i as usize] } }
    #[inline] fn kid(&self, i: u32) -> u32 { if i & DY != 0 { self.dk[(i ^ DY) as usize] } else { self.db.kids[i as usize] } }
    fn by(&self, i: u32) -> &[u8] { if i & DY != 0 { &self.db_[(i ^ DY) as usize] } else { &self.db.bytes[i as usize] } }
    fn deq(&self, a: u32, b: u32) -> bool { if a == b { return true } if (a | b) & DY == 0 { return false } let (x, y) = (self.n(a), self.n(b)); x.k == y.k && x.v == y.v && x.len == y.len && (0..x.len).all(|i| self.deq(self.kid(x.st + i), self.kid(y.st + i))) }
    fn newd(&mut self, k: u8, v: i64, ks: Vec<u32>) -> V {
        let st = self.dk.len() as u32 | DY; let size = match k { b'I' => 5, b'B' => 4 + self.bsz(v as u32) as u32, _ => 4 + ks.iter().map(|&x| self.n(x).size).sum::<u32>() }; let nodes = 1 + ks.iter().map(|&x| self.n(x).nodes).sum::<u32>();
        let len = ks.len() as u32; self.dk.extend(ks); self.dn.push(Dn { k, v, st, len, size, nodes }); V::D((self.dn.len() as u32 - 1) | DY)
    }
    fn ser(&self, x: u32, o: &mut Vec<u8>) {
        fn hd(m: u8, v: u64, o: &mut Vec<u8>) { let m = m << 5; if v < 24 { o.push(m | v as u8) } else if v < 256 { o.push(m | 24); o.push(v as u8) } else if v < 65536 { o.push(m | 25); o.extend((v as u16).to_be_bytes()) } else if v < 1 << 32 { o.push(m | 26); o.extend((v as u32).to_be_bytes()) } else { o.push(m | 27); o.extend(v.to_be_bytes()) } }
        let n = self.n(x); let ls = |o: &mut Vec<u8>| if n.len == 0 { o.push(0x80) } else { o.push(0x9f); for i in 0..n.len { self.ser(self.kid(n.st + i), o) } o.push(0xff) };
        match n.k { b'I' => if n.v >= 0 { hd(0, n.v as u64, o) } else { hd(1, (-1 - n.v) as u64, o) },
            b'B' => { let b = self.by(n.v as u32); if b.len() <= 64 { hd(2, b.len() as u64, o); o.extend(b) } else { o.push(0x5f); for q in b.chunks(64) { hd(2, q.len() as u64, o); o.extend(q) } o.push(0xff) } }
            b'L' => ls(o), b'M' => { hd(5, n.len as u64 / 2, o); for i in 0..n.len { self.ser(self.kid(n.st + i), o) } }
            _ => { if (0..7).contains(&n.v) { hd(6, 121 + n.v as u64, o); ls(o) } else if (7..128).contains(&n.v) { hd(6, 1280 + n.v as u64 - 7, o); ls(o) } else { hd(6, 102, o); o.push(0x82); hd(0, n.v as u64, o); ls(o) } } }
    }
    fn bsz(&self, b: u32) -> u64 { let l = self.by(b).len() as u64; if l == 0 { 1 } else { (l - 1) / 8 + 1 } }
    #[inline] fn tick(&mut self) -> Result<(), ()> { self.steps += 1; if self.steps > self.max { Err(()) } else { Ok(()) } }
    #[inline] fn c(&mut self, c: u64, m: u64) { self.cpu += c; self.mem += m; }
    fn data(&self, x: V, k: u8) -> Result<Dn, ()> { if let V::D(i) = x { let n = self.n(i); if n.k == k { return Ok(n) } } Err(()) }
    fn builtin(&mut self, b: u8, a: &[V]) -> R {
        use V::*;
        Ok(match (b, a) {
            (0, [L(s, n)]) if *n > 0 => { self.c(83150, 32); D(self.kid(*s)) } (0, [LP(s, n)]) if *n > 0 => { self.c(83150, 32); PM(self.kid(*s), self.kid(*s + 1)) }
            (1, [L(s, n)]) if *n > 0 => { self.c(81663, 32); L(s + 1, n - 1) } (1, [LP(s, n)]) if *n > 0 => { self.c(81663, 32); LP(s + 2, n - 1) }
            (2, [D(i)]) => { self.data(a[0], b'C')?; self.c(24588, 32); PC(*i) } (3, [_]) => { let n = self.data(a[0], b'L')?; self.c(25933, 32); L(n.st, n.len) }
            (4, [_]) => { let n = self.data(a[0], b'I')?; self.c(20744, 32); I(n.v) } (5, [_]) => { let n = self.data(a[0], b'B')?; self.c(20142, 32); By(n.v as u32) }
            (6, [D(x), D(y)]) => { let s = self.n(*x).size.min(self.n(*y).size) as u64; self.c(898148 + 27279 * s, 1); Bo(self.deq(*x, *y)) }
            (7, [I(k), L(s, n)]) => { self.c(116711 + 1957 * k.unsigned_abs().min(1 << 40), 4); let d = (*k).clamp(0, *n as i64) as u32; L(s + d, n - d) } (7, [I(k), LP(s, n)]) => { self.c(116711 + 1957 * k.unsigned_abs().min(1 << 40), 4); let d = (*k).clamp(0, *n as i64) as u32; LP(s + 2 * d, n - d) }
            (8, [By(x), By(y), Val(m)]) => {
                let n = self.n(*m); let (x, y) = (self.by(*x).to_vec(), self.by(*y).to_vec()); let mut pols: Vec<u32> = vec![]; let mut best = 0u32; let mut r = 0;
                for i in 0..n.len / 2 { let p = self.n(self.kid(n.st + 2 * i)).v as u32; let q = self.n(self.kid(n.st + 2 * i + 1)); if q.len > 0 { if !pols.contains(&p) { pols.push(p) } best = best.max(q.len / 2); if self.by(p) == &x[..] { for j in 0..q.len / 2 { if self.by(self.n(self.kid(q.st + 2 * j)).v as u32) == &y[..] { r = self.n(self.kid(q.st + 2 * j + 1)).v } } } } }
                let d = bl(pols.len() as u32) + bl(best); self.c(219951 + 9444 * d, 1); I(r) }
            (9, [D(i)]) => { let n = self.data(a[0], b'M')?; for j in 0..n.len / 2 { if self.n(self.kid(n.st + 2 * j)).k != b'B' { return Err(()) } let q = self.n(self.kid(n.st + 2 * j + 1)); if q.k != b'M' { return Err(()) } for l in 0..q.len / 2 { if self.n(self.kid(q.st + 2 * l)).k != b'B' || self.n(self.kid(q.st + 2 * l + 1)).k != b'I' { return Err(()) } } } let s = n.nodes as u64; self.c(1000 + 95933 * s + s * s, 1 + 11 * s); Val(*i) }
            (10, [I(x), I(y)]) => { self.c(43285 + 552, 1); Bo(x <= y) } (11, [I(x), I(y)]) => { self.c(44749 + 541, 1); Bo(x < y) } (12, [I(x), I(y)]) => { self.c(51775 + 558, 1); Bo(x == y) }
            (13, [L(s, n)]) => { self.c(33852, 32); let k = (0..*n).map(|i| self.kid(s + i)).collect(); self.newd(b'L', 0, k) } (14, [I(x)]) => { self.c(15299, 32); self.newd(b'I', *x, vec![]) } (15, [By(x)]) => { self.c(11183, 32); self.newd(b'B', *x as i64, vec![]) }
            (16, [I(x), L(s, n)]) => { self.c(22151, 32); let k = (0..*n).map(|i| self.kid(s + i)).collect(); self.newd(b'C', *x, k) }
            (17, [D(x), L(s, n)]) => { self.c(72362, 32); let k: Vec<u32> = std::iter::once(*x).chain((0..*n).map(|i| self.kid(s + i))).collect(); let st = self.dk.len() as u32 | DY; let l = k.len() as u32; self.dk.extend(k); L(st, l) }
            (18, [PC(i)]) => { self.c(141895, 32); I(self.n(*i).v) } (18, [PM(k, _)]) => { self.c(141895, 32); D(*k) } (19, [PC(i)]) => { self.c(141992, 32); let n = self.n(*i); L(n.st, n.len) } (19, [PM(_, y)]) => { self.c(141992, 32); D(*y) }
            (20, [L(_, n)]) | (20, [LP(_, n)]) => { self.c(74433, 32); Bo(*n == 0) }
            (21, [By(x), By(y)]) => { let c = if self.by(*x).len() == self.by(*y).len() { 28755 + 75 * self.bsz(*x) } else { 30623 }; self.c(c, 1); Bo(self.by(*x) == self.by(*y)) }
            (22, [U, y]) => { self.c(61462, 4); *y } (23, [Bo(x), p, q]) => { self.c(76049, 1); if *x { *p } else { *q } } (24, [L(_, n), p, q]) | (24, [LP(_, n), p, q]) => { self.c(132994, 32); if *n > 0 { *q } else { *p } }
            (25, [_]) => { let n = self.data(a[0], b'M')?; self.c(24623, 32); LP(n.st, n.len / 2) } (26, [I(x), I(y)]) => { self.c(101208, 2); I(x.saturating_add(*y)) } (27, [I(x), I(y)]) => { self.c(101208, 2); I(x.saturating_sub(*y)) }
            (28, [By(x), By(y)]) => { let c = 28999 + 74 * self.bsz(*x).min(self.bsz(*y)); self.c(c, 1); Bo(self.by(*x) <= self.by(*y)) } (29, [By(x), By(y)]) => { let c = 28999 + 74 * self.bsz(*x).min(self.bsz(*y)); self.c(c, 1); Bo(self.by(*x) < self.by(*y)) }
            (31, [D(x)]) => { let mut o = vec![]; self.ser(*x, &mut o); self.c(1159724 + 392670 * self.n(*x).size as u64 / 100, 4); self.db_.push(o); By((self.db_.len() as u32 - 1) | DY) }
            (30, [_]) => { self.c(7243, 32); L(0, 0) } _ => return Err(()),
        })
    }
    #[inline] fn apply(&mut self, c: &Code, f: V, x: V) -> R {
        match f {
            V::Clo(b, e) => { self.env.push((x, e)); let e = self.env.len() as u32 - 1; self.ev(c, b, e) }
            V::Bi(b, fo, n, st) => { if fo != 0 { return Err(()) }
                if n + 1 == AR[b as usize] { let mut a = [V::U; 3]; for i in 0..n as usize { a[i] = self.args[st as usize + i] } a[n as usize] = x; self.builtin(b, &a[..n as usize + 1]) }
                else { let s = self.args.len() as u32; for i in 0..n as u32 { let z = self.args[(st + i) as usize]; self.args.push(z) } self.args.push(x); Ok(V::Bi(b, 0, n + 1, s)) } }
            _ => Err(()),
        }
    }
    fn ev(&mut self, c: &Code, t: u32, e: u32) -> R { self.depth += 1; if self.depth > 3000 { return Err(()) } let r = self.ev_(c, t, e); self.depth -= 1; r }
    fn ev_(&mut self, c: &Code, mut t: u32, mut e: u32) -> R {
        loop {
            let o = unsafe { *c.ops.get_unchecked(t as usize) };
            if let Op::Err = o { return Err(()) }
            self.tick()?;
            match o {
                Op::Var(n) => { let mut i = e; unsafe { for _ in 0..n { i = self.env.get_unchecked(i as usize).1 } return Ok(self.env.get_unchecked(i as usize).0) } }
                Op::Lam(b) => return Ok(V::Clo(b, e)), Op::Delay(b) => return Ok(V::Del(b, e)),
                Op::Con(V::D(u32::MAX)) => return Ok(V::D(self.d1)), Op::Con(v) => return Ok(v), Op::Nil => return Ok(V::L(0, 0)),
                Op::Bi(b) => { self.steps += FO[b as usize] as u32; return Ok(V::Bi(b, 0, 0, 0)) }
                Op::App(f, x) => { let f = self.ev(c, f, e)?; let x = self.ev(c, x, e)?; if let V::Clo(b, n) = f { self.env.push((x, n)); e = self.env.len() as u32 - 1; t = b; continue } return self.apply(c, f, x) }
                Op::Force(b) => match self.ev(c, b, e)? { V::Del(b, n) => { t = b; e = n } _ => return Err(()) },
                Op::Constr(i, s, n) => { let mut v = Vec::with_capacity(n as usize); for j in 0..n { v.push(self.ev(c, c.bl[(s + j) as usize], e)?) } let st = self.args.len() as u32; self.args.extend(v); return Ok(V::K(i, st, n)) }
                Op::Case(s, st, n) => {
                    let s = self.ev(c, s, e)?; let (i, a): (i64, [Option<V>; 2]) = match s {
                        V::Bo(b) if n <= 2 => (b as i64, [None; 2]), V::I(k) => (k, [None; 2]), V::U if n == 1 => (0, [None; 2]),
                        V::PC(d) if n == 1 => { let d = self.n(d); (0, [Some(V::I(d.v)), Some(V::L(d.st, d.len))]) } V::PM(x, y) if n == 1 => (0, [Some(V::D(x)), Some(V::D(y))]),
                        V::L(s, l) if n <= 2 => if l > 0 { (0, [Some(V::D(self.kid(s))), Some(V::L(s + 1, l - 1))]) } else { (1, [None; 2]) },
                        V::LP(s, l) if n <= 2 => if l > 0 { (0, [Some(V::PM(self.kid(s), self.kid(s + 1))), Some(V::LP(s + 2, l - 1))]) } else { (1, [None; 2]) },
                        V::K(i, s, l) => { if i >= n { return Err(()) } let mut r = self.ev(c, c.bl[(st + i) as usize], e)?; for j in 0..l { let x = self.args[(s + j) as usize]; r = self.apply(c, r, x)? } return Ok(r) }
                        _ => return Err(()) };
                    if i < 0 || i >= n as i64 { return Err(()) } let b = c.bl[st as usize + i as usize];
                    match a { [None, _] => { t = b } [Some(x), Some(y)] => { let f = self.ev(c, b, e)?; let g = self.apply(c, f, x)?; if let V::Clo(b, n) = g { self.env.push((y, n)); e = self.env.len() as u32 - 1; t = b } else { return self.apply(c, g, y) } } _ => unreachable!() }
                }
                Op::Err => unreachable!(),
            }
        }
    }
    /// true when the script returns unit for this context; self.cost() is then its price
    pub fn run(&mut self, c: &Code, ctx: u32) -> bool {
        self.env.clear(); self.args.clear(); self.dn.clear(); self.dk.clear(); self.db_.clear(); self.steps = 0; self.cpu = 0; self.mem = 0; self.depth = 0;
        self.env.push((V::U, 0));
        let f = match self.ev(c, c.root, 0) { Ok(f) => f, _ => return false };
        matches!(self.apply(c, f, V::D(ctx)), Ok(V::U))
    }
    pub fn cost(&self) -> f64 { (100 + self.mem + 100 * (self.steps as u64 + 2)) as f64 * 0.0577 + (100 + self.cpu + 16000 * (self.steps as u64 + 2)) as f64 * 0.0000721 }
}
#[allow(dead_code)] pub fn unused(t: &T) -> usize { term::free(t).len() }
