from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --hglue: steps from a comparison to the next one when it's reached by a hit (the first of each spend); --glue is then for a miss that stays with the same outer cell
r("fn rounds(&mut self) { self.gm = self.glue; self.gh = self.glue;","fn rounds(&mut self) { self.gm = self.glue; self.gh = self.hglue.min(self.glue);")
r("smem: f64, over: u64,","smem: f64, hglue: f64, over: u64,"); r("over: 0, names","over: 0, hglue: num(\"--hglue\", 99.0), names")
r("300.0 * (9.0 + self.gm) + 195.0 > self.smem","100.0 * (27.0 + 2.0 * self.gm + self.gh.min(self.gm)) + 195.0 > self.smem")
p.write_text(s)
q=Path('shapesF.py'); t=q.read_text()
def u(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
u("need=[q for q in ('n',) if q in n]; miss=31 if need else 23","need=[q for q in ('n',) if q in n]; others=len(n)-1-len(need); miss=(31 if need else 23)+16*others+8; glue=(4 if need else 2)+2*others+len(n)-1; kinds=','.join(f'{q}:{v}' for q,v in (('s',1),('n',2 if o=='S' else 3),('m',3 if o=='S' else 2)) if q in n)")
u("--glue 3 ","--glue {glue} --hglue 4 --kinds {kinds} ")
q.write_text(t)
