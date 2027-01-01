from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("kills: u64, uc: bool,","kills: u64, uc: bool, big: bool, inl: Vec<u32>, probes: Vec<Vec<u8>>, smem: f64, over: u64,")
r("kills: 0, par:","kills: 0, big: has(\"--big\"), inl: vec![], probes: vec![], smem: num(\"--smem\", 1e9), over: 0, par:")
# 1. a function of the start that's mentioned once may as well stand where it's mentioned: 20 bits and 3 steps less
r("        self.cb = more + self.bits","        let once = self.inl.iter().filter(|&&b| self.uses[b as usize] < 2).count() as i32; self.sv = once as f64 * 3.0 * ST;\n        self.cb = more - 20 * once + self.bits")
r("go: f64, ahead: usize","go: f64, sv: f64, ahead: usize"); r("go: 0.0,","go: 0.0, sv: 0.0,")
r("self.cp.1 + s.run + run }","self.cp.1 + s.run + run - self.sv }"); r("self.cp.1 + t.run + run }","self.cp.1 + t.run + run - self.sv }")
r("let u = self.uses[b as usize]; let l = matches!(self.n[a as usize].n, Lam(..));","let u = self.uses[b as usize]; let l = matches!(self.n[a as usize].n, Lam(..)); if u == 1 && l && self.inl.contains(&b) { if i == self.root { break } i = self.n[i as usize].up; continue }")
r("count() as i32 * 4; let p = self.price(bits, s.run, s.vk, s.vs);","count() as i32 * 4; let one = self.inl.iter().filter(|&&b| self.uses[b as usize] == 1).count() as i32; let bits = bits - 20 * one; let s = St { run: s.run - one as f64 * 3.0 * ST, ..s }; let p = self.price(bits, s.run, s.vk, s.vs);")
r("Let(b, a, y) => format!(\"[(\\\\ y{b} {}) {}]\", g(y), g(a)),","Let(b, a, y) => if self.inl.contains(&b) && self.uses[b as usize] == 1 && self.peek == 0 { let (t, v) = (g(y), format!(\"y{b}\")); let i = t.match_indices(&v).map(|x| x.0).find(|&i| !t[i + v.len()..].starts_with(|c: char| c.is_ascii_digit())).unwrap(); format!(\"{}{}{}\", &t[..i], g(a), &t[i + v.len()..]) } else { format!(\"[(\\\\ y{b} {}) {}]\", g(y), g(a)) },")
# 2. --big: what a name stands for may be anything, not only names applied to names; also one of the two lists
r("let small = pos == LARG;","let small = pos == LARG && !self.big;")
r("if small && matches!(nd, Sp(..)) { ok = false }","if pos == LARG && matches!(nd, Sp(..)) && !(self.big && matches!(nd, Sp(H::K | H::S, _))) { ok = false }")
r("        if pos != LARG && !matches!(ws, 4..=9) {","        if (pos != LARG || self.big) && !matches!(ws, 4..=9) {")
# 3. what one more stranger costs: between the two signers and before them, the dearest of all pairs of keys
r("fn sigs(&self, sc: u32) -> &Vec<u8> {","fn sigs(&self, sc: u32) -> &Vec<u8> { if sc >= 100000 { return &self.probes[sc as usize - 100000] }")
r("return match s.sc { 0 =>","return match s.sc { 100000.. => 3, 0 =>"); r(" } } match s.sc { 0 =>"," } } match s.sc { 100000.. => 3, 0 =>")
r("    fn plain(&mut self,","""    fn cost(&mut self, i: usize) -> (f64, f64) { let (ne, nk) = (self.e.len(), self.k.len()); let mut q = self.fresh(0); q.s.sc = 100000 + i as u32; loop { if q.s.steps > 3000 { break } if let (M::R(_), F::Halt) = (q.m, self.k[q.k as usize].f) { break } if let M::E(n, _) = q.m { if self.n[n as usize].n == Hole { break } } match self.one(q.m, &mut q.k, &mut q.s) { Some(x) => q.m = x, None => break } }
        self.e.truncate(ne); self.k.truncate(nk); let t = q.s.t3 as f64 / 3.0; let byt = self.tk == 0; let steps = (q.s.run - t * if byt { TE[0] - 9.0 * ST } else { TE[1] - 5.0 * ST }) / ST; let (k, v) = (q.s.vk as f64 / 3.0 - 1.0, q.s.vs as f64 / 3.0 - 1.0);
        (steps * 100.0 + t * if byt { 65.0 } else { 1.0 } + k * 2990.0 + v * 1500.0, steps * 16000.0 + t * if byt { 69339.0 } else { 1116380.0 } + k * 833000.0 + v * 490000.0) }
    fn strangers(&mut self) -> [(f64, f64); 2] { let mut o = [(0.0, 0.0); 2]; for i in 0..self.probes.len() / 3 { let (a, b, c) = (self.cost(3 * i), self.cost(3 * i + 1), self.cost(3 * i + 2)); for (j, x) in [(0, b), (1, c)] { o[j].0 = f64::max(o[j].0, x.0 - a.0); o[j].1 = f64::max(o[j].1, x.1 - a.1) } } o }
    fn plain(&mut self,""")
r("let l = format!(\"{p:.2} core {bits} bits run","let z = self.strangers(); if z[0].0 > self.smem || z[1].0 > self.smem * 1.5 { self.over += 1; return }\n        let l = format!(\"{p:.2} core {bits} bits strangers {:.0}/{:.2}M {:.0}/{:.2}M run")
r("vk {} vs {} t {}/3 : {}\", s.run,","vk {} vs {} t {}/3 : {}\", z[0].0, z[0].1 / 1e6, z[1].0, z[1].1 / 1e6, s.run,")
r("    if w.par > 0 { assert!","    if has(\"--inline\") { w.inl = w.n.iter().filter_map(|x| if let Let(b, a, _) = x.n { matches!(w.n[a as usize].n, Lam(..)).then_some(b) } else { None }).collect(); }\n    for (a, b) in [(1, 2), (1, 3), (2, 3), (2, 1), (3, 1), (3, 2)] { w.probes.extend([vec![a, 7, b], vec![a, 7, 8, b], vec![7, 8, a, b]]) } // the last: one between fewer, two before\n    if w.par > 0 { assert!")
r("vec![7, 8, a, b]]) } // the last: one between fewer, two before","vec![7, a, 8, b]]) }")
r("{} that open too much\", w.count","{} that open too much, {} too dear for strangers\", w.count"); r("w.found.len(), w.wrong);","w.found.len(), w.wrong, w.over);")
p.write_text(s)
