"""build.py: makes loopdp/src/main.rs for the shop and the swap from ../synth/loopdp/src/main.rs (kept as it is). Every replacement must match exactly once."""
from pathlib import Path
H=Path(__file__).resolve().parent; s=(H.parent/'synth/loopdp/src/main.rs').read_text()
def r(a,b,k=1):
    global s; assert s.count(a)==k,(s.count(a),a[:100]); s=s.replace(a,b)
def cut(a,b,new,keep=True):
    global s; i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("//! loopdp:","use std::","""//! loopdp for the shop and the swap: whole programs from nothing. Made by ../build.py from ../../synth/loopdp; see ../memo.md.
//! loopdp shop|swap --beat X [--cap 6] [--show 5] [--loose L] [--bodies LEN] [--openers LEN] [--cross] [--two] [--part I/N]
//! All costs are sums over the two scored transactions; run() halves them. A miss in the shop's second one happens at whichever test on an output comes first,
//! so everything a round does up to the end of that test runs 3 times in all, the rest twice (swap: no miss, all twice).
//! The two tests on an output are one bool, `(case T1 false T2)`, and a miss is `[(case r s) s]`; the loop is `[(\\\\ g [(case L g) g]) F]`, F getting element, rest, itself.
""".replace("\\\\\\\\","\\\\").replace("\\\\ g","\\ g"))
r("enum Val { C(u8, Vec<Id>), DB(u8), DI(u8), DS, SL, By(u8), Num(u8), Atom(u16), L(Vec<Id>), P(u8, Id), I(i32), K(u16, bool), Leaf(u8) }",
  "enum Val { C(u8, Vec<Id>), DA(u8), DB(u8), DI, DS, SL, DM, SM, DV, XU, By(u8), Num, Coin, Atom(u16), L(Vec<Id>), P(u8, Id), I(i32), K(u32, bool), Leaf(u8) }\n// DA: an address (0 the datum's, 1 the output's). DB, By: policy, name. DI, Num: the amount asked. DS, SL: the outputs. DM, SM: the redeemers. DV, XU: the output's value. Coin: how much it pays")
