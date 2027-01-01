from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# --ucase (from x-398a15/two/core): a unit as a value anywhere, and `case` on a unit is its one branch
r("                C1(b, _) => { let (h, t) = self.uncons","                C1(b, _) if v == V::U => Some(M::E(b, e)),\n                C1(b, _) => { let (h, t) = self.uncons")
r("        if let (V::Bo(_), false) = (v, small) {","        if self.uc && v == V::U && !small { let a = self.add(Hole, BR1, 0, 8); let x = self.add(C1(a, OPEN), 0, n, 0); self.n[a as usize].up = x; self.n[a as usize].reg = self.n[x as usize].reg; with!(x, 6, 1) }\n        if let (V::Bo(_), false) = (v, small) {")
r("false) = (nd, self.nodyn) {","false) = (nd, self.nodyn || self.uc) {")
r("|| v == V::U && !last ||","|| v == V::U && !last && !self.uc ||")
r("        if last && (pos == BODY || pos == BR1) { with!(Un","        if self.uc && !(last && (pos == BODY || pos == BR1)) && (pos == ARG && matches!(ws, 0 | 9) || pos == BODY || pos == BR1) { with!(Un, 10, -1) }\n        if last && (pos == BODY || pos == BR1) { with!(Un")
r("kills: u64 }","kills: u64, uc: bool }"); r("kills: 0,","kills: 0, uc: has(\"--ucase\"),")
p.write_text(s)
