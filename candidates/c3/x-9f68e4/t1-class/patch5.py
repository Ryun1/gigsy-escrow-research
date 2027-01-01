from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("    /// one spend as far as it goes; false","""    /// the better of two bounds: all three as far as they are (lbp), and the old one, which counts only the finished ones and the first that isn't
    fn lbb(&mut self, rs: &Rs) -> f64 { let l = self.lbp(rs); if l > self.under { return l } let mut t = S0; for q in &rs.r[..3] { t = St { run: t.run + q.s.run, t3: t.t3 + q.s.t3, vk: t.vk + q.s.vk, vs: t.vs + q.s.vs, ..q.s }; if q.st == 0 { return l.max(self.lb(&t)) } } l }
    /// one spend as far as it goes; false""")
r("let l = self.lbp(&r);","let l = self.lbb(&r);",2)
p.write_text(s)
