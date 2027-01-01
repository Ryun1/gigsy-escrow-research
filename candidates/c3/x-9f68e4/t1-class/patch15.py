from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("{ self.over += 1; return }\n","{ true } else { false }; if dear { self.over += 1; if self.dears.len() >= 3 && p >= self.dears[2].0 { return } }\n")
r("let z = self.strangers(); if z[0].0","let z = self.strangers(); let dear = if z[0].0")
r("self.found.push((p, l)); if","if dear { self.dears.push((p, l)); self.dears.sort_by(|a, b| a.0.total_cmp(&b.0)); self.dears.truncate(3); return }\n        self.found.push((p, l)); if")
r("found: Vec<(f64, String)>,","found: Vec<(f64, String)>, dears: Vec<(f64, String)>,"); r("found: vec![],","found: vec![], dears: vec![],")
r("for (_, l) in w.wrongs.iter()","for (_, l) in &w.dears { println!(\"DEAR {l}\") } for (_, l) in w.wrongs.iter()")
p.write_text(s)
