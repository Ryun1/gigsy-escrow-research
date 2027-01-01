from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("#[derive(Clone, Copy)] enum M { E(u32, u32), R(V) }","""#[derive(Clone, Copy)] enum M { E(u32, u32), R(V) }
/// --par N: N spends that must open and --aref Q that mustn't run side by side; each stops at the first undecided thing and goes on from there. st: 0 stopped, 1 finished
const NR: usize = 24; #[derive(Clone, Copy)] struct Run { m: M, k: u32, s: St, st: u8 } #[derive(Clone, Copy)] struct Rs { r: [Run; NR], late: usize }
const S0: St = St { sc: 0, run: 0.0, t3: 0, vk: 0, vs: 0, any: false, s2: false, ok: 0, steps: 0 };""")
r("kills: u64, uc: bool }","kills: u64, uc: bool, par: usize, rs: Rs }")
r("kills: 0, uc:","kills: 0, par: num(\"--par\", 0.0) as usize, rs: Rs { r: [Run { m: M::R(V::U), k: 0, s: S0, st: 1 }; NR], late: 0 }, uc:")
r("    fn go(&mut self, mut m: M, mut k: u32, mut s: St) {\n","""    fn fresh(&mut self, sc: usize) -> Run { let mut k = 0; for _ in 0..self.junk { k = self.push(k, F::Ar(V::Jk)) } Run { m: M::E(self.root, 0), k, s: St { sc: sc as u32, ..S0 }, st: 0 } }
    fn total(&self, r: &Rs) -> St { let mut t = S0; for q in &r.r[..3] { t.run += q.s.run; t.t3 += q.s.t3; t.vk += q.s.vk; t.vs += q.s.vs } t }
    /// lb for spends side by side: one comparison of each unfinished one may be on its way already
    fn lbp(&mut self, rs: &Rs) -> f64 { let t = self.total(rs); let (mut w, mut own, mut fresh, mut last) = (0, 0, 0, 0);
        for (i, q) in rs.r[..3].iter().enumerate() { if q.st == 0 { let o = q.s.ok.count_ones() as i32; w += w3(&q.s); if i == 0 { own = (2 - o).max(0) } fresh += (o == 0) as i32; last += (o < 2) as i32 } }
        let r = (self.ts - t.t3).max(own).max(0); let more = (r - w).max(0); let o = (if self.kmin > 3 { self.kmin - t.vk as i32 } else { self.vmin - t.vs as i32 } - w).max(0); let both = o.min(more); let lo = self.gm.min(self.gh); let hits = if self.body > 0.0 { 0 } else { fresh.min(more - both) };
        let mut run = r as f64 * self.cte / 3.0 + ST / 3.0 * (both as f64 * (self.go + self.body).max(self.glue + self.extra) + (o - both) as f64 * self.extra + hits as f64 * lo + (more - both - hits) as f64 * self.gm + last as f64 * self.ge);
        if !rs.r[0].s.any { run += (self.first * ST - rs.r[0].s.run).max(0.0) }
        let (vk, vs) = (t.vk.max(self.kmin as u32), t.vs.max(self.vmin as u32)); let i = (vk.min(24) * 25 + vs.min(24)) as usize; if self.cp.0 != i { self.cp = (i, self.price(self.cb, 0.0, vk, vs)) } self.cp.1 + t.run + run }
    /// one spend as far as it goes; false: the program is wrong
    fn along(&mut self, q: &mut Run) -> bool { let must = (q.s.sc as usize) < self.acc.len(); loop { if q.s.steps > if must { 700 } else { 300 } { q.st = 1; return !must }
        match q.m { M::E(n, _) if self.n[n as usize].n == Hole => return true, M::R(v) => match self.k[q.k as usize].f { F::Halt => { q.st = 1; return if must { v == V::U && q.s.ok.count_ones() > 1 } else { v != V::U } } F::Ext(n, _, _) if self.next(n) == OPEN => return true, _ => {} }, _ => {} }
        match self.one(q.m, &mut q.k, &mut q.s) { Some(x) => q.m = x, None => { q.st = 1; return !must } } } }
    fn side(&mut self) { self.rounds(); self.size(); let mut r = self.rs; if self.out { return } let l = self.lbp(&r); if l > self.under { return } let z = self.par + self.aref;
        loop { for i in 0..z { if r.r[i].st == 0 { let mut q = r.r[i]; if !self.along(&mut q) { if i >= self.par { self.wrong += 1 } return } r.r[i] = q; if i < 3 { let l = self.lbp(&r); if l > self.under { return } self.lbn = l } } }
            if let Some(i) = (0..self.par).find(|&i| r.r[i].st == 0) { self.rs = r; let Run { m, k, s, .. } = r.r[i]; match m { M::E(n, e) => return self.fill(n, e, k, s), M::R(v) => if let F::Ext(n, e, w) = self.k[k as usize].f { return self.end(n, v, e, w, k, s) } } unreachable!() }
            if r.late < self.acc.len() { let q = self.fresh(r.late); r.r[self.par - 1] = q; r.late += 1 } else { let t = self.total(&r); return self.finish(t) } } }
    fn go(&mut self, mut m: M, mut k: u32, mut s: St) { if self.par > 0 { return self.side() }
""")
r("        if s.sc + 1 < a { return self.start(s.sc + 1, s) } if self.pk","        if s.sc + 1 < a { return self.start(s.sc + 1, s) } self.finish(s) }\n    fn finish(&mut self, s: St) { let a = self.acc.len() as u32; let r = self.refu.len() as u32; if self.pk")
# each choice goes on from the spends as they stood here
r("if self.tally(n, $d) { self.go(M::R(v), k, s) }","if self.tally(n, $d) { self.rs = rs; self.go(M::R(v), k, s) }")
r("if self.tally(n, $d) { self.go(M::E(n, e), k, s) }","if self.tally(n, $d) { self.rs = rs; self.go(M::E(n, e), k, s) }")
r("fn end(&mut self, n: u32, v: V, e: u32, w: i32, k: u32, s: St) {\n","fn end(&mut self, n: u32, v: V, e: u32, w: i32, k: u32, s: St) { let rs = self.rs;\n")
r("fn fill(&mut self, n: u32, e: u32, k: u32, s: St) {\n","fn fill(&mut self, n: u32, e: u32, k: u32, s: St) { let rs = self.rs;\n")
r("    w.start(0, St {","    if w.par > 0 { assert!(w.par >= 4 && w.par + w.aref <= NR); for i in 0..w.par { w.rs.r[i] = w.fresh(i) } for i in 0..w.aref { w.rs.r[w.par + i] = w.fresh(w.acc.len() + i) } w.rs.late = w.par; }\n    w.start(0, St {")
p.write_text(s)
