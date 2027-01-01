from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# looking ahead: every other spend that must open is run as far as the program is known; one that fails for certain ends this branch
r("    fn go(&mut self, mut m: M, mut k: u32, mut s: St) {\n        self.rounds(); self.size();",
"""    /// --ahead N: does a spend that must open (one of the first N) fail for certain, or one that mustn't open come out open, whatever the holes become?
    fn doomed(&mut self) -> bool { let a = self.acc.len(); let m = self.ahead.min(a); for j in 0..m { let i = self.ord[j]; if self.dead(i as u32) { self.kills += 1; if j > 0 { self.ord.swap(j, j / 2) } return true } }
        if self.ahead > 0 { for i in 0..self.aref.min(self.refu.len()) { if self.plain((a + i) as u32) { return true } } } false }
    fn dead(&mut self, sc: u32) -> bool { let (ne, nk, nt) = (self.e.len(), self.k.len(), self.trail.len()); let mut k = 0; for _ in 0..self.junk { k = self.push(k, F::Ar(V::Jk)) } let mut m = M::E(self.root, 0); let mut s = St { sc, run: 0.0, t3: 0, vk: 0, vs: 0, any: false, s2: false, ok: 0, steps: 0 }; let mut r = false;
        loop { if s.steps > 700 { r = true; break } match m { M::E(n, _) if self.n[n as usize].n == Hole => break, M::R(v) => match self.k[k as usize].f { F::Halt => { r = v != V::U; break } F::Ext(n, _, _) if self.next(n) == OPEN => break, _ => {} }, _ => {} } match self.one(m, &mut k, &mut s) { Some(x) => m = x, None => { r = true; break } } } self.e.truncate(ne); self.k.truncate(nk); self.undo(nt); r }
    fn go(&mut self, mut m: M, mut k: u32, mut s: St) {
        self.rounds(); self.size(); if s.sc < 3 { let l = self.lb(&s); if l > self.under { return } } if self.ahead > 0 && self.doomed() { return }""")
r("body: f64, trace: bool, go: f64 }","body: f64, trace: bool, go: f64, ahead: usize, aref: usize, ord: Vec<usize>, kills: u64 }")
r("ts: num(\"--ts\", 8.0) as i32,","ahead: num(\"--ahead\", 0.0) as usize, aref: num(\"--aref\", 0.0) as usize, ord: vec![], kills: 0, ts: num(\"--ts\", 8.0) as i32,")
r("    if w.eqd < 2 { w.tk = w.eqd }","    w.ord = (0..w.acc.len()).collect(); if w.eqd < 2 { w.tk = w.eqd }")
# a second miss may run round for ever, but a spend that must open can't
# an argument is a name (12 bits) once no literal is allowed any more
r("let amin = if small { 12 } else { 8 }; let hp","let amin = if small { 12 } else { 8 }; let argm = if self.lits >= self.maxf { 12 } else { amin }; let hp")
r("if isf(v) { let a = self.add(Hole, hp, 0, amin);","if isf(v) { let a = self.add(Hole, hp, 0, argm);")
p.write_text(s)
