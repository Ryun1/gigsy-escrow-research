"""merge.py: our changes to the coordinator's repair tool (14:16 UTC version), applied to tool/src/main.rs"""
import re
P="tool/src/main.rs"; s=open(P).read()
def r(a,b,n=1):
    global s; assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("hard: Vec<usize> }\nextern","hard: Vec<usize>, /** right programs handed back a region */ many: usize, /** a two-branch case whose second branch no first visit reaches (inside loops) is tried when what it looks at has at most this many bits */ late_: i32, /** second branches kept */ br: usize, /** the program itself came back */ back: bool }\nextern")
r("hard: vec![] };",'hard: vec![], many: get("--many", 20.) as usize, late_: get("--late", 16.) as i32, br: get("--br", 400.) as usize, back: false };')
r("nb == 2 && (seen[0] == 0 || seen[1] == 0) ||","nb == 2 && (seen[0] == 0 || seen[1] == 0 && sb > self.late_) ||")
r("s1.truncate(12);","s1.truncate(self.br);")
r("if fb >= 33 && left >= 32 || fb >= 23 && left >= 48 {","if fb >= 33 && left >= 32 || fb >= 23 && left >= 48 || fb == 4 && left >= 24 {")
r("if gfun[f] && left >= 12 {","if gfun[f] && left >= if self.ks.is_empty() { 12 } else { 8 } {")
r("for (x, c) in self.solve(&n, d, left, r + 1, 2, Some(tab.clone())) {","let gone = if fb == 4 { let me = get(&self.p, tab.e[f].id, &[]); self.ks.iter().position(|k| k.fr.is_empty() && { let mut hi = 100; ren(&k.t, &mut vec![], &mut hi) == me }) } else { None }; let out_ = gone.map(|j| (j, self.ks.remove(j))); let found_ = self.solve(&n, d, left, r + 1, 2, Some(tab.clone())); if let Some((j, k)) = out_ { self.ks.insert(j, k) } for (x, c) in found_ {")
r("|| t == *prog { continue }","|| t == *prog { if t == *prog { self.back = true } continue }")
r("if good.len() > 20 { break }","if good.len() > self.many { break }")
r("if asked >= 3000 ||","if asked >= if self.many > 20 { 60000 } else { 3000 } ||")
a='let mut b = if step >= 100 { *l + slack }'; i=s.index(a); t=s[i:].replace('*l + slack','top'); s=s[:i]+'let top = (*l + slack).min(get("--max", 1e6) as i32).max(*l); '+t
r("cx.tests = 0; cx.tabs = 0; loop {","cx.tests = 0; cx.tabs = 0; cx.back = false; loop {")
r('if done >= top { " COMPLETE" } else { "" }','format!("{}{}", if done >= top { " COMPLETE" } else { "" }, if cx.back || !best.is_empty() { " BACK" } else { "" })')
r("for (pr, bt, t) in best.iter().take(4) {",'if let Some(i) = a.iter().position(|x| x == "--dump") { use std::io::Write; let mut f = std::fs::OpenOptions::new().create(true).append(true).open(&a[i + 1]).unwrap(); for (pr, bt, t) in &best { let _ = writeln!(f, "{pr:.3}\\t{bt}\\t{}", show(t)); } continue }\n        for (pr, bt, t) in best.iter().take(4) {')
r('println!("{} regions", jobs.len());','println!("{} regions", jobs.len()); if a.iter().any(|x| x == "--jobs") { for (i, (l, p, k)) in jobs.iter().enumerate() { println!("job {i} {l} {} | keep {}", show(at(&prog, p)), k.iter().map(|q| show(at(&prog, q))).collect::<Vec<_>>().join(" ~ ")) } return }')
open(P,"w").write(s)
s=open(P).read()
r("let nt = tab.upto(b - 16);","let nt = tab.upto(if self.ks.is_empty() { b - 16 } else { b - 8 });")
r("|| fb == 4 && left >= 24 {","|| fb == 4 && left >= 8 {")
open(P,"w").write(s)
s=open(P).read()
r("let mx = b.min((b - 15).max(18));","let mx = b.min((b - 15).max(21));")
r("        // D: case on a known value","""        // constr round something new
        if mode == 0 && b >= 26 && self.cons { for tag in 0..2u8 { if self.late() { break } let (a0, a1) = (self.p.o.len(), self.p.bl.len()); let hole = self.op(Op::Hole(r + 1)); let bs = self.p.bl.len() as u32; self.p.bl.push(hole); let id = self.op(Op::Cons(tag, bs, 1)); if let Some(n) = self.expand(st, r, id) { let n: Vec<St> = n.iter().map(|x| x.0).collect(); for (x, c) in self.solve(&n, d, b - 14, r + 1, 0, Some(tab.clone())) { res.push((T::S(tag, vec![x]), c + 14)) } } undo!(); self.p.o.truncate(a0); self.p.bl.truncate(a1) } }
        // D: case on a known value""")
r("back: bool }\nextern","back: bool, cons: bool }\nextern"); r("back: false };","back: false, cons: a.iter().any(|x| x == \"--cons\") || std::fs::read_to_string(&a[2]).unwrap().split_whitespace().any(|w| w == \"s\") };")
open(P,"w").write(s)