r("Unit, Err }\ntype T","Unit, Err, Emp, Fal }\ntype T")
s=s.replace("u16","u32").replace("Atom(u32)","Atom(u16)").replace("let mut k = 0u32; let mut at","let mut k = 0u16; let mut at").replace("w.id(Atom(i as u32))","w.id(Atom(i as u16))")
r("fn run(self) -> f64 { self.m as f64 * 0.0577 + self.c as f64 * 0.0000721 }","fn run(self) -> f64 { (self.m as f64 * 0.0577 + self.c as f64 * 0.0000721) / 2.0 } fn rate(self, k: u32) -> C3 { C3 { b: self.b, m: self.m / 2 * k, c: self.c / 2 * k } }")
r("C3 { b, m: 100 * steps, c: 16000 * steps }","C3 { b, m: 200 * steps, c: 32000 * steps }")
r("const fn x(m: u32, c: u32) -> C3 { C3 { b: 0, m, c } }","const fn x(m: u32, c: u32) -> C3 { C3 { b: 0, m: 2 * m, c: 2 * c } }")
r("const ITE: u8 = 12;","const ITE: u8 = 12; const UNM: u8 = 13; const UNV: u8 = 14; const LEQ: u8 = 11; const COIN: u8 = 15; const CHL: u8 = 16;")
r("const NAME: [&str; 13]","const NAME: [&str; 17]"); r('"ifThenElse"];','"ifThenElse", "unMapData", "unValueData", "lookupCoin", "chooseList"];')
r("const FO: [u32; 13] = [1, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1];","const FO: [u32; 17] = [1, 1, 1, 0, 0, 0, 0, 2, 0, 0, 0, 0, 1, 0, 0, 0, 2];")
r("const UNA: [u8; 7] = [HD, TL, UNC, UNB, UNI, UNL, SND];","const UNA: [u8; 9] = [HD, TL, UNC, UNB, UNI, UNL, SND, UNM, UNV];")
cut("// facts to prove:","const M: C3","""// facts to prove: an output has the address, it pays enough, one redeemer. INL: in the loop, no test on the output done; IN2: one of the two done, inside the bool
const ADDR: u32 = 1; const PAY: u32 = 2; const ONE: u32 = 4; const INL: u32 = 8; const IN2: u32 = 16; const LOOP: u32 = ADDR | PAY; const INN: u32 = INL | IN2;
// what a value contains
const A0: u32 = 1; const A1: u32 = 2; const PR: u32 = 4; const PN: u32 = 8; const OUTS: u32 = 16; const REDS: u32 = 1 << 20; const XV: u32 = 1 << 21;
const LEQ_C: C3 = x(1, 43837); const EQD_C: C3 = x(1, 1880192); const CHL_C: C3 = x(32, 132994); // two addresses with a stake key: 36 words
""")
cut("fn leaves(need","fn bi(b","""fn leaves(need: u32) -> u32 { (need & !31) | if need & ADDR != 0 { A0 | if need & INN != 0 { A1 } else { OUTS } } else { 0 } | if need & PAY != 0 { PR | PN | if need & INN != 0 { XV } else { OUTS } } else { 0 } | if need & ONE != 0 { REDS } else { 0 } }
""")
r("Loop(T, Id), Sig(T), Nop","Loop(T, Src), One(T), Two(T), Nop")
r("(Some(t), true) => ap(o(f), t.clone()), _ => o(f) }","(Some(t), true) => ap(o(f), t.clone()), (None, true) => o(f), _ => f }")
r("fn close(mut s: Spine, end: T) -> T { let mut t = end;","fn close(mut s: Spine, end: T) -> T { let mut t = end; let mut hit = None;")
cut("    Sp::Sig(e) =>"," }; s = l.up","""    // the second test ends the bool: what a hit does goes outside it
    Sp::Two(e) => { hit = Some(t); e.clone() } Sp::One(e) => Rc::new(Tm::Case(Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Fal), t])), vec![ap(cas(&var(R_), var(S_)), var(S_)), hit.take().unwrap()])),
    Sp::Loop(l, q) => ap(lam(G_, ap(cas(l, var(G_)), var(G_))), q.term(q.args.iter().rev().fold(t, |t, &a| lam(a, t))))""")
