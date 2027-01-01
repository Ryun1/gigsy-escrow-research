//! core2: loop cores for two-of-three from nothing. A program with holes is run on the transactions; a hole is filled only when the run gets there (needed narrowing),
//! so every choice is checked at once by what it does. Everything filled in and every step run is priced, and a branch that can't come in under --under any more is cut.
//! core2 [START] --under S [--part I/N] [--secs X] [--junk J] [--nodes ..]   START: a program with holes ? (default: one hole). See ../memo.md.
//! K, S: the lists of keys and of signers (their openings are priced by open.txt, made by loopdp). T: the comparison.
use std::time::Instant;
const ST: f64 = 6.9236; const B: f64 = 5.5;
#[derive(Clone, Copy, PartialEq, Debug)] enum N { Hole, Var(u32), Lam(u32, u32), App(u32, u32), Cs1(u32, u32), Cs2(u32, u32, u32), Un, Er, K, S, Tst(u8, u32, u32), Ub(u32), Hd, Tl }
use N::*;
#[derive(Clone, Copy, PartialEq, Debug)] enum V { Clo(u32, u32, u32), Key(u8), Sig(u8), At(u8, bool), By(u8, bool), Bo(bool), U, H, L } // Clo(body, binder, env); Key(from), Sig(from); At(person, is a signer's cell)
#[derive(Clone, Copy)] enum F { Halt, Arg(u32, u32), Fun(V), Ap(V), C(u32, u32) }
const LET: u8 = 0; const NOLET: u8 = 1; const FLET: u8 = 2; const FNO: u8 = 3; const LARG: u8 = 4; const SCR: u8 = 5; const VO: u8 = 6; const VO2: u8 = 7; /* a name only; the second is the function of [a b] */ // where a node stands
#[derive(Clone, Copy)] struct Nd { n: N, pos: u8, up: u32, min: u8, open: u16 }
#[derive(Clone, Copy)] struct Env { up: u32, b: u32, v: V }
#[derive(Clone, Copy)] struct Kf { up: u32, d: u32, f: F }
#[derive(Clone, Copy)] struct St { sc: u32, run: f64, t3: i32, vk: u32, vs: u32, any: bool, s2: bool, ok: u8, steps: u32 }
#[derive(Clone, Copy)] enum M { E(u32, u32), R(V) }
/// kinds of values; a name keeps the kind it first got (on the runs that must open)
fn sort(v: V) -> u8 { match v { V::Clo(..) | V::H | V::L => 1, V::Key(_) => 2, V::Sig(_) => 3, V::At(_, false) => 4, V::At(_, true) => 5, V::By(_, false) => 6, V::By(_, true) => 7, V::Bo(_) => 8, V::U => 9 } }
struct W { so: Vec<u8>, trail: Vec<u32>, uses: Vec<u16>, free: bool, vfree: bool, n: Vec<Nd>, e: Vec<Env>, k: Vec<Kf>, bits: i32, mins: i32, pk: u8, ps: u8, pt: u8, tk: u8, nb: u32, acc: Vec<Vec<u8>>, refu: Vec<Vec<u8>>, open: Vec<f64>, front: Vec<Vec<(i32, f64)>>, under: f64, junk: u32, root: u32,
    count: u64, t0: Instant, secs: f64, out: bool, found: Vec<(f64, String)>, wrong: u64, wrongs: Vec<(f64, String)>, depth: u32, split: u32, part: (u64, u64), ctr: u64, maxt: u8, rich: bool, ub: bool, glue: f64, hist: Vec<u64>, eqd: u8, peek: u64, lets: u32, maxl: u32 }
