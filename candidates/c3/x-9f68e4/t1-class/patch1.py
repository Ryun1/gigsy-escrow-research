from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("fn w3(s: &St) -> i32 { match s.sc {","static mut ORD: bool = false;\n/// --bc: the run signed by the last two keys goes first (it needs every part of a program); the other two then share their first signer\nfn w3(s: &St) -> i32 { if unsafe { ORD } { return match s.sc { 0 => if s.any { 1 } else { 3 }, 1 => if !s.any { 0 } else if !s.s2 { 2 } else { 1 }, 2 => s.s2 as i32, _ => 0 } } match s.sc {")
r("let mut acc = vec![vec![1, 2], vec![1, 3], vec![2, 3],","let mut acc = if has(\"--bc\") { unsafe { ORD = true } vec![vec![2, 3], vec![1, 2], vec![1, 3]] } else { vec![vec![1, 2], vec![1, 3], vec![2, 3]] }; acc.extend([")
r("vec![4, 3, 2], vec![4, 1, 5, 2]];","vec![4, 3, 2], vec![4, 1, 5, 2]]);")
r("CUT OFF, so no find says nothing\" } else","CUT OFF\" } else")
p.write_text(s)