# struct
r("pick: bool, timed: bool, hole: Id, miss: Option<(u32, u32)>, elem: Id, root: Id","swap: bool, hole: Id, elem: Id, rs: (Id, Id), root: Id"); r("pick: true, timed: false, hole: Id::MAX, miss: None, elem: Id::MAX, root","swap: false, hole: Id::MAX, elem: Id::MAX, rs: (Id::MAX, Id::MAX), root")
cut("DB(k) | By(k) => if *k == 0 { OWN }","_ => 0 };","DA(k) => if *k == 0 { A0 } else { A1 }, DB(_) | By(_) => PN, DI | Num => PR, DS | SL => OUTS, DM | SM => REDS, DV | XU | Coin => XV, Leaf(k) => 32 << k, ")
r("(UNI, DI(k)) => (self.id(Num(k)), x(32, 20744)),","(UNI, DI) => (self.id(Num), x(32, 20744)), (UNM, DM) => (self.id(SM), x(32, 24623)), (UNV, DV) => (self.id(XU), if self.swap { C3 { b: 0, m: 244, c: 2112776 } } else { x(56, 480690) }),")
# tail of the redeemers is a test: empty is good
r("fn rel(&self, i: Id, need: u32) -> bool {","fn rel(&self, i: Id, need: u32) -> bool { if i == self.rs.0 || i == self.rs.1 { return false }")
# bound
i=s.index("        let has = |w: &W, v: Val|") if "        let has = |w: &W, v: Val|" in s else s.index("        let conv = |w: &W"); j=s.index("        let r = (fixed + self.open(g, use_)).max(0.0) - self.loose;")
s=s[:i]+'''        let conv = |w: &W, b: u8, k: u32| -> f64 { let a = (n(15, 2) + x(32, k)).s(); w.help.iter().fold(a, |a, h| if h.st.last() == Some(&U(b)) { a.min(h.share(M).s()) } else { a }) }; let has = |w: &W, v: Val| w.ix.get(&v).map_or(false, |i| g.contains(i));
        let mut fixed = 0.0; let mut want: Vec<Id> = vec![]; let m = M.s(); let inl = need & INN != 0;
        let eq = n(19, 3) + EQD_C; let look = if self.swap { n(23, 4) + x(1, 248283) } else { n(66, 6) + x(1, 238839) }; let unv = n(15, 2) + if self.swap { C3 { b: 0, m: 244, c: 2112776 } } else { x(56, 480690) };
        if need & LOOP != 0 && !inl { let t = self.tries; fixed += (n(103, 1) + n(0, 6) + n(0, 2) + n(0, 1).rate(t) + n(0, 6).rate(t - 2)).s(); if has(self, SL) { fixed += m } else { fixed += conv(self, UNL, 25933); let d = self.id(DS); want.push(d) } fixed += self.rec(0, 4, &[0, 1], &[], true) }
        if need & LOOP != 0 && need & IN2 == 0 { let t = self.tries; fixed += (n(18, 0) + n(0, 1).rate(t)).s() + eq.run().min(unv.run() + look.run()) * (t - 2) as f64 / 2.0 }
        if need & ADDR != 0 { fixed += eq.s(); let d = self.id(DA(0)); want.push(d); if inl { let d = self.id(DA(1)); want.push(d) } }
        if need & PAY != 0 { fixed += (n(19, 3) + LEQ_C).s(); if has(self, Num) { fixed += m } else { fixed += conv(self, UNI, 20744); let d = self.id(DI); want.push(d) }
            if has(self, Coin) { fixed += m } else { fixed += look.s(); if has(self, XU) { fixed += m } else { fixed += unv.s(); if inl { let d = self.id(DV); want.push(d) } } if self.swap { for k in 0..2 { if has(self, By(k)) { fixed += m } else { fixed += conv(self, UNB, 20142); let d = self.id(DB(k)); want.push(d) } } } } }
        // one redeemer: a pick in place of the head that would have been taken there (from what an opener hands on, or from a list), which the record's own problem already pays for
        if need & ONE != 0 { fixed += if self.op.is_some() { (n(9, 2) + CHL_C).s() } else { (n(16, 3) + CHL_C).s() - x(32, 83150).s() }; if has(self, SM) { fixed += m } else { fixed += conv(self, UNM, 24623); let d = self.id(DM); want.push(d) } }
        let use_ = want;
'''+s[j:]
r("unit: f64,","unit: f64, tries: u32,"); r("unit: M.s(),","unit: M.s(), tries: 2,")
r("if w.is_empty() || w == [self.root] {","if w.is_empty() || w.contains(&self.root) && w.len() == 1 || w.contains(&self.elem) {")
r("let r = *recs.iter().find","if recs.is_empty() { return 1e6 } let r = *recs.iter().find")
r(" w.timed = self.timed && self.pick;"," w.swap = self.swap;")
s=s.replace("s.push(100), L(l)","s.push(100), L(l)")
# solve
cut("        let tri = self.miss.is_some()","let key = (g.to_vec(), need, tri);","        let tri = false; "); 
r("let av = if need & INL != 0 { need & !(SIG | INL) } else { need };","let av = if need & INN != 0 { need & ONE } else { need };")
r("let (v, f) = nx.remove(0);","let (v, f) = nx.remove(0); let sm = self.va(v) == &SM; if sm { for k in r.keys() { if *k != (v, f) && !nx.contains(k) && matches!(self.va(k.0), L(_) | P(..) | C(..)) { nx.push(*k) } } }")
r("let lc = n(4 * named.len() as u32, named.len() as u32); let f = f | q.pre; let left = av & !f;","""let lc = n(4 * named.len() as u32, named.len() as u32); let f = f | q.pre; let left = av & !f;""")
r("for q in self.srcs(v, e.c, &e.t, av & !f) { let (named, last)","""for q in self.srcs(v, e.c, &e.t, av & !f) {
                // the pick: the first of two values if there's one redeemer, otherwise the second, a list
                if !mini && av & ONE & !f != 0 && q.args.len() == 2 && !matches!(self.va(q.args[0]), I(_)) { let maps: Vec<(u32, Vec<Ent>)> = r.iter().filter(|(k, _)| k.1 & (f | ONE) == 0 && self.va(k.0) == &SM).map(|(k, z)| (k.1, z.clone())).collect(); for (h, z) in maps { for z in z { put!(q.args[0], f | h | ONE, q.c + z.c + n(10, 2) + nd(CHL) + CHL_C, q.term(cas(&z.t, lam(X_, bi(CHL))))) } } }
                let (named, last)""")
