p='src/main.rs'; s=open(p).read()
def r(a,b,k=1):
    global s; assert s.count(a)==k,(s.count(a),a[:90]); s=s.replace(a,b)
r("open: bool, deep: usize, args: Vec<Id>, pre: u16 }","open: bool, nest: Vec<Option<Id>>, args: Vec<Id>, names: Vec<Id>, pre: u16 }")
r("then `deep` more `[o ..]` round F, each opening the first value and leaving the rest waiting","then more `[o ..]` round F (`nest`), each opening the first value (or naming that one and opening the second), with the rest waiting")
r("for _ in 0..self.deep { f = o(f) }","for x in self.nest.iter().rev() { f = o(f); if let Some(i) = x { f = lam(*i, f) } }")
r("open: false, deep: 0, args: vec![a, b], pre: 0","open: false, nest: vec![], args: vec![a, b], names: vec![], pre: 0")
i=s.index("        if matches!(self.va(v), C(..) | Leaf(_)) {"); j=s.index("    fn ends(&mut self")
s=s[:i]+'''        if let Some((ar, c)) = self.ochain(&h, v) { o.push(Src { c: e + c + if self.mini { n(0, 0) } else { n(4, 1) }, t: Some(t.clone()), open: true, nest: vec![], args: ar, names: vec![], pre: 0 }) }
        self.deeper(o, &h, need)
    }
    /// `[o F]` given v: what F gets, and what it all costs. In a record's own small problem only the part of the chain that lies in the record
    fn ochain(&mut self, h: &Help, v: Id) -> Option<(Vec<Id>, C3)> {
        let (r, c) = if self.mini { let sg = h.seg.last().unwrap().clone(); if (h.seg.iter().filter(|s| !s.is_empty()).count() > 1 || matches!(sg[0], U(UNC))) != (v == self.hole) { return None } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); (self.ev(&t, v)?.0, h.oshare()) } else { let (r, c) = self.ev(&h.t, v)?; (r, c + n(16, 5)) };
        let (a, b) = self.parts(r)?; Some((vec![a, b], c)) }
    /// for the bound: a chain through several records, and what its part in this one leads to
    fn ocross(&mut self, h: &Help, v: Id) -> Option<Id> { let last = h.seg.len() - 1; for (i, sg) in h.seg.iter().enumerate() { if i == last || sg.is_empty() || (i > 0) != (v == self.hole) { continue } let t = sg.iter().fold(var(HP), |t, &s| sterm(s, t)); if let Some((o, _)) = self.ev(&t, v) { if matches!(self.va(o), Leaf(_)) { return Some(o) } } } None }
    fn deeper(&mut self, mut o: Vec<Src>, h: &Help, need: u16) -> Vec<Src> { let mut i = 0; while i < o.len() { let q = o[i].clone(); i += 1; if q.nest.len() == 3 || q.args.is_empty() { continue }
            // in a record's own small problem the field that's opened next counts as used, and the rest of the arguments still arrive
            if self.mini { if q.pre != 0 { continue } if let Leaf(k) = self.va(q.args[0]) { let bit = 32 << *k; if need & bit != 0 { o.push(Src { pre: bit, args: q.args[1..].to_vec(), ..q.clone() }) } }
                if q.args.len() > 1 { if let Some(l) = self.ocross(h, q.args[1]) { if let Leaf(k) = self.va(l) { let bit = 32 << *k; if need & bit != 0 { let mut ar = q.args.clone(); ar.remove(1); o.push(Src { c: q.c + h.oshare(), pre: bit, args: ar, ..q.clone() }) } } } if let Some((ar, c)) = self.ochain(h, q.args[1]) { let mut names = q.names.clone(); names.push(q.args[0]); let mut nest = q.nest.clone(); nest.push(Some(q.args[0])); let mut ar = ar; ar.extend(&q.args[2..]); o.push(Src { c: q.c + c + n(4, 1), nest, args: ar, names, ..q.clone() }) } } continue }
            for skip in 0..2 { if skip < q.args.len() { if let Some((mut ar, c)) = self.ochain(h, q.args[skip]) { ar.extend(&q.args[skip + 1..]); let mut nest = q.nest.clone(); let mut names = q.names.clone(); if skip == 1 { names.push(q.args[0]); nest.push(Some(q.args[0])) } else { nest.push(None) } o.push(Src { c: q.c + c + n(4 * skip as u32, skip as u32), nest, args: ar, names, ..q.clone() }) } } } } o }
'''+s[j:]
r("fn ocall(&self) -> C3 { n(16, 5) + self.run }","fn oshare(&self) -> C3 { let k = self.seg.iter().filter(|s| !s.is_empty()).count() as u32; let c = n(16, 5) + self.run; C3 { b: c.b / k, m: c.m / k, c: c.c / k } }")
r("if named.iter().any(|&a| !matches!(self.va(a), I(_)) && self.rel(a, sub)) {","let all: Vec<Id> = named.iter().chain(&q.names).copied().collect(); if all.iter().any(|&a| !matches!(self.va(a), I(_)) && self.rel(a, sub)) {")
r("let ga = self.with(g, named, sub);","let ga = self.with(g, &all, sub);")
r("let gb = self.with(&g, &q.args, nd); let k = q.args.len() as u32;","let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&g, &all, nd); let k = q.args.len() as u32;")
r("if let Some(ar) = self.ochain(&o, self.root) { let c = o.ocall(); let q = Src { c: C3 { b: c.b - 4, m: c.m - 100, c: c.c - 16000 }, t: None, open: true, deep: 0, args: ar, pre: 0 };","if let Some((ar, c)) = self.ochain(&o, self.root) { let q = Src { c: C3 { b: c.b - 4, m: c.m - 100, c: c.c - 16000 }, t: None, open: true, nest: vec![], args: ar, names: vec![], pre: 0 };")
r("let gb = self.with(&[], &q.args, need0);","let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); let gb = self.with(&[], &all, need0);")
r("            if mini { if let Some(h) = self.help.clone() {","            if mini { if let Some(h) = self.op.clone() { if let Some(o) = self.ocross(&h, v) { for e in &es { put!(o, f, if v == self.hole { h.oshare() } else { e.c + n(4, 1) + h.oshare() }, var(o)) } } }\n                for h in self.help.clone() {")
r("help: Option<Help>, op","help: Vec<Help>, op"); r("help: None, op","help: vec![], op")
i=s.index("    /// the helper on one argument"); j=s.index("    fn ev(&mut self")
s=s[:i]+'''    /// helper i on one argument
    fn hp(&mut self, i: usize, a: Id) -> Option<(Id, C3)> { if self.mini { return None } let k = (i, a); if let Some(r) = self.hc.get(&k) { return *r } let t = self.help[i].t.clone(); let r = self.ev(&t, a); self.hc.insert(k, r); r }
'''+s[j:]
r("hc: HashMap<Id,","hc: HashMap<(usize, Id),")
r("if let Some((o, c)) = self.hp(v) { for e in &es { put!(o, f, e.c + n(16, 2) + c, ap(var(H_), e.t.clone())) } }","for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, v) { for e in &es { put!(o, f, e.c + n(16, 2) + c, ap(var(H_ + 100 * i as Id), e.t.clone())) } } }")
r("if let Some((o, c)) = self.hp(b) { end.push((M + c, o, var(H_))) }","for i in 0..self.help.len() { if let Some((o, c)) = self.hp(i, b) { end.push((M + c, o, var(H_ + 100 * i as Id))) } }")
r("w.help.as_ref().map_or(a, |h| if h.st.last() == Some(&U(b)) { a.min(h.share(M).s()) } else { a })","w.help.iter().fold(a, |a, h| if h.st.last() == Some(&U(b)) { a.min(h.share(M).s()) } else { a })")
r("if let Some(h) = &w.help { t = ap(lam(H_, t), lam(HP, h.t.clone())) }","for (i, h) in w.help.iter().enumerate() { t = ap(lam(H_ + 100 * i as Id, t), lam(HP, h.t.clone())) }")
r('w.help.as_ref().map(|h| &h.st)','w.help.iter().map(|h| &h.st).collect::<Vec<_>>()')
r("let vs: Vec<Option<Vec<St>>> = if len == 0 { vec![None] } else { chains(len).into_iter().map(Some).collect() };","""let useful = |c: &Vec<St>, op: bool| -> bool { let mut w = W::new(cap); let ctx = context(&mut w, timed); let mut seen = vec![ctx]; let mut i = 0; while i < seen.len() { let v = seen[i]; i += 1; let mut add = vec![]; for b in UNA { if let Some((o, _)) = w.un(b, v) { add.push(o) } } if let C(_, f) = w.va(v).clone() { add.extend(f) } for o in add { if w.lv[o as usize] != 0 && !seen.contains(&o) { seen.push(o) } } }
            let h = Help::new(c); seen.iter().filter(|&&v| w.ev(&h.t, v).map_or(false, |(o, _)| w.lv[o as usize] != 0 && (!op || w.parts(o).is_some()))).count() > 1 };
        let one: Vec<Vec<St>> = if len == 0 { vec![] } else { chains(len).into_iter().filter(|c| useful(c, false)).collect() }; let vs: Vec<Vec<Vec<St>>> = if len == 0 { vec![vec![]] } else if has("--two") { (0..one.len()).flat_map(|i| (0..i).map(move |j| (i, j))).map(|(i, j)| vec![one[i].clone(), one[j].clone()]).collect() } else { one.into_iter().map(|c| vec![c]).collect() };""")
