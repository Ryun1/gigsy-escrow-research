from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# what's still to be written: the two lists, a unit, names of what's been given a name; each needs a place of its own, and a place that isn't there yet costs 4 bits more
r("        let once = self.inl.iter()","""        let (mut need, mut leaves, mut holes, mut unit) = (0, 0, 0, false); for (i, x) in self.n.iter().enumerate().skip(1) { match x.n { Hole => holes += 1, Un | Disc(_) => unit = true, Let(b, a, _) => { let w = if self.inl.contains(&b) || !matches!(self.n[a as usize].n, Lam(..)) { 1 } else { 2 }; let l = (w - self.uses[b as usize] as i32).max(0); leaves += l; need += 12 * l } _ => {} } let _ = i; }
        let lists = 2 - self.pk as i32 - self.ps as i32; leaves += lists; need += 12 * lists; if !unit { leaves += 1; need += 10 } need += if leaves > holes { 4 * (leaves - holes) } else { 4 * (holes - leaves) }; let more = more.max(need - self.mins);
        let once = self.inl.iter()""")
# the kinds of the names the start gives, by their letters: n the inner list's rest, m the outer one's, s a function
r("    if has(\"--inline\") {","    if let Some(k) = val(\"--kinds\") { for q in k.split(',') { let (n, v) = q.split_once(':').unwrap(); let b = w.names.iter().find(|x| x.0 == n).expect(n).1; w.so[b as usize] = v.parse().unwrap() } }\n    if has(\"--inline\") {")
r("sc.push((nm, b));","sc.push((nm.clone(), b)); self.names.push((nm, b));"); r("smem: f64, over: u64,","smem: f64, over: u64, names: Vec<(String, u32)>,"); r("over: 0, par:","over: 0, names: vec![], par:")
# strangers: also after both; and cpu
r("(steps * 100.0 +","if t < 0.9 { return (0.0, 0.0) } (steps * 100.0 +")
r("fn strangers(&mut self) -> [(f64, f64); 2] { let mut o = [(0.0, 0.0); 2]; for i in 0..self.probes.len() / 3 { let (a, b, c) = (self.cost(3 * i), self.cost(3 * i + 1), self.cost(3 * i + 2)); for (j, x) in [(0, b), (1, c)]","fn strangers(&mut self) -> [(f64, f64); 3] { let mut o = [(0.0, 0.0); 3]; for i in 0..self.probes.len() / 4 { let (a, b, c, d) = (self.cost(4 * i), self.cost(4 * i + 1), self.cost(4 * i + 2), self.cost(4 * i + 3)); for (j, x) in [(0, b), (1, c), (2, d)]")
r("vec![7, a, 8, b]])","vec![7, a, 8, b], vec![a, 7, b, 8]])")
r("if z[0].0 > self.smem || z[1].0 > self.smem * 1.5 {","if z[0].0 > self.smem || z[1].0 > self.smem * 1.5 || z[2].0 > self.smem * 0.5 || self.smem < 1e8 && (z[0].1 > 1.95e6 || z[1].1 > 2.9e6 || z[2].1 > 0.98e6) {")
r("{:.0}/{:.2}M run","{:.0}/{:.2}M {:.0}/{:.2}M run"); r("z[1].0, z[1].1 / 1e6,","z[1].0, z[1].1 / 1e6, z[2].0, z[2].1 / 1e6,")
# a stranger between the two is compared with all three keys, and each time a miss follows
r("let l = self.lbb(&r); if l > self.under { return } let z = self.par","let l = self.lbb(&r); if l > self.under || 300.0 * (9.0 + self.gm) + 195.0 > self.smem && self.tk == 0 { return } let z = self.par")
p.write_text(s)