r("if all.iter().any(|&a| !matches!","if (sub & LOOP == 0 || sub & LOOP == LOOP) && all.iter().any(|&a| !matches!")
cut("            if let Some((a, b)) = self.parts(v) {\n                if mini && self.timed","            if mini { if let Some(h)","")
cut("            // comparisons, and a list","        }\n        let r = Rc::new(r); self.memo","""            // the redeemers after the first: none is good
            if av & ONE & !f != 0 && self.va(v) == &SM { let k = self.id(K(ONE, true)); for e in &es { put!(k, f, e.c + n(4, 1) + nd(TL) + x(32, 81663), ap(bi(TL), e.t.clone())) } }
            if self.va(v) == &XU && !self.swap { let k = self.id(Coin); for e in &es { put!(k, f, e.c + n(55, 5) + nd(COIN) + x(1, 238839), ap(ap(ap(bi(COIN), Rc::new(Tm::Emp)), Rc::new(Tm::Emp)), e.t.clone())) } }
            let ks: Vec<Key> = r.keys().copied().collect();
            if self.swap && matches!(self.va(v), XU | By(_)) { let of = |w: &W, z: Val| -> Vec<Key> { ks.iter().copied().filter(|k| w.va(k.0) == &z).collect() }; let (us, ps, ns) = (of(self, XU), of(self, By(0)), of(self, By(1))); let k = self.id(Coin);
                for u in &us { for p in &ps { for q in &ns { if u.1 & p.1 | u.1 & q.1 | p.1 & q.1 != 0 || ![*u, *p, *q].contains(&(v, f)) { continue } let (a, b, c) = (r[u].clone(), r[p].clone(), r[q].clone()); for a in &a { for b in &b { for c in &c { put!(k, u.1 | p.1 | q.1, a.c + b.c + c.c + n(12, 3) + nd(COIN) + x(1, 248283), ap(ap(ap(bi(COIN), b.t.clone()), c.t.clone()), a.t.clone())) } } } } } } }
            for (w, h) in ks { if f & h != 0 || !r.contains_key(&(w, h)) || need & INN == 0 { continue } for (p, q, fp, fq) in [(v, w, f, h), (w, v, h, f)] {
                let o = match (self.va(p), self.va(q)) { (DA(1), DA(0)) if need & ADDR != 0 => Some((EQD, ADDR, EQD_C)), (Num, Coin) if need & PAY != 0 => Some((LEQ, PAY, LEQ_C)), _ => None };
                if let Some((b, fact, c)) = o { let k = self.id(K(fact, true)); let (ps, qs) = (r[&(p, fp)].clone(), r[&(q, fq)].clone()); for y in &ps { for z in &qs { put!(k, f | h, y.c + z.c + n(8, 2) + nd(b) + c, ap(ap(bi(b), y.t.clone()), z.t.clone())) } } } } }
""")
cut("match self.va(v) { K(SIG, _)","_ => {} } if need == 0","""match self.va(v) { K(ONE, _) => return n(11, 1).s() + self.h(&self.with(g, &[], need & !ONE), need & !ONE), K(k, _) => { let nd = after(need, *k); return if need & INL != 0 { n(18, 1).s() } else { 0.0 } + self.h(&if nd & INN != 0 { self.with(g, &[], nd) } else { g.to_vec() }, nd).min(if nd & INN == 0 && nd != 0 { 0.0 } else { 1e9 }) } """)
r("fn dom(a: C3","/// what's left once this test on the output is done\nfn after(need: u32, k: u32) -> u32 { if need & INL != 0 { need & !(k | INL) | IN2 } else { need & !(k | IN2) } }\nfn dom(a: C3")
# search
r("struct Lb { g: Vec<Id>, need: u32, c: C3, l: C3, sp: Spine, dead: bool } // l: spent since the loop was entered","struct Lb { g: Vec<Id>, need: u32, out: Vec<Id>, c: C3, sp: Spine, dead: bool } // out: the names a hit still sees, once the bool has begun")
r("vec![Lb { g: g0.to_vec(), need: need0, c: C3::default(), l: C3::default(), sp: None, dead: false }]","vec![Lb { g: g0.to_vec(), need: need0, out: vec![], c: C3::default(), sp: None, dead: false }]")
r("let mut at: HashMap<(Vec<Id>, u32), Vec<usize>> = HashMap::new(); at.insert((g0.to_vec(), need0), vec![0]);","let mut at: HashMap<(Vec<Id>, u32, Vec<Id>), Vec<usize>> = HashMap::new(); at.insert((g0.to_vec(), need0, vec![]), vec![0]);")
r(" let lim = self.miss;\n","\n")
r("at.entry((gb.clone(), need0)).or_default()","at.entry((gb.clone(), need0, vec![])).or_default()"); r("lb.push(Lb { g: gb, need: need0, c, l: C3::default(), sp:","lb.push(Lb { g: gb, need: need0, out: vec![], c, sp:")
r("let (g, need, c, l, sp) = (lb[i].g.clone(), lb[i].need, lb[i].c, lb[i].l, lb[i].sp.clone());","let (g, need, c, sp, outer) = (lb[i].g.clone(), lb[i].need, lb[i].c, lb[i].sp.clone(), lb[i].out.clone());")
r("let inl = need & INL != 0;","let inl = need & INL != 0; let rt = if inl { self.tries } else { 2 }; let t = self.tries;")
r("let mut to: Vec<(Vec<Id>, u32, C3, Sp)> = vec![];","let mut to: Vec<(Vec<Id>, u32, C3, Sp, Vec<Id>)> = vec![]; let ec = e.c.rate(rt);")
cut("                        K(SIG, _) if inl =>" if "                        K(SIG, _) if inl =>" in s else "K(SIG, _) if inl =>","Leaf(k) if left","""K(ONE, _) if left & ONE != 0 => { let nd = left & !ONE; to.push((self.with(&g, &[], nd), nd, n(11, 1).rate(rt), Sp::Test(e.t.clone(), true), if nd & IN2 != 0 { vec![] } else { outer.clone() })) }
                        K(k, _) if k != ONE && need & INN != 0 => { let nd = after(left, k); if inl { let o = if nd & ONE != 0 { self.with(&g, &[], ONE) } else { vec![] }; to.push((self.with(&g, &[], nd), nd, n(18, 1).rate(t), Sp::One(e.t.clone()), o)) } else { to.push((if nd & ONE != 0 { outer.clone() } else { vec![] }, nd, C3::default(), Sp::Two(e.t.clone()), vec![])) } }
                        """)
