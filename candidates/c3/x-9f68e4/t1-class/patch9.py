from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("smem: f64, hglue: f64,","smem: f64, one: bool, flat: bool, hglue: f64,"); r("over: 0, hglue","over: 0, one: has(\"--one\"), flat: has(\"--flat\"), hglue")
# --one: a named list is taken apart once on the way to any place; --flat: no names given with [(\ a ..) ..] inside the holes that have a least size (the miss and the hit)
r("if full && q < 3 {","if full && q < 3 && !(self.one && q > 0) {")
r("        if pos == BODY { self.nb += 1; let b = self.nb;","        if pos == BODY && !(self.flat && old.reg > 0) { self.nb += 1; let b = self.nb;")
p.write_text(s)
