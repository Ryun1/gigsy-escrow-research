from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("smem: f64, one: bool,","smem: f64, me: u32, one: bool,"); r("over: 0, one:","over: 0, me: 0, one:")
# --self NAME: what this name stands for is always the function that has it as its first name, not yet applied to anything
r("up: u32, s: &St) -> Option<u32> {","up: u32, s: &St) -> Option<u32> { if b == self.me && b > 0 && !matches!(v, V::Clo(_, q, _) if q == b) { return None }")
r("    if let Some(k) = val(\"--kinds\")","    if let Some(k) = val(\"--self\") { w.me = w.names.iter().find(|x| x.0 == k).expect(\"--self\").1 }\n    if let Some(k) = val(\"--kinds\")")
p.write_text(s)