r("to.push((self.with(&g, &[], nd), nd, C3::default(), Sp::Nop)) }","to.push((self.with(&g, &[], nd), nd, C3::default(), Sp::Nop, vec![])) }")
cut("SL if left & SIG != 0 && !inl =>","_ => {} }","""SL if left & LOOP == LOOP && need & INN == 0 => { let nd = left | INL; let (r, s) = self.rs; let q = Src { c: C3::default(), t: None, open: false, nest: vec![], args: vec![self.elem, r, s], names: vec![], pre: 0 }; let qs = if let Some(o) = self.op.clone() { self.deeper(vec![q], &o, nd) } else { vec![q] };
                            for q in qs { let lead = q.nest.iter().take_while(|x| x.is_none()).count() as u32; let k = q.args.len() as u32; let all: Vec<Id> = q.args.iter().chain(&q.names).copied().collect(); if !all.contains(&r) || !all.contains(&s) { continue }
                                // made once: the openers' arguments in front and the first lambda. Every round: the rest
                                let once = n(0, 3 * lead + 1); let round = q.c + n(4 * k, k); let round = C3 { b: round.b, m: round.m - once.m, c: round.c - once.c };
                                to.push((self.with(&g, &all, nd), nd, n(95, 6) + once + round.rate(t) + n(0, 1).rate(t) + n(0, 6).rate(t - 2), { let mut q = q; for a in q.args.iter_mut() { if *a == r { *a = R_ } else if *a == s { *a = S_ } } Sp::Loop(e.t.clone(), q) }, vec![])) } }
                        """)
