from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# where the function itself is wanted, only its name can stand
r("        if pos != LARG || !self.nosmall { let mut x = e;","        let mine = self.me > 0 && matches!(top, F::Fun(V::Clo(_, b, _)) if b == self.me);\n        // the next inner cell and rest go straight on: the branch for them is a function applied to what comes before them (they stand side by side in every order of the names)\n        let on = self.outer > 0 && pos == BODY && self.n[old.up as usize].n != Hole && matches!(self.n[old.up as usize].n, C2(a, _, _) if a == n) && matches!(self.n[self.n[old.up as usize].up as usize].n, Sp(H::Var(b), _) if b == self.nn);\n        if pos != LARG || !self.nosmall { let mut x = e;")
r("if atom && !arg &&","if mine && !matches!(v, V::Clo(_, q, _) if q == self.me) { continue } if atom && !arg &&")
r("        if pos == 9 { self.mins += old.min as i32;","        if pos == 9 || mine { self.mins += old.min as i32;")
r("        if pos == BODY && !(self.flat && old.reg > 0) {","        if pos == BODY && !on && !(self.flat && old.reg > 0) {")
r("        if lam { self.nb += 1;","        if lam && !on { self.nb += 1;")
# in main the inner list is begun at its first cell
r("_ => (true, false) } };","_ => (!(self.outer == 3 && matches!(v, V::Key(1..)) || self.outer == 2 && matches!(v, V::Sig(1..))), false) } };")
p.write_text(s)
