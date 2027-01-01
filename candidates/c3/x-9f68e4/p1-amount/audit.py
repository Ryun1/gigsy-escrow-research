"""audit.py: copies of both tools (audit/pay, audit/lock) that test the bound. Run them with --loose, so that a bound that's too high can't hide the programs that show it.
Along every program found, at every step: what the bound says must still be spent against what the program does still spend. Prints each case where the bound is higher, and the count."""
from pathlib import Path
H=Path(__file__).resolve().parent
for name,src in (('pay',H/'loopdp'),('lock',H.parent/'synth/loopdp')):
    s=(src/'src/main.rs').read_text()
    def r(a,b,k=1):
        global s; assert s.count(a)==k,(name,s.count(a),a[:90]); s=s.replace(a,b)
    r("sp: Spine, dead: bool","sp: Spine, up: usize, dead: bool"); r("sp: None, dead: false","sp: None, up: usize::MAX, dead: false")
    r("up: None })), dead: false","up: None })), up: usize::MAX, dead: false"); r("up: sp.clone() })), dead: false","up: sp.clone() })), up: i, dead: false")
    r("            if need == 0 { if !out.iter()","""            if need == 0 && !mini { let mut j = i; loop { let l = c.s() - lb[j].c.s(); let g = lb[j].g.clone(); let h = self.h(&g, lb[j].need) + if lb[j].need == 0 { 0.0 } else { self.loose }; self.audited += 1; if h > l + 1e-6 { println!("BOUND TOO HIGH by {:.2}: {h:.2} > {l:.2}, need {}, names {:?}", h - l, lb[j].need, g.iter().map(|&i| self.va(i).clone()).collect::<Vec<_>>()) } if lb[j].up == usize::MAX { break } j = lb[j].up } }
            if need == 0 { if !out.iter()""")
    r("debug: bool, labels","debug: bool, audited: usize, labels"); r("debug: false, labels","debug: false, audited: 0, labels")
    s=s.replace("for (c, s) in r.iter() {",'println!("audited {} steps, {} programs", w.audited, r.len()); for (c, s) in r.iter() {',1)
    d=H/'audit'/name; (d/'src').mkdir(parents=True,exist_ok=True); (d/'src/main.rs').write_text(s); (d/'Cargo.toml').write_text((src/'Cargo.toml').read_text()); (d/'.gitignore').write_text('target\n')