r("to.push((gb, nd, q.c + n(4 * k, k), Sp::Src(q))) } } }","to.push((gb, nd, (q.c + n(4 * k, k)).rate(rt), Sp::Src(q), outer.clone())) } } }")
r("to.push((self.with(&g, &[v], left), left, n(8, 2), Sp::Let(e.t.clone(), v))) }","to.push((self.with(&g, &[v], left), left, n(8, 2).rate(rt), Sp::Let(e.t.clone(), v), outer.clone())) }")
cut("for (gb, nd, k, s) in to {","                } }\n        }\n        out.sort_by","""for (gb, nd, k, s, ou) in to { if gb.len() > self.cap { continue } let cc = c + ec + k; let hh = self.h(&gb, nd); if cc.s() + hh > bud { continue }
                        let ou = if nd & ONE != 0 { ou } else { vec![] }; let r = at.entry((gb.clone(), nd, ou.clone())).or_default(); if r.iter().any(|&j| dom(lb[j].c, cc, tri, mini)) { continue }
                        r.retain(|&j| { let kill = dom(cc, lb[j].c, tri, mini); if kill { lb[j].dead = true } !kill });
                        r.push(lb.len()); hp.push((z(cc.s() + hh), lb.len())); lb.push(Lb { g: gb, need: nd, out: ou, c: cc, sp: Some(Rc::new(Ln { sp: s, up: sp.clone() })), dead: false }) }
""")
# show, bits
r('Tm::Err => "error".into() }','Tm::Err => "error".into(), Tm::Emp => "$".into(), Tm::Fal => "false".into() }')
r("fn price(c: C3)","""/// the exact size: an empty string starts on a whole byte, so it needs the position
fn at_bit(t: &T, at: u32) -> u32 { match &**t { Tm::Var(_) => at + 12, Tm::Lam(_, b) => at_bit(b, at + 4), Tm::App(f, x) => at_bit(x, at_bit(f, at + 4)), Tm::Case(s, b) => b.iter().fold(at_bit(s, at + 4), |a, x| at_bit(x, a + 1)) + 1, Tm::Bi(b) => at + nd(*b).b, Tm::Int(_) => at + 18, Tm::Unit => at + 10, Tm::Fal => at + 11, Tm::Err => at + 4, Tm::Emp => ((at + 10) / 8 + 1) * 8 + 8 } }
/// price with the size as it is, before rounding up
fn real(t: &T, c: C3) -> (u32, f64) { let b = at_bit(t, 24); (b, price(C3 { b, ..c })) }
fn price(c: C3)""")
# main
cut("fn context(","fn main() {","""fn context(w: &mut W, swap: bool) -> Id {
    // the context: Constr 0 [tx, redeemer, Constr 1 [reference, Constr 0 [datum]]]
    w.swap = swap; w.tries = if swap { 2 } else { 3 }; let mut k = 0u16; let mut at = |w: &mut W| { k += 1; w.id(Atom(k)) }; let mut tx: Vec<Id> = (0..16).map(|_| at(w)).collect(); tx[2] = w.id(DS); tx[9] = w.id(DM);
    let mut d = vec![w.id(DA(0))]; if swap { d.push(w.id(DB(0))); d.push(w.id(DB(1))) } d.push(w.id(DI)); let datum = w.id(C(0, d)); let a = w.id(DA(1)); let v = w.id(DV); let q = at(w); let q2 = at(w); w.elem = w.id(C(0, vec![a, v, q, q2])); w.rs = (at(w), at(w));
    let t = w.id(C(0, tx)); let red = at(w); let re = at(w); let some = w.id(C(0, vec![datum])); let info = w.id(C(1, vec![re, some])); let ctx = w.id(C(0, vec![t, red, info])); w.root = ctx; ctx
}
""")
s=s.replace('let timed = a[0] == "time-lock";','let timed = match a[0].as_str() { "swap" => true, "shop" => false, _ => panic!("shop or swap") };').replace("if timed { SIG | TIME } else { SIG }","LOOP | ONE")
cut("let set = |w: &mut W| {","\n",'let set = |w: &mut W| { w.loose = get("--loose", 0.0); w.debug = has("--debug") };')
s=s.replace('get("--cap", 5.0)','get("--cap", 6.0)')
# ideal size decides what is kept; the real one is printed
s=s.replace("for (c, s) in r.iter() { let p = price(*c + base); if p <= beat { top.push((p, c.b + base.b,","for (c, s) in r.iter() { if price(*c + base) <= beat { let (b, p) = real(&whole(&w, ctx, s), *c + base); top.push((p, b,")
s=s.replace('println!("{p:.2} {b} bits, helper {h}: {s}")','println!("{p:.2} {b} bits, helper {h}: {s}"); if *p > beat + 0.005 { println!("   (only with better padding)") }')
r('println!("{p:.2} {} bits, run {:.2}, {} mem, {} cpu: {}", c.b, c.run(), c.m, c.c,','let (b, p) = real(&whole(&w, ctx, s), *c); println!("{p:.2} {b} bits ({} with the best padding), run {:.2}, {} mem, {} cpu: {}", c.b, c.run(), c.m / 2, c.c / 2,')
r("m: c.m - 100, c: c.c - 16000","m: c.m - 200, c: c.c - 32000")
s=s.replace("in 1..9 {","in 1..10 {").replace("(1..9).map(|i| (i, n(18, 1)","(1..10).map(|i| (i, n(18, 1)")
r("            tried += 1;","            tried += 1; if has(\"--bounds\") { let h = w.h(&[ctx], LOOP | ONE); println!(\"{:.1} {:?} {:?}\", h + 93.5 + base.s(), st, ot); continue }")