r("filter(|c| c[0] == U(UNC) && !c[1..].iter().any(|s| matches!(s, U(UNC | UNB | UNI | UNL)))).map(Some)","filter(|c| (has(\"--cross\") || c[0] == U(UNC) && !c[1..].contains(&U(UNC))) && !matches!(c.last(), Some(U(UNB | UNI | UNL | HD) | CU(HD))) && useful(c, true)).map(Some)")
i=s.index("            let mut seen = vec![ctx]; let mut i = 0; while i < seen.len() { let v = seen[i]; i += 1; let mut add = vec![]; for b in UNA { if let Some((o, _)) = w.un(b, v) { add.push(o) } } if let C(_, f) = w.va(v).clone() { add.extend(f) } for o in add { if w.lv[o as usize] != 0 && !seen.contains(&o) { seen.push(o) } } }\n            let mut base"); j=s.index("            tried += 1;")
s=s[:i]+'''            let mut base = n(28 + 10, 3 + 1) + x(100, 100); for c in &st { let h = Help::new(c); base = base + h.def(); w.help.push(h) } if let Some(c) = ot { let h = Help::new(c); base = base + h.odef(); w.op = Some(h) }
'''+s[j:]
s=s.replace("{made} chains, {tried} of them sets of helpers useful twice in this part","{made} sets of value helpers, {tried} sets with openers tried in this part").replace("with one helper","with these helpers")
open(p,'w').write(s)