fn w3(s: &St) -> i32 { match s.sc { 0 => if !s.any { 3 } else if !s.s2 { 2 } else { 1 }, 1 => s.s2 as i32, 2 => s.any as i32, _ => 0 } }
const TE: [f64; 2] = [9.0 * ST + 65.0 * 0.0577 + (29055.0 + 40284.0) * 0.0000721, 5.0 * ST + 0.0577 + 1116380.0 * 0.0000721]; // equalsByteString with both opened, equalsData
const TB: [i32; 2] = [73, 43]; const UBC: f64 = 2.0 * ST + 32.0 * 0.0577 + 20142.0 * 0.0000721; // [#unBData _] beyond the name in it: 15 bits, 2 steps
impl W {
    fn add(&mut self, n: N, pos: u8, up: u32, min: u8) -> u32 { self.n.push(Nd { n, pos, up, min, open: (n == Hole) as u16 }); self.mins += min as i32; self.n.len() as u32 - 1 }
    fn env(&self, mut e: u32, b: u32) -> V { while e != 0 { let x = &self.e[e as usize]; if x.b == b { return x.v } e = x.up } unreachable!() }
    fn push(&mut self, up: u32, f: F) -> u32 { let d = self.k[up as usize].d + if matches!(f, F::Arg(..) | F::C(..)) { 1 } else { 0 }; self.k.push(Kf { up, d, f }); self.k.len() as u32 - 1 }
    fn op(&self, k: u32, s: u32) -> f64 { self.open[(k.min(24) * 25 + s.min(24)) as usize] }
    /// at least this price for anything this state can become
    fn lb(&self, s: &St, k: u32) -> f64 {
        let b = self.bits + self.mins - 12 * (2 - self.pk as i32 - self.ps as i32) + if self.pt == 0 { TB[self.eqd as usize & 1].min(if self.eqd == 2 { 43 } else { 999 }) + 7 - 12 } else { 0 };
        let te = if self.pt > 0 || self.eqd < 2 { TE[self.tk as usize] } else { TE[0] }; let mut run = 0.0;
        if s.sc < 3 { let own = (2 - s.ok.count_ones() as i32).max(0) + 2 - s.sc as i32; let r = (8 - s.t3).max(own).max(0); let w = w3(s); run = r as f64 * te / 3.0; let g = (r - w).max(0) as f64 * self.glue * ST / 3.0; run += g.max(self.k[k as usize].d as f64 * ST * w as f64 / 3.0) }
        let (vk, vs) = (s.vk.max(3), s.vs.max(3)); let p = B * b as f64 + s.run + run + self.op(vk, vs); if p > self.under { p } else { self.price(b, s.run + run, vk, vs) - 93.5 } }
    /// the real price with whole bytes, at the best openings
    fn price(&self, b: i32, run: f64, vk: u32, vs: u32) -> f64 { let mut m = 1e9f64; for &(c, r) in &self.front[(vk.min(24) * 25 + vs.min(24)) as usize] { m = m.min(44.0 * ((b + c + 8) / 8) as f64 + 88.0 + r + run) } m }
    fn start(&mut self, sc: u32, mut s: St) { s.sc = sc; s.any = false; s.s2 = false; s.ok = 0; s.steps = 0; let (ne, nk) = (self.e.len(), self.k.len()); let nt = self.trail.len(); let mut k = 0; for _ in 0..self.junk { k = self.push(k, F::Ap(V::L)) } let r = self.root; self.go(M::E(r, 0), k, s); while self.trail.len() > nt { let b = self.trail.pop().unwrap(); self.so[b as usize] = 0 } self.e.truncate(ne); self.k.truncate(nk) }
    fn sigs(&self, sc: u32) -> &Vec<u8> { let a = self.acc.len() as u32; if sc < a { &self.acc[sc as usize] } else { &self.refu[(sc - a) as usize] } }
    fn step(&self, s: &mut St, c: f64) { let w = w3(s); s.run += c * w as f64 / 3.0; s.steps += 1 }
    fn go(&mut self, mut m: M, mut k: u32, mut s: St) {
        loop { if self.out { return }
            if s.sc < 3 { if self.lb(&s, k) > self.under { return } } else if s.steps > 500 { return }
            match m {
                M::E(n, e) => { let nd = self.n[n as usize].n; match nd {
                    Hole => return self.fill(n, e, k, s),
                    Var(b) => { self.step(&mut s, ST); m = M::R(self.env(e, b)) }
                    Lam(b, y) => { self.step(&mut s, ST); m = M::R(V::Clo(y, b, e)) }
                    App(f, a) => { self.step(&mut s, ST); k = self.push(k, F::Arg(a, e)); m = M::E(f, e) }
                    Cs1(x, _) | Cs2(x, _, _) => { self.step(&mut s, ST); k = self.push(k, F::C(n, e)); m = M::E(x, e) }
                    Un => { self.step(&mut s, ST); m = M::R(V::U) } Er => return, Hd => { self.step(&mut s, 2.0 * ST); m = M::R(V::H) } Tl => { self.step(&mut s, 2.0 * ST); m = M::R(V::L) }
                    K => { s.vk += w3(&s) as u32; s.steps += 1; m = M::R(V::Key(0)) } S => { s.vs += w3(&s) as u32; s.steps += 1; m = M::R(V::Sig(0)) }
                    Ub(b) => { let V::At(p, g) = self.env(e, b) else { return }; self.step(&mut s, ST + UBC); m = M::R(V::By(p, g)) }
                    Tst(t, x, y) => { let mut c = TE[t as usize]; let mut id = [(0, false); 2]; for (i, b) in [x, y].into_iter().enumerate() { match self.env(e, b) { V::At(p, g) => id[i] = (p, g), V::By(p, g) if t == 0 => { id[i] = (p, g); c -= UBC } _ => return } }
                        self.step(&mut s, c); s.t3 += w3(&s); let r = id[0].0 == id[1].0; if r { s.ok |= 1 << id[0].0 } for (p, g) in id { if g { s.any = true; if s.sc < 3 && p == self.acc[s.sc as usize][1] { s.s2 = true } } } m = M::R(V::Bo(r)) } } }
                M::R(v) => { let f = self.k[k as usize]; if !self.free && matches!(f.f, F::Ap(_) | F::Fun(_)) { let (b, x) = match (f.f, v) { (F::Ap(_), V::Clo(_, b, _)) => (b, if let F::Ap(a) = f.f { a } else { v }), (F::Fun(V::Clo(_, b, _)), _) => (b, v), _ => (0, v) }; if b != 0 { let q = sort(x); if self.so[b as usize] == 0 { self.so[b as usize] = q; self.trail.push(b) } else if self.so[b as usize] != q { return } } }
                    match f.f {
                    F::Halt => { if v == V::U && s.ok.count_ones() > 1 { return self.done(s) } return } // with fewer than two keys seen to have signed it opens for others too
                    F::Arg(a, e) => { if !matches!(v, V::Clo(..) | V::H | V::L) { return } k = self.push(f.up, F::Fun(v)); m = M::E(a, e) }
                    F::Fun(g) => { k = f.up; match self.apply(g, v, &mut s) { Some(x) => m = x, None => return } }
                    F::Ap(a) => { k = f.up; match self.apply(v, a, &mut s) { Some(x) => m = x, None => return } }
                    F::C(n, e) => { k = f.up; let (b0, b1) = match self.n[n as usize].n { Cs1(_, b) => (b, u32::MAX), Cs2(_, a, b) => (a, b), _ => unreachable!() };
                        match v { V::Key(_) | V::Sig(_) => { let c = match v { V::Key(i) if i < 3 => Some((V::At(i + 1, false), V::Key(i + 1))), V::Sig(i) => { let l = self.sigs(s.sc); if (i as usize) < l.len() { Some((V::At(l[i as usize], true), V::Sig(i + 1))) } else { None } } _ => None };
                                match c { Some((h, t)) => { k = self.push(k, F::Ap(t)); k = self.push(k, F::Ap(h)); m = M::E(b0, e) } None => { if b1 == u32::MAX { return } m = M::E(b1, e) } } }
                            V::Bo(x) => { let b = if x { b1 } else { b0 }; if b == u32::MAX { return } m = M::E(b, e) } V::U => m = M::E(b0, e), _ => return } } } }
            } } }
    fn apply(&mut self, f: V, a: V, s: &mut St) -> Option<M> { match f { V::Clo(y, b, e) => { self.e.push(Env { up: e, b, v: a }); Some(M::E(y, self.e.len() as u32 - 1)) }
        V::H => { let v = self.uncons(a, s.sc)?.0; self.step(s, 32.0 * 0.0577 + 83150.0 * 0.0000721); Some(M::R(v)) } V::L => { let v = self.uncons(a, s.sc)?.1; self.step(s, 32.0 * 0.0577 + 81663.0 * 0.0000721); Some(M::R(v)) } _ => None } }
    fn uncons(&self, v: V, sc: u32) -> Option<(V, V)> { match v { V::Key(i) if i < 3 => Some((V::At(i + 1, false), V::Key(i + 1))), V::Sig(i) => { let l = self.sigs(sc); if (i as usize) < l.len() { Some((V::At(l[i as usize], true), V::Sig(i + 1))) } else { None } } _ => None } }
    /// how many holes are left below each node; false if a name given by [(\\ name ..) ..] turns out not to be worth its price
    fn tally(&mut self, n: u32, d: i32) -> bool { if let Var(b) = self.n[n as usize].n { self.uses[b as usize] += 1 } let mut i = n; let mut good = true; loop { let x = &mut self.n[i as usize]; x.open = (x.open as i32 + d) as u16;
            if d < 0 && x.open == 0 && x.pos == FLET { if let Lam(b, y) = x.n { let up = x.up; let u = self.uses[b as usize]; if let App(_, a) = self.n[up as usize].n { let l = matches!(self.n[a as usize].n, Lam(..)); if u < if l { 2 } else { 1 } && !(self.n[y as usize].n == Un && u == 0) || u == 1 && !l && self.once(b) { good = false } } } }
            if i == self.root { break } i = self.n[i as usize].up } good }
    /// is this name's one mention run at most once each time the name is given? Then what it names could stand there instead
    fn once(&self, b: u32) -> bool { let Some(mut i) = self.n.iter().position(|x| x.n == Var(b)) else { return false }; loop { let u = self.n[i].up as usize; if let Lam(c, _) = self.n[u].n { if c == b { return true } let mut t = u; while let Lam(..) = self.n[self.n[t].up as usize].n { if t as u32 == self.root { break } t = self.n[t].up as usize; if let Lam(c, _) = self.n[t].n { if c == b { return true } } }
        let q = self.n[t].up as usize; if !matches!(self.n[q].n, Cs1(_, y) | Cs2(_, y, _) | Cs2(_, _, y) if y == t as u32) && self.n[t].pos != FLET { return false } } if u as u32 == self.root { return false } i = u } }
    /// the name v already stands in a case round here: 1 it's known not to be empty, 2 and its parts have names, 3 it's empty
    fn known(&self, n: u32, v: u32) -> u8 { let mut r = 0; let mut i = n; while i != self.root { let u = self.n[i as usize].up; let (s, a) = match self.n[u as usize].n { Cs1(s, a) => (s, a), Cs2(s, a, b) => { if b == i { if self.n[s as usize].n == Var(v) { return 3 } } (s, a) } _ => { i = u; continue } };
        if a == i && self.n[s as usize].n == Var(v) { r = r.max(1); if let Lam(_, y) = self.n[a as usize].n { if let Lam(..) = self.n[y as usize].n { r = 2 } } } i = u } r }
    fn untally(&mut self, n: u32, d: i32) { if let Var(b) = self.n[n as usize].n { self.uses[b as usize] -= 1 } let mut i = n; loop { let x = &mut self.n[i as usize]; x.open = (x.open as i32 - d) as u16; if i == self.root { break } i = self.n[i as usize].up } }
    /// tries everything that fits here, and runs on with each
    fn fill(&mut self, n: u32, e: u32, k: u32, s: St) {
        self.count += 1; if self.count & 0xfff == 0 && self.t0.elapsed().as_secs_f64() > self.secs { self.out = true; return }
        if self.depth == self.split { self.ctr += 1; if self.ctr % self.part.1 != self.part.0 { return } } if (self.depth as usize) < self.hist.len() { self.hist[self.depth as usize] += 1 }
        let old = self.n[n as usize]; let pos = old.pos; self.mins -= old.min as i32; self.depth += 1; let sv = (self.bits, self.mins, self.nb); let (nn, ne, nk, nt) = (self.n.len(), self.e.len(), self.k.len(), self.trail.len());
        // what the value has to be: 0 unit, 1 a function, 2 a list, 3 a list or a bool, 4 anything
        let want = match self.k[k as usize].f { F::Halt => 0, F::Arg(..) | F::Ap(_) => 1, F::Fun(V::Clo(_, b, _)) if !self.free && self.so[b as usize] != 0 => match self.so[b as usize] { 1 => 1, 2 => 5, 3 => 6, 4 => 7, 5 => 8, 6 | 7 => 10, 8 => 11, _ => 0 }, F::Fun(_) => 4, F::C(c, _) => if let Cs1(..) = self.n[c as usize].n { 2 } else { 3 } };
        macro_rules! with { ($nd:expr, $bits:expr) => {{ self.n[n as usize].n = $nd; self.bits += $bits; let ch = (self.n.len() - nn) as i32; if self.tally(n, ch - 1) { self.go(M::E(n, e), k, s); } self.untally(n, ch - 1); while self.trail.len() > nt { let b = self.trail.pop().unwrap(); self.so[b as usize] = 0 } self.n[n as usize].n = Hole; self.bits = sv.0; self.mins = sv.1; self.nb = sv.2; self.n.truncate(nn); self.e.truncate(ne); self.k.truncate(nk); if self.out { self.mins += old.min as i32; self.depth -= 1; return } }} }
        let up = self.n[n as usize].up; let eta = if let (App(f, a), g) = (self.n[up as usize].n, self.n[up as usize].up) { if let (true, Var(f), Lam(b, y)) = (a == n, self.n[f as usize].n, self.n[g as usize].n) { if f != b && y == up { b } else { 0 } } else { 0 } } else { 0 };
        let up0 = self.n[n as usize].up; // names
        if pos != LARG { let mut x = e; while x != 0 { let Env { up, b, v } = self.e[x as usize]; let fits = match want { 0 => v == V::U, 1 => matches!(v, V::Clo(..) | V::H | V::L), 2 => matches!(v, V::Key(_) | V::Sig(_) | V::U), 3 => matches!(v, V::Key(_) | V::Sig(_) | V::Bo(_)), 5 => matches!(v, V::Key(_)), 6 => matches!(v, V::Sig(_)), 7 => matches!(v, V::At(_, false)), 8 => matches!(v, V::At(_, true)), 10 => matches!(v, V::By(..)), 11 => matches!(v, V::Bo(_)), _ => true }; let fits = fits && (self.free || !matches!(want, 2 | 3) || !matches!(v, V::Key(_) | V::Sig(_)) || { let q = self.known(up0, b); q == 0 || q < 3 && want == 2 }); if fits && b != eta { with!(Var(b), 12) } x = up } }
        if self.peek > 0 && self.count % self.peek == 0 { println!("{:.0} {}", self.lb(&s, k), self.show(self.root)) }
        if pos == VO { self.mins += old.min as i32; self.depth -= 1; return }
        if pos == LARG && !self.vfree { // what may get a name: a function written out, [a b] or (case a b) of names
            if want == 4 || want < 4 { let f = self.add(Hole, VO, n, 12); let a = self.add(Hole, VO, n, 12); with!(App(f, a), 4); let f = self.add(Hole, VO, n, 12); let a = self.add(Hole, VO, n, 12); with!(Cs1(f, a), 6) } }
        let small = pos == LARG && !self.vfree;
        if want == 0 || want == 4 && self.free { with!(Un, 10) } // unit is only an answer, never handed on
        if matches!(want, 7 | 8) && !self.rich { self.mins += old.min as i32; self.depth -= 1; return } // a key or a signer only comes by its name
        if want >= 2 && pos != LARG && !(want == 3 && !self.free) { if self.pk == 0 && want != 6 { self.pk = 1; with!(K, 0); self.pk = 0 } if self.ps == 0 && want != 5 { self.ps = 1; with!(S, 0); self.ps = 0 } }
        if !small && matches!(want, 3 | 4 | 11) && self.pt < self.maxt { // the comparison: a key's name and a signer's
            let mut xs = vec![]; let mut ys = vec![]; let mut x = e; while x != 0 { let Env { up, b, v } = self.e[x as usize]; match v { V::At(_, false) => xs.push((b, false)), V::At(_, true) => ys.push((b, false)), V::By(_, false) => xs.push((b, true)), V::By(_, true) => ys.push((b, true)), _ => {} } x = up }
            for &(x, bx) in &xs { for &(y, by) in &ys { for t in 0..2u8 { if t == 1 && (bx || by) || self.eqd != 2 && self.eqd != t { continue } let o = self.tk; self.pt += 1; self.tk = t; with!(Tst(t, x, y), TB[t as usize] - 15 * (bx as i32 + by as i32)); self.pt -= 1; self.tk = o } } } }
        if self.ub && matches!(want, 4 | 10) { let mut x = e; while x != 0 { let Env { up, b, v } = self.e[x as usize]; if let V::At(..) = v { with!(Ub(b), 27) } x = up } }
        if self.rich && (want == 1 || want == 4) { with!(Hd, 15); with!(Tl, 15) }
        if pos == FLET && matches!(self.k[self.k[k as usize].up as usize].f, F::Halt) { self.nb += 1; let b = self.nb; self.so[b as usize] = 0; self.uses[b as usize] = 0; let y = self.add(Un, LET, n, 0); let mut mark = None; if let App(_, a) = self.n[up as usize].n { mark = Some((a, self.n[a as usize].pos)); self.n[a as usize].pos = LARG } with!(Lam(b, y), 14); if let Some((a, p)) = mark { self.n[a as usize].pos = p } } // [(\\ _ unit) ..]
        // a third name right under a case with one branch could as well stand outside it
        let mut third = false; if !self.free { let g = self.n[up as usize]; if let (Lam(..), Lam(..), Cs1(_, c)) = (g.n, self.n[g.up as usize].n, self.n[self.n[g.up as usize].up as usize].n) { third = c == g.up && up != self.root }
            if let (Lam(..), Cs1(q, c) | Cs2(q, c, _)) = (g.n, self.n[g.up as usize].n) { if c == up && (self.n[g.up as usize].pos != LET && matches!(self.n[g.up as usize].n, Cs1(..)) || if let Var(v) = self.n[q as usize].n { self.known(g.up, v) == 2 } else { false }) { third = true } } }
        let shared = pos == LARG; if (want == 1 || want == 4) && !third && pos != FNO && !(shared && self.lets >= self.maxl) { self.lets += shared as u32; self.nb += 1; let b = self.nb; self.so[b as usize] = 0; self.uses[b as usize] = 0; let y = self.add(Hole, LET, n, 4); let mut mark = None; if pos == FLET { if let App(_, a) = self.n[up as usize].n { mark = Some((a, self.n[a as usize].pos)); self.n[a as usize].pos = LARG } } with!(Lam(b, y), 4); self.lets -= shared as u32; if let Some((a, p)) = mark { self.n[a as usize].pos = p } }
        if small { self.mins += old.min as i32; self.depth -= 1; return }
        { let f = self.add(Hole, if pos == LET { FLET } else { FNO }, n, 12); let a = self.add(Hole, NOLET, n, 8); with!(App(f, a), 4) }
        { let x = self.add(Hole, SCR, n, 12); let b = self.add(Hole, NOLET, n, 8); with!(Cs1(x, b), 6) }
        { let x = self.add(Hole, SCR, n, 12); let a = self.add(Hole, LET, n, 4); let b = self.add(Hole, LET, n, 4); with!(Cs2(x, a, b), 7) }
        self.mins += old.min as i32; self.depth -= 1;
    }
    /// one transaction opened, as it should: on to the next. After the last one the rest of the holes are never needed to open anything, so they fail; then everything that must be refused
    fn done(&mut self, s: St) {
        // what must be refused, as far as the program is known: a run that meets a hole says nothing yet
        let a = self.acc.len() as u32; let m = if s.sc < 5 { 8 } else { 24 }; for i in 0..m.min(self.refu.len() as u32) { if self.plain(a + i) { self.wrong += 1; return } }
        if s.sc + 1 < self.acc.len() as u32 { return self.start(s.sc + 1, s) }
        if self.pk + self.ps < 2 || self.pt == 0 { return } for x in &self.n { if let Cs2(_, _, b) = x.n { if self.n[b as usize].n == Hole { return } } } // the same as a case with one branch
        let p = self.price(self.bits + self.n.iter().filter(|x| x.n == Hole).count() as i32 * 4, s.run, s.vk, s.vs) - 93.5; if p > self.under { return }
        let a = self.acc.len() as u32; let mut opened = vec![]; for i in 0..self.refu.len() as u32 { if self.plain(a + i) { opened.push(i) } }
        let t = self.show(self.root); let bits = self.bits + self.n.iter().filter(|x| x.n == Hole).count() as i32 * 4; let l = format!("{p:.2} core {bits} bits run {:.3} vk {} vs {} t {}/3 : {t}", s.run, s.vk, s.vs, s.t3);
        if !opened.is_empty() { self.wrong += 1; self.wrongs.push((p, format!("{l}   OPENS {:?}", self.refu[opened[0] as usize]))); self.wrongs.sort_by(|a, b| a.0.total_cmp(&b.0)); self.wrongs.truncate(3); return }
        self.found.push((p, l)); }
    fn plain(&mut self, sc: u32) -> bool { // no hole can matter here: a hole fails
        let (ne, nk) = (self.e.len(), self.k.len()); let mut k = 0; for _ in 0..self.junk { k = self.push(k, F::Ap(V::L)) } let mut m = M::E(self.root, 0); let mut s = St { sc, run: 0.0, t3: 0, vk: 0, vs: 0, any: false, s2: false, ok: 0, steps: 0 }; let mut r = false;
        loop { if s.steps > 4000 { break } match self.one(m, k, &mut s) { Ok((a, b)) => { m = a; k = b } Err(x) => { r = x; break } } } self.e.truncate(ne); self.k.truncate(nk); r }
    fn one(&mut self, m: M, k: u32, s: &mut St) -> Result<(M, u32), bool> { match m {
        M::E(n, e) => { s.steps += 1; Ok(match self.n[n as usize].n { Hole | Er => return Err(false), Var(b) => (M::R(self.env(e, b)), k), Lam(b, y) => (M::R(V::Clo(y, b, e)), k), App(f, a) => { let k = self.push(k, F::Arg(a, e)); (M::E(f, e), k) } Cs1(x, _) | Cs2(x, _, _) => { let k = self.push(k, F::C(n, e)); (M::E(x, e), k) }
            Un => (M::R(V::U), k), Hd => (M::R(V::H), k), Tl => (M::R(V::L), k), K => (M::R(V::Key(0)), k), S => (M::R(V::Sig(0)), k), Ub(b) => { let V::At(p, g) = self.env(e, b) else { return Err(false) }; (M::R(V::By(p, g)), k) }
            Tst(t, x, y) => { let mut id = [0; 2]; for (i, b) in [x, y].into_iter().enumerate() { match self.env(e, b) { V::At(p, _) => id[i] = p, V::By(p, _) if t == 0 => id[i] = p, _ => return Err(false) } } (M::R(V::Bo(id[0] == id[1])), k) } }) }
        M::R(v) => { let f = self.k[k as usize]; Ok(match f.f { F::Halt => return Err(v == V::U), F::Arg(a, e) => { if !matches!(v, V::Clo(..) | V::H | V::L) { return Err(false) } let k = self.push(f.up, F::Fun(v)); (M::E(a, e), k) }
            F::Fun(g) => (self.apply(g, v, s).ok_or(false)?, f.up), F::Ap(a) => (self.apply(v, a, s).ok_or(false)?, f.up),
            F::C(n, e) => { let (b0, b1) = match self.n[n as usize].n { Cs1(_, b) => (b, u32::MAX), Cs2(_, a, b) => (a, b), _ => unreachable!() }; match v { V::Key(_) | V::Sig(_) => match self.uncons(v, s.sc) { Some((h, t)) => { let k = self.push(f.up, F::Ap(t)); let k = self.push(k, F::Ap(h)); (M::E(b0, e), k) } None => { if b1 == u32::MAX { return Err(false) } (M::E(b1, e), f.up) } },
                V::Bo(x) => { let b = if x { b1 } else { b0 }; if b == u32::MAX { return Err(false) } (M::E(b, e), f.up) } V::U => (M::E(b0, e), f.up), _ => return Err(false) } } }) } } }
    fn show(&self, n: u32) -> String { let g = |i: u32| self.show(i); match self.n[n as usize].n { Hole => "error".into(), Er => "error".into(), Var(b) => format!("y{b}"), Lam(b, y) => format!("(\\ y{b} {})", g(y)), App(f, a) => format!("[{} {}]", g(f), g(a)), Cs1(x, b) => format!("(case {} {})", g(x), g(b)), Cs2(x, a, b) => format!("(case {} {} {})", g(x), g(a), g(b)), Un => "unit".into(), K => "KEYS".into(), S => "SIGNERS".into(), Hd => "#headList".into(), Tl => "#tailList".into(), Ub(b) => format!("[#unBData y{b}]"),
        Tst(1, x, y) => format!("[#equalsData y{x} y{y}]"), Tst(_, x, y) => format!("[#equalsByteString {} {}]", self.byt(x), self.byt(y)) } }
    fn byt(&self, b: u32) -> String { if self.n.iter().any(|x| if let App(f, a) = x.n { matches!(self.n[a as usize].n, Ub(_)) && matches!(self.n[f as usize].n, Lam(c, _) if c == b) } else { false }) { format!("y{b}") } else { format!("[#unBData y{b}]") } }
    /// a start with holes: ? free, K S T(x y) u e, \name.body as (\ name body), [f a], (case s b ..). T is `(T x y)` on bytes, `(D x y)` on Data
    fn read(&mut self, t: &mut std::iter::Peekable<std::vec::IntoIter<String>>, pos: u8, up: u32, sc: &mut Vec<(String, u32)>) -> u32 {
        let id = self.add(Hole, pos, up, 0); let x = t.next().unwrap(); let nd = match x.as_str() { "?" => { self.n[id as usize].min = 4; self.mins += 4; Hole } "unit" => { self.bits += 10; Un } "error" => { self.bits += 4; Er } "KEYS" => { self.pk = 1; K } "SIGNERS" => { self.ps = 1; S }
            "[" => { self.bits += 4; let f = self.read(t, if pos == LET { FLET } else { FNO }, id, sc); let a = self.read(t, if matches!(self.n[f as usize].n, Lam(..)) { LARG } else { NOLET }, id, sc); assert_eq!(t.next().unwrap(), "]"); App(f, a) }
            "(" => { let h = t.next().unwrap(); let r = match h.as_str() { "\\" => { let nm = t.next().unwrap(); self.nb += 1; let b = self.nb; sc.push((nm, b)); self.bits += 4; let y = self.read(t, LET, id, sc); sc.pop(); Lam(b, y) }
                "case" => { let s = self.read(t, SCR, id, sc); let a = self.read(t, LET, id, sc); if t.peek().unwrap() == ")" { self.bits += 6; self.n[a as usize].pos = NOLET; Cs1(s, a) } else { self.bits += 7; let b = self.read(t, LET, id, sc); Cs2(s, a, b) } }
                "T" | "D" => { let mut f = || { let n = t.next().unwrap(); sc.iter().rev().find(|q| q.0 == n).unwrap().1 }; let (a, b) = (f(), f()); let d = (h == "D") as u8; self.pt += 1; self.tk = d; self.bits += TB[d as usize]; self.so[a as usize] = 4; self.so[b as usize] = 5; Tst(d, a, b) } _ => panic!("{h}") }; assert_eq!(t.next().unwrap(), ")"); r }
            v => { self.bits += 12; Var(sc.iter().rev().find(|q| q.0 == v).unwrap_or_else(|| panic!("no name {v}")).1) } }; self.n[id as usize].n = nd; self.n[id as usize].open = (nd == Hole) as u16; id }
}
fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect(); let val = |k: &str| a.iter().position(|x| x == k).map(|i| a[i + 1].clone()); let num = |k: &str, d: f64| val(k).map_or(d, |x| x.parse().unwrap()); let has = |k: &str| a.iter().any(|x| x == k);
    let dir = std::env::current_exe().unwrap(); let f = dir.parent().unwrap().join("../../open.txt"); let mut open = vec![1e9; 625]; let mut front: Vec<Vec<(i32, f64)>> = vec![vec![]; 625];
    for l in std::fs::read_to_string(f).unwrap().lines() { let q: Vec<&str> = l.split_whitespace().take(5).collect(); let z = |i: usize| q[i].parse::<f64>().unwrap(); let (b, r) = (z(2), z(3) * 0.0577 + z(4) * 0.0000721); let i = (z(0) * 25.0 + z(1)) as usize; front[i].push((b as i32, r)); if b * B + r < open[i] { open[i] = b * B + r } }
    // strangers are 4, 5 and 6; every list of up to 5 (6 with --long) different people; the first three are the scored ones
    let mut all: Vec<Vec<u8>> = vec![vec![]]; let mut i = 0; let mx = if has("--long") { 6 } else { 5 }; while i < all.len() { let c = all[i].clone(); i += 1; if c.len() < mx { for p in 1..=6u8 { let fresh = p <= 3 || !c.contains(&p) && (4..p).all(|q| c.contains(&q)); if !c.contains(&p) && fresh { let mut d = c.clone(); d.push(p); all.push(d) } } } }
    let two = |c: &Vec<u8>| c.iter().filter(|&&p| p <= 3).count() >= 2; let mut acc = vec![vec![1, 2], vec![1, 3], vec![2, 3], vec![3, 1], vec![2, 1], vec![4, 3, 2], vec![4, 1, 5, 2]]; for c in &all { if two(c) && !acc.contains(c) { acc.push(c.clone()) } } let refu: Vec<Vec<u8>> = all.iter().filter(|c| !two(c)).cloned().collect();
    let mut w = W { so: vec![0; 500], trail: vec![], uses: vec![0; 500], free: has("--free"), vfree: has("--vfree"), n: vec![], e: vec![Env { up: 0, b: 0, v: V::U }], k: vec![Kf { up: 0, d: 0, f: F::Halt }], bits: 0, mins: 0, pk: 0, ps: 0, pt: 0, tk: 0, nb: 0, acc, refu, open, front, under: num("--under", 5086.0) - 93.5, junk: num("--junk", 0.0) as u32, root: 0, count: 0, t0: Instant::now(), secs: num("--secs", 50.0), out: false, found: vec![], wrong: 0, wrongs: vec![], depth: 0, split: num("--split", 14.0) as u32, part: val("--part").map_or((0, 1), |x| { let (a, b) = x.split_once('/').unwrap(); (a.parse().unwrap(), b.parse().unwrap()) }), ctr: 0, maxt: num("--tests", 1.0) as u8, rich: has("--rich"), ub: has("--ub"), glue: num("--glue", 5.0), hist: vec![0; 80], eqd: num("--eqd", 2.0) as u8, peek: num("--peek", 0.0) as u64, lets: 0, maxl: num("--lets", 2.0) as u32 };
    if w.eqd < 2 { w.tk = w.eqd } let src = if a.is_empty() || a[0].starts_with("--") { "?".to_string() } else { a[0].clone() }; let mut toks: Vec<String> = vec![]; for c in ["(", ")", "[", "]"].iter().fold(src, |s, c| s.replace(c, &format!(" {c} "))).split_whitespace() { toks.push(c.to_string()) }
    // (\ a b BODY) is (\ a (\ b BODY))
    let mut i = 0; while i < toks.len() { if toks[i] == "\\" && !["(", "["].contains(&toks[i + 2].as_str()) && toks[i + 3] != ")" { let mut d = 0i32; let mut j = i; loop { if toks[j] == "(" { d += 1 } if toks[j] == ")" { d -= 1; if d < 0 { break } } j += 1 } toks.insert(j, ")".into()); toks.insert(i + 2, "\\".into()); toks.insert(i + 2, "(".into()) } i += 1 }
    w.n.push(Nd { n: Un, pos: LET, up: 0, min: 0, open: 0 }); w.root = w.read(&mut toks.into_iter().peekable(), LET, 0, &mut vec![]); w.lets = w.n.iter().filter(|x| x.pos == LARG && matches!(x.n, Lam(..))).count() as u32; let r = w.root; for i in (1..w.n.len()).rev() { if i as u32 != r { let u = w.n[i].up as usize; w.n[u].open += w.n[i].open } if let Var(b) = w.n[i].n { w.uses[b as usize] += 1 } } if w.n[r as usize].n == Hole { w.mins += 4; w.n[r as usize].min = 8 }
    w.start(0, St { sc: 0, run: 0.0, t3: 0, vk: 0, vs: 0, any: false, s2: false, ok: 0, steps: 0 });
    w.found.sort_by(|a, b| a.0.total_cmp(&b.0)); println!("{} holes filled, {:.1}s, {}: {} right, {} that open too much", w.count, w.t0.elapsed().as_secs_f64(), if w.out { "CUT OFF, so no find says nothing" } else { "finished" }, w.found.len(), w.wrong);
    for (p, l) in w.found.iter().take(num("--show", 5.0) as usize) { println!("FOUND {:.2} {}", p + 93.5, l) } for (p, l) in w.wrongs.iter().take(num("--wrongs", 1.0) as usize) { println!("wrong {:.2} {}", p + 93.5, l) } if has("--hist") { println!("{:?}", w.hist) }
}