# which wanted fields are records themselves: only those can be swallowed by an opener or by the next part of a helper's chain
r("fn rec(&mut self, tag: u8, len: usize, u: &[usize], s: &[u8], hole: bool)","fn rec(&mut self, tag: u8, len: usize, u: &[usize], s: &[u8], hole: bool, sub: u32)")
r("let k = (tag, len, u.to_vec(), s.to_vec(), hole);","let k = (tag, len, u.to_vec(), s.to_vec(), hole, sub);")
r("small: HashMap<(u8, usize, Vec<usize>, Vec<u8>, bool), f64>","small: HashMap<(u8, usize, Vec<usize>, Vec<u8>, bool, u32), f64>, sub: u32")
r("small: HashMap::new()","small: HashMap::new(), sub: 0"); r("w.swap = self.swap;","w.swap = self.swap; w.sub = sub;")
r("self.rec(0, 4, &[0, 1], &[], true)","self.rec(0, 4, &[0, 1], &[], true, 0)")
r("self.rec(tag, f.len(), &u, &s, false)","self.rec(tag, f.len(), &u, &s, false, sub)"); r("self.rec(tag, f.len(), &u, &s, true)","self.rec(tag, f.len(), &u, &s, true, sub)")
r("let mut best = 1e6f64;","let sub = u.iter().enumerate().fold(0u32, |a, (j, &i)| if matches!(self.va(f[i]), C(..)) { a | 1 << j } else { a }); let mut best = 1e6f64;")
r("if let Leaf(k) = self.va(q.args[0]) { let bit = 32 << *k; if need & bit != 0 {","if let Leaf(k) = self.va(q.args[0]) { let bit = 32 << *k; if need & bit != 0 && self.sub >> *k & 1 == 1 {")
r("if matches!(self.va(o), Leaf(_)) { return Some(o) }","if let Leaf(k) = self.va(o) { if self.sub >> *k & 1 == 1 { return Some(o) } }")
r("if let Some((o, _)) = self.ev(&t, v) { let c = h.share(if hole","if let Some((o, _)) = self.ev(&t, v) { if let (Leaf(k), Some(nx)) = (self.va(o), h.seg.get(i + 1)) { if (nx[0] == U(UNC)) != (self.sub >> *k & 1 == 1) { continue } } let c = h.share(if hole")
r("if let Some((o, _)) = self.ev(&t, b) { let c = h.share(M);","if let Some((o, _)) = self.ev(&t, b) { if let (Leaf(k), Some(nx)) = (self.va(o), h.seg.get(i + 1)) { if (nx[0] == U(UNC)) != (self.sub >> *k & 1 == 1) { continue } } let c = h.share(M);")

