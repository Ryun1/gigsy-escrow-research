//! The world the search runs in: 22 symbolic transactions (4 good, 18 bad), values shared by number, and vectors of values: what a term is worth in each of them.
use std::{collections::HashMap, hash::{BuildHasherDefault, Hasher}};
#[derive(Default, Clone)] pub struct Fx(u64);
impl Hasher for Fx {
    fn finish(&self) -> u64 { self.0 }
    fn write(&mut self, b: &[u8]) { for c in b.chunks(8) { let mut x = [0u8; 8]; x[..c.len()].copy_from_slice(c); self.write_u64(u64::from_le_bytes(x)) } }
    fn write_u64(&mut self, x: u64) { self.0 = (self.0.rotate_left(5) ^ x).wrapping_mul(0x517cc1b727220a95) }
    fn write_u32(&mut self, x: u32) { self.write_u64(x as u64) } fn write_u16(&mut self, x: u16) { self.write_u64(x as u64) } fn write_u8(&mut self, x: u8) { self.write_u64(x as u64) }
    fn write_usize(&mut self, x: usize) { self.write_u64(x as u64) }
}
pub type Map<K, V> = HashMap<K, V, BuildHasherDefault<Fx>>;
pub type V = u16; pub type Id = u32;
/// Data: C I B L M. Machine values: Vl list of Data, Vm list of pairs, Vq a pair of Data, Pr an opened record, Int, Bool. Ref: a list or Data that nothing left to do has a use for.
#[derive(Clone, PartialEq, Eq, Hash, Debug)] pub enum N { Dead, Ref, C(u8, Vec<V>), I(i32), B(u16), L(Vec<V>), M(Vec<(V, V)>), Vl(Vec<V>), Vm(Vec<(V, V)>), Vq(V, V), Pr(u8, V), Int(i32), Bool(bool) }
#[derive(Clone, Copy, PartialEq, Eq, Hash, Debug)] pub enum Op { Hd, Tl, UnC, UnL, UnM, UnI, Tag, Fs, Drop(u8), DropTag, Null }
pub const NS: usize = 22;
pub const GA: u32 = 3; pub const GR: u32 = 12; pub const GOOD: u32 = 15; pub const ALL: u32 = (1 << NS) - 1;
// the bad ones
macro_rules! bads { ($($n:ident $i:expr),*) => { $(pub const $n: u32 = 1 << $i;)* pub const BADNAMES: &[(&str, u32)] = &[$((stringify!($n), 1 << $i)),*]; } }
bads!(A1 0, A2 1, R1 2, R2 3, NOSIGA 4, SELF 5, SCRIPT 6, SCRIPTH 7, EXTRA 8, T1WH 9, T1KWH 10, T1WX 11, T1W 12, T2W 13, T2WD 14, T2 15, TWORED 16, NOPAY 17, EARLY 18, NOSTART 19, NOSIGR 20, T0 21);
macro_rules! roles { ($($n:ident)*) => { roles!(@ 0usize; $($n)*); pub const ROLES: &[&str] = &[$(stringify!($n)),*]; }; (@ $i:expr; $n:ident $($r:ident)*) => { pub const $n: usize = $i; roles!(@ $i + 1; $($r)*); }; (@ $i:expr;) => { pub const NR: usize = $i; } }
roles!(CTX TX CRL RED MORE INFO OWN OPTL SOME DAT C DL D INS TXR OUTS G GT SIGS RD RANGE LOW BND CL S T FS W EX CR K CF KEY MAP TAIL OO VAL NIL);
pub fn m(r: usize) -> u64 { 1 << r }
pub struct World { pub nodes: Vec<N>, map: HashMap<N, V>, pub vecs: Vec<[V; NS]>, pub quad: Vec<u32>, qmap: Map<[V; 4], u32>, vmap: Map<[V; NS], Id>, rcache: Map<(Id, u32), Id>, ocache: Map<(Id, Op), Id>, pub role: [Id; NR], desc: Map<(V, u8), u64>, pub sizes: Vec<i64> }
pub const NOPE: Id = 0;
impl World {
    pub fn node(&mut self, n: N) -> V { if let Some(&v) = self.map.get(&n) { return v; } let v = self.nodes.len() as V;
        let s = match &n { N::C(_, x) | N::L(x) => 4 + x.iter().map(|&y| self.sizes[y as usize]).sum::<i64>(), N::M(x) => 4 + x.iter().map(|&(a, b)| self.sizes[a as usize] + self.sizes[b as usize]).sum::<i64>(), N::I(_) => 5, N::B(_) => 8, _ => 0 };
        self.sizes.push(s); self.nodes.push(n.clone()); self.map.insert(n, v); v }
    pub fn vec(&mut self, v: [V; NS]) -> Id { if let Some(&i) = self.vmap.get(&v) { return i; } let i = self.vecs.len(); assert!(i < 60_000_000, "too many vectors"); self.vecs.push(v); self.vmap.insert(v, i as Id); let n = self.qmap.len() as u32; let q = *self.qmap.entry([v[0], v[1], v[2], v[3]]).or_insert(n); self.quad.push(q); i as Id }
    pub fn cut(&mut self, v: Id, live: u32) -> Id { if let Some(&r) = self.rcache.get(&(v, live)) { return r; } let mut x = self.vecs[v as usize]; for s in 0..NS { if live >> s & 1 == 0 { x[s] = 0; } } let r = self.vec(x); self.rcache.insert((v, live), r); r }
    pub fn support(&self, v: Id) -> u32 { let x = &self.vecs[v as usize]; (0..NS).fold(0, |a, s| a | ((x[s] != 0) as u32) << s) }
    pub fn op1(&mut self, o: Op, v: V) -> V {
        let r = match (o, &self.nodes[v as usize]) {
            (Op::Hd, N::Vl(l)) if !l.is_empty() => return l[0], (Op::Hd, N::Vm(l)) if !l.is_empty() => N::Vq(l[0].0, l[0].1),
            (Op::Tl, N::Vl(l)) if !l.is_empty() => N::Vl(l[1..].to_vec()), (Op::Tl, N::Vm(l)) if !l.is_empty() => if l.len() == 1 { N::Vl(vec![]) } else { N::Vm(l[1..].to_vec()) },
            (Op::UnC, N::C(t, f)) => { let (t, f) = (*t, f.clone()); let l = self.node(N::Vl(f)); N::Pr(t, l) }
            (Op::UnL, N::L(l)) => N::Vl(l.clone()), (Op::UnM, N::M(l)) => N::Vm(l.clone()), (Op::UnI, N::I(i)) => N::Int(*i),
            (Op::Tag, N::Pr(t, _)) => N::Int(*t as i32), (Op::Fs, N::Pr(_, f)) => return *f,
            (Op::Drop(k), N::Vl(l)) => N::Vl(l[(k as usize).min(l.len())..].to_vec()),
            (Op::DropTag, N::Pr(t, f)) => { let (t, f) = (*t, *f); return self.op1(Op::Drop(t), f); }
            (Op::Null, N::Vl(l)) => N::Bool(l.is_empty()), (Op::Null, N::Vm(l)) => N::Bool(l.is_empty()),
            _ => return 0 }; self.node(r) }
    /// the operation in every transaction at once; NOPE if a good one fails
    pub fn op(&mut self, o: Op, v: Id) -> Id { if let Some(&r) = self.ocache.get(&(v, o)) { return r; } let x = self.vecs[v as usize]; let mut y = [0; NS]; let mut bad = false;
        for s in 0..NS { if x[s] != 0 { y[s] = self.op1(o, x[s]); if y[s] == 0 && s < 4 { bad = true; } } } let r = if bad { NOPE } else { self.vec(y) }; self.ocache.insert((v, o), r); r }
    pub fn lax(&mut self, o: Op, v: Id) -> Id { let x = self.vecs[v as usize]; let mut y = [0; NS]; for s in 0..NS { if x[s] != 0 { y[s] = self.op1(o, x[s]); } } self.vec(y) }
    pub fn n(&self, v: V) -> &N { &self.nodes[v as usize] }
    pub fn at(&self, v: Id, s: usize) -> V { self.vecs[v as usize][s] }
    /// the first good transaction it has a value in
    pub fn rep(&self, v: Id) -> V { let x = &self.vecs[v as usize]; *x[..4].iter().find(|&&y| y != 0).unwrap_or(&0) }
    pub fn same(&mut self, n: N, live: u32) -> Id { let v = self.node(n); let mut x = [0; NS]; for s in 0..NS { if live >> s & 1 == 1 { x[s] = v; } } self.vec(x) }
    /// the roles that can be got out of a value (tags and empty lists count only as themselves)
    pub fn roles_in(&mut self, v: V, s: usize) -> u64 { if v <= 1 { return 0; } if let Some(&r) = self.desc.get(&(v, s as u8)) { return r; }
        let mut r = 0; for i in 0..NR { if self.vecs[self.role[i] as usize][s] == v { r |= m(i); } }
        for o in [Op::Hd, Op::Tl, Op::UnC, Op::UnL, Op::UnM, Op::UnI, Op::Fs] { let y = self.op1(o, v); if y != 0 && *self.n(y) != N::Vl(vec![]) { let x = self.roles_in(y, s); r |= x & !(m(T) | m(K)); } }
        self.desc.insert((v, s as u8), r); r }
    pub fn show(&self, v: V) -> String { match self.n(v) { N::Dead => "-".into(), N::Ref => "ref".into(), N::C(t, f) => format!("C{t}({})", f.iter().map(|&x| self.show(x)).collect::<Vec<_>>().join(",")), N::I(i) => format!("{i}"), N::B(i) => format!("#{i}"), N::L(l) => format!("L[{}]", l.len()), N::M(l) => format!("M[{}]", l.len()),
        N::Vl(l) => format!("[{}]", if l.len() > 3 { format!("{}..", l.len()) } else { l.iter().map(|&x| self.show(x)).collect::<Vec<_>>().join(",") }), N::Vm(l) => format!("m[{}]", l.len()), N::Vq(..) => "pair".into(), N::Pr(t, _) => format!("<{t},..>"), N::Int(i) => format!("{i}i"), N::Bool(b) => format!("{b}") } }
    pub fn name(&mut self, v: Id) -> String { let live = self.support(v); let good = live & GOOD; let mut best = None;
        for (mask, sfx) in [(GOOD, ""), (GA, "a"), (GR, "r")] { if good & mask == 0 || (sfx != "" && good & !mask != 0) { continue; } for r in 0..NR { let x = self.role[r]; let x = self.cut(x, live & if good & GA != 0 && good & GR != 0 { ALL } else { ALL }); if x == v { best = Some(ROLES[r].to_lowercase()); break; } } if best.is_some() { break; } }
        if let Some(b) = best { return b; }
        // by the good ones alone, then a path each
        let f = |w: &World, s: usize| -> String { let y = w.at(v, s); if y == 0 { return "".into(); } for r in 0..NR { if w.at(w.role[r], s) == y { return ROLES[r].to_lowercase(); } } w.show(y) };
        let a = if live & A1 != 0 { f(self, 0) } else { f(self, 1) }; let r = if live & R1 != 0 { f(self, 2) } else { f(self, 3) }; if a.is_empty() { r } else if r.is_empty() || a == r { a } else { format!("{a}|{r}") } }
    pub fn new() -> World {
        let mut w = World { nodes: vec![], map: HashMap::new(), vecs: vec![], quad: vec![], qmap: Map::default(), vmap: Map::default(), rcache: Map::default(), ocache: Map::default(), role: [0; NR], desc: Map::default(), sizes: vec![] };
        w.node(N::Dead); w.node(N::Ref); w.vec([0; NS]);
        let mut ctxs = [0; NS];
        for s in 0..NS { ctxs[s] = w.scenario(1 << s); }
        let c = w.vec(ctxs); let role = w.roles(c); w.role = role; w
    }
    fn scenario(&mut self, b: u32) -> V {
        let refund = b & (GR | EARLY | NOSTART | NOSIGR) != 0; let rich = b & (T1W | T2W | T2WD | T2 | T0) != 0; // rich: pays and is late enough, only the redeemer is wrong
        let c = |w: &mut World, t: u8, f: Vec<V>| w.node(N::C(t, f)); let at = |w: &mut World, i: u16| w.node(N::B(i)); let int = |w: &mut World, i: i32| w.node(N::I(i)); let list = |w: &mut World, l: Vec<V>| w.node(N::L(l)); let mp = |w: &mut World, l: Vec<(V, V)>| w.node(N::M(l));
        let second = b & (A2 | R2) != 0; // the other good ones: everything in another place
        let creator = at(self, 1); let dl = int(self, 100); let none = c(self, 1, vec![]); let nod = c(self, 0, vec![]);
        let id = at(self, 2); let ix = int(self, 900); let own = c(self, 0, vec![id, ix]); let val = at(self, 4); let dat = c(self, 0, vec![creator, dl]);
        let sh = at(self, 3); let scr = c(self, 1, vec![sh]); let sst = at(self, if second { 24 } else { 26 }); let saddr = c(self, 0, vec![scr, sst]); let slot = c(self, 2, vec![dat]); let rs = { let x = at(self, if second { 5 } else { 6 }); c(self, 0, vec![x]) }; let oo = c(self, 0, vec![saddr, val, slot, rs]);
        let ours = c(self, 0, vec![own, oo]);
        let id2 = at(self, 10); let ix2 = int(self, 901); let r2 = c(self, 0, vec![id2, ix2]); let k2 = at(self, 12); let cr2 = c(self, 0, vec![k2]); let st2 = at(self, 13); let ad2 = c(self, 0, vec![cr2, st2]); let v2 = at(self, 11); let rs2 = { let x = at(self, if second { 15 } else { 17 }); c(self, 0, vec![x]) }; let ds2 = { let x = at(self, if second { 16 } else { 18 }); c(self, 1, vec![x]) }; let out2 = c(self, 0, vec![ad2, v2, ds2, rs2]); let other = c(self, 0, vec![r2, out2]);
        let v3 = at(self, 14); let out3 = c(self, 0, vec![ad2, v3, ds2, rs2]);
        let v4 = at(self, 19); let k4 = at(self, 27); let cr4 = c(self, 0, vec![k4]); let ad4 = c(self, 0, vec![cr4, st2]); let out4 = c(self, 0, vec![ad4, v4, ds2, rs2]);
        let ins = if second { vec![other, ours] } else { vec![ours, other] }; let ins = list(self, ins);
        let h = at(self, 20); let x = at(self, 21); let wk = if b & SELF != 0 { creator } else { at(self, 22) }; let kt = if b & (SCRIPT | SCRIPTH | T1KWH) != 0 { 1 } else { 0 }; let wc = c(self, kt, vec![wk]); let stake = at(self, if second { 25 } else { 23 }); let win = c(self, 0, vec![wc, stake]);
        let red = if b & (GR | EARLY | NOSTART | NOSIGR) != 0 { c(self, 1, vec![]) } else { match b { T0 => c(self, 0, vec![]), T2 => c(self, 2, vec![]), EXTRA => c(self, 0, vec![win, x]), T1WH | T1KWH => c(self, 1, vec![win, h]), T1WX => c(self, 1, vec![win, x]), T1W => c(self, 1, vec![win]), T2W => c(self, 2, vec![win]), T2WD => c(self, 2, vec![win, x]), _ => c(self, 0, vec![win]) } };
        let slot = match b { SCRIPTH | T1WH | T1KWH => c(self, 1, vec![h]), T2WD => c(self, 2, vec![x]), _ => nod }; let pay = c(self, 0, vec![win, val, slot, none]);
        let outs = if refund || b & (NOPAY | T2 | T0) != 0 { vec![out3, out4] } else if second { vec![out3, pay] } else { vec![pay, out3] }; let outs = list(self, outs);
        let start = if refund && b & NOSTART == 0 || rich || b & A2 != 0 { let t = int(self, if b == EARLY { 100 } else { 105 }); c(self, 1, vec![t]) } else { nod };
        let low = c(self, 0, vec![start, none]); let up = if second { let t = int(self, 500); let u = c(self, 1, vec![t]); c(self, 0, vec![u, nod]) } else { let u = c(self, 2, vec![]); c(self, 0, vec![u, none]) }; let range = c(self, 0, vec![low, up]);
        let sx = at(self, 30); let sigs = if b & (NOSIGA | NOSIGR) != 0 { vec![sx] } else if second { vec![sx, creator] } else { vec![creator] }; let sigs = list(self, sigs);
        let me = c(self, 1, vec![own]); let ot = c(self, 1, vec![r2]); let rx = at(self, 31); let rd = if b & (R2 | TWORED) != 0 { vec![(me, red), (ot, rx)] } else { vec![(me, red)] }; let rd = mp(self, rd);
        let mut f = vec![ins, at(self, 40), outs, int(self, 902), at(self, 41), at(self, 42), at(self, 43), range, sigs, rd]; for i in 44..50 { f.push(at(self, i)); } let tx = c(self, 0, f);
        let some = c(self, 0, vec![dat]); let info = c(self, 1, vec![own, some]); c(self, 0, vec![tx, red, info])
    }
    fn roles(&mut self, ctx: Id) -> [Id; NR] {
        use Op::*; let mut r = [0; NR]; let f = |w: &mut World, x: Id| { let p = w.lax(UnC, x); w.lax(Fs, p) };
        r[CTX] = ctx; let cf = f(self, ctx); r[TX] = self.lax(Hd, cf); r[CRL] = self.lax(Tl, cf); r[RED] = self.lax(Hd, r[CRL]); r[MORE] = self.lax(Tl, r[CRL]); r[INFO] = self.lax(Hd, r[MORE]); let x = f(self, r[INFO]); r[OWN] = self.lax(Hd, x); r[OPTL] = self.lax(Tl, x); r[SOME] = self.lax(Hd, r[OPTL]);
        let x = f(self, r[SOME]); r[DAT] = self.lax(Hd, x); let x = f(self, r[DAT]); r[C] = self.lax(Hd, x); r[DL] = self.lax(Tl, x); r[D] = self.lax(Hd, r[DL]); let x = f(self, r[TX]); r[INS] = self.lax(Hd, x); r[TXR] = self.lax(Tl, x); let x = self.lax(Tl, r[TXR]); r[OUTS] = self.lax(Hd, x);
        r[G] = self.lax(Drop(6), r[TXR]); r[GT] = self.lax(Tl, r[G]); r[SIGS] = self.lax(Hd, r[GT]); let x = self.lax(Tl, r[GT]); r[RD] = self.lax(Hd, x); r[RANGE] = self.lax(Hd, r[G]); let x = f(self, r[RANGE]); r[LOW] = self.lax(Hd, x); let x = f(self, r[LOW]); r[BND] = self.lax(Hd, x); r[CL] = self.lax(Tl, x); let x = f(self, r[BND]); r[S] = self.lax(Hd, x);
        let p = self.lax(UnC, r[RED]); r[T] = self.lax(Tag, p); r[FS] = self.lax(Fs, p); r[W] = self.lax(Hd, r[FS]); r[EX] = self.lax(Tl, r[FS]); let x = f(self, r[W]); r[CR] = self.lax(Hd, x); let p = self.lax(UnC, r[CR]); r[K] = self.lax(Tag, p); r[CF] = self.lax(Fs, p); r[KEY] = self.lax(Hd, r[CF]); r[MAP] = self.lax(UnM, r[RD]); r[TAIL] = self.lax(Tl, r[MAP]);
        let mut oo = [0; NS]; let ow = self.vecs[r[OWN] as usize]; let il = self.lax(UnL, r[INS]); for s in 0..NS { oo[s] = self.own_out(self.at(il, s), ow[s]); } r[OO] = self.vec(oo); let x = f(self, r[OO]); let x = self.lax(Tl, x); r[VAL] = self.lax(Hd, x); r[NIL] = self.same(N::Vl(vec![]), ALL); r
    }
    /// the output of the input whose reference it is
    pub fn own_out(&self, list: V, own: V) -> V { if let N::Vl(l) = self.n(list) { for &i in l { if let N::C(_, f) = self.n(i) { if f[0] == own { return f[1]; } } } } 0 }
}
