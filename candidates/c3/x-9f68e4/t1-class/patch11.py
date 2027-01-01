from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("smem: f64, me: u32,","smem: f64, outer: u8, nn: u32, kk: u32, gg: u32, gs: Vec<u32>, me: u32,"); r("over: 0, me: 0,","over: 0, outer: num(\"--outer\", 0.0) as u8, nn: 0, kk: 0, gg: 0, gs: vec![], me: 0,")
# --outer K (3: the signers' loop is outside, 2: the keys'): which lists can be empty where, in a spend that must open. In the miss the inner rest n can (so a case on it needs both branches), the outer rest and any other list can't
# (one branch); in main none needs a second branch.
r("if full && q < 3 && !(self.one && q > 0) {","let (c1, c2) = if self.outer == 0 { (true, true) } else { let isn = matches!(nd, Sp(H::Var(b), _) if b == self.nn); match self.n[n as usize].reg { 1 => (!isn, isn), 2 => (true, true), _ => (true, false) } };\n            if c1 && full && q < 3 && !(self.one && q > 0) {")
r("if q == 0 && !small && !matches!(nd, Sp(H::K | H::S, _)) {","if c2 && q == 0 && !small && !matches!(nd, Sp(H::K | H::S, _)) {")
# --full k: always the whole inner list; --mine g: the outer function itself, however many of its first values it has got
r("if b == self.me && b > 0","if b == self.kk && b > 0 && !matches!(v, V::Key(0) | V::Sig(0)) { return None } if b == self.gg && b > 0 && !matches!(v, V::Clo(_, q, _) if self.gs.contains(&q)) { return None } if b == self.me && b > 0")
r("    if let Some(k) = val(\"--self\")","    let last = |w: &W, k: &str| w.names.iter().rev().find(|x| x.0 == k).expect(k).1; if w.outer > 0 { w.nn = last(&w, \"n\") } if let Some(k) = val(\"--full\") { w.kk = last(&w, &k) }\n    if let Some(k) = val(\"--mine\") { w.gg = last(&w, &k); let mut y = w.gg; let n = w.n.iter().position(|x| matches!(x.n, Lam(b, _) if b == w.gg)).unwrap(); let mut i = n; loop { w.gs.push(y); let u = w.n[i].up as usize; if let Lam(b, z) = w.n[u].n { if z == i as u32 && u != i { y = b; i = u; continue } } break } let mut i = n; while let Lam(_, z) = w.n[i].n { if let Lam(b, _) = w.n[z as usize].n { w.gs.push(b) } i = z as usize } }\n    if let Some(k) = val(\"--self\")")
p.write_text(s)
q=Path('shapesN.py'); t=q.read_text()
def u(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
u("--self h ","--self h --outer {3 if o=='S' else 2} --full k {'--mine g ' if 'g' in n else ''}")
q.write_text(t)
q=Path('shapesF.py'); t=q.read_text()
u("--kinds {kinds} ","--kinds {kinds} --self s --outer {3 if o=='S' else 2} ")
q.write_text(t)