# --forma: the counter's loop instead, `[(\\ s [s s L]) (\\ s l (case l F))]`: the rest of the list waits, a miss is `[s s]` and a hit `(\\ _ ..)`
r("One(T), Two(T), Nop","One(T, bool), Two(T), Nop"); r("Loop(T, Src),","Loop(T, Src, bool),")
r("Sp::One(e) => Rc::new(","Sp::One(e, true) => Rc::new(Tm::Case(Rc::new(Tm::Case(e.clone(), vec![Rc::new(Tm::Fal), t])), vec![ap(var(S_), var(S_)), lam(X_, hit.take().unwrap())])),\n    Sp::One(e, false) => Rc::new(")
r("Sp::Loop(l, q) => ap(","Sp::Loop(l, q, true) => ap(lam(S_, ap(ap(var(S_), var(S_)), l.clone())), lam(S_, lam(G_, cas(&var(G_), q.term(q.args[..q.args.len() - 1].iter().rev().fold(t, |t, &a| lam(a, t))))))),\n    Sp::Loop(l, q, false) => ap(")
r("Sp::One(e.t.clone())","Sp::One(e.t.clone(), self.forma)")
r("let q = Src { c: C3::default(), t: None, open: false, nest: vec![], args: vec![self.elem, r, s],","let fa = self.forma; let q = Src { c: C3::default(), t: None, open: false, nest: vec![], args: if fa { vec![self.elem, r] } else { vec![self.elem, r, s] },")
r("if !all.contains(&r) || !all.contains(&s) { continue }","""if fa { if *q.args.last().unwrap() != r { continue } let round = q.c + n(4 * (k - 1), k - 1) + n(0, 4); let mut q = q; let e2 = e.t.clone(); let l = q.args.len(); q.args[l - 1] = R_;
                                    to.push((self.with(&g, &all, nd), nd, n(105, 8) + round.rate(t) + n(0, 4).rate(t - 2), Sp::Loop(e2, q, true), vec![])); continue }
                                if !all.contains(&r) || !all.contains(&s) { continue }""")
r("Sp::Loop(e.t.clone(), q) }","Sp::Loop(e.t.clone(), q, false) }")
r("swap: bool, hole","swap: bool, forma: bool, hole"); r("swap: false, hole","swap: false, forma: false, hole"); r('w.debug = has("--debug")','w.debug = has("--debug"); w.forma = has("--forma")')
(H/'loopdp/src/main.rs').write_text(s)
