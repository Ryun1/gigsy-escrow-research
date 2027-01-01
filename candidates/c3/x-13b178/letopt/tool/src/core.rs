//! Cores: a right program with its names written out (knots kept), and other normal forms of it.
use crate::term::{*, N::*};
pub fn is_val(t: &T) -> bool { matches!(t.n, V(_) | L(..) | B(_) | K(_) | Z(_)) }
fn arg_pos(x: u32, t: &T) -> bool { match &t.n { A(f, a) => matches!(a.n, V(y) if y == x) || arg_pos(x, f) || arg_pos(x, a), _ => kids(t).iter().any(|k| occurs(x, k) > 0 && arg_pos(x, k)) } }
pub fn knotty(x: u32, b: &T, a: &T) -> bool { !matches!(a.n, V(_) | K(_) | B(_)) && occurs(x, b) >= 2 && arg_pos(x, b) && !matches!(ty(a), 1 | 2 | 3) }
/// a fresh copy at every use
pub fn sub_u(t: &T, x: u32, e: &T) -> T { if occurs(x, t) == 0 { return t.clone() } match &t.n { V(_) => uniq(e, &mut vec![]), _ => map(t, &mut |k| sub_u(k, x, e)) } }
/// 1 a pair or list, 2 a bool or number, 3 data or bytes, 0 unknown
pub fn ty(t: &T) -> u8 {
    let mut h = t.clone(); let mut n = 0; while let A(f, _) = &h.clone().n { h = f.clone(); n += 1 }
    match &h.n { B(b) if n == AR[*b as usize] => match BN[*b as usize] { "unConstrData" | "unListData" | "unMapData" | "dropList" | "tailList" | "mkCons" | "mkNilData" => 1, "lessThanInteger" | "lessThanEqualsInteger" | "equalsData" | "equalsInteger" | "equalsByteString" | "nullList" | "subtractInteger" | "addInteger" | "unIData" | "lookupCoin" | "lessThanByteString" | "lessThanEqualsByteString" => 2, "unBData" | "sha2_256" | "constrData" | "listData" | "iData" | "bData" | "unValueData" => 3, _ => 0 },
        C(s, b) if n == 0 && b.len() == 1 && ty(s) == 1 && matches!(b[0].n, B(7)) => 1, C(s, b) if n == 0 && b.len() == 1 && ty(s) == 1 && matches!(&b[0].n, L(_, q) if matches!(&q.n, B(1)) || matches!(&q.n, A(d, _) if matches!(d.n, B(7)))) => 1, _ => 0 }
}
pub fn red(t: &T, keep: &[u32], big: &mut bool) -> T {
    if t.sz > 1400 { *big = true } if *big { return t.clone() }
    match &t.n {
        C(s, bs) if bs.len() == 1 && matches!(&s.n, S(0, _)) => { let S(_, es) = &s.n else { unreachable!() }; red(&apps(bs[0].clone(), es), keep, big) }
        A(f, a) => { let f = red(f, keep, big); let a = red(a, keep, big);
            if let L(x, b) = &f.n { let n = occurs(*x, b); if !keep.contains(x) && !(n == 0 && !is_val(&a)) && !knotty(*x, b, &a) { return red(&sub_u(b, *x, &a), keep, big) } }
            app(f, a) }
        _ => map(t, &mut |k| red(k, keep, big)),
    }
}
/// names bound by a redex that `red` could write out: (name, uses, is a value)
pub fn lets(t: &T, o: &mut Vec<(u32, u32, bool)>) { if let A(f, a) = &t.n { if let L(x, b) = &f.n { let n = occurs(*x, b); if n > 0 && !knotty(*x, b, a) { o.push((*x, n, is_val(a))) } } } for k in kids(t) { lets(&k, o) } }
/// `\ r (case S (\ a b X))` in an applied place is `(case S (\ a b r X))`: names bound as late as they can be
/// A kept name counts as what it stands for (a `case` on it moves too).
pub fn push(t: &T, n: u32) -> T { let mut tys = vec![]; fn go(t: &T, o: &mut Vec<(u32, u8)>) { if let A(f, a) = &t.n { if let L(x, _) = &f.n { o.push((*x, ty(a))) } } if let C(s, bs) = &t.n { if ty(s) == 1 && bs.len() == 1 { if let L(_, q) = &bs[0].n { if let L(r, _) = &q.n { o.push((*r, 1)) } } } } for k in kids(t) { go(&k, o) } } go(t, &mut tys); push_(t, n, &tys) }
fn push_(t: &T, n: u32, tys: &[(u32, u8)]) -> T {
    let ty = |t: &T| if let V(x) = &t.n { tys.iter().find(|p| p.0 == *x).map_or(0, |p| p.1) } else { ty(t) }; let push = |t: &T, n: u32| push_(t, n, tys);
    match &t.n {
        A(f, x) => app(push(f, n + 1), push(x, 0)),
        L(r, b) if n > 0 => { let b2 = push(b, n - 1); if let C(s, bs) = &b2.n { if occurs(*r, s) == 0 { match ty(s) {
                1 if bs.len() == 1 => if let L(a, q) = &bs[0].n { if let L(c, z) = &q.n { return case(s.clone(), vec![lam(*a, lam(*c, push(&lam(*r, z.clone()), 1)))]) } },
                2 if bs.iter().filter(|b| !is_err(b)).count() == 1 => return case(s.clone(), bs.iter().map(|z| if is_err(z) { z.clone() } else { push(&lam(*r, z.clone()), 1) }).collect()), _ => {} } } } lam(*r, b2) }
        L(r, b) => lam(*r, push(b, if n > 0 { n - 1 } else { 0 })),
        C(s, bs) => { let q = match ty(s) { 1 => 2, _ => 0 }; case(push(s, 0), bs.iter().enumerate().map(|(i, b)| push(b, if i == 0 { n + q } else { n })).collect()) }
        _ => map(t, &mut |k| push(k, 0)),
    }
}
/// equality's sides: the one that is bound last goes second
pub fn comm(t: &T, sc: &mut Vec<u32>) -> T {
    match &t.n { L(x, b) => { sc.push(*x); let r = comm(b, sc); sc.pop(); lam(*x, r) }
        A(f, y) => { if let A(g, x) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { let d = |t: &T| free(t).iter().filter_map(|v| sc.iter().rposition(|s| s == v)).max().map_or(-1, |i| i as i32); let (p, q) = (d(x), d(y)); let (x, y) = (comm(x, sc), comm(y, sc)); return if p > q { app(app(g.clone(), y), x) } else { app(app(g.clone(), x), y) } } } let f = comm(f, sc); app(f, comm(y, sc)) }
        _ => { let k: Vec<T> = kids(t).iter().map(|k| comm(k, sc)).collect(); if k.is_empty() { t.clone() } else { with(t, k) } } }
}
