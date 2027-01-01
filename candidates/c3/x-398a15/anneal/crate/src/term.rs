//! Named terms, printing, sizes.
use std::cell::Cell; use std::rc::Rc; use std::collections::HashMap;
#[derive(Clone, PartialEq, Eq, Hash, Debug)]
pub enum K { I(i64), Y(Vec<u8>), U, B(bool), D(Vec<u8>), Nil }
#[derive(Clone, Debug)]
pub enum N { V(u32), L(u32, T), A(T, T), C(T, Vec<T>), S(u32, Vec<T>), F(T), Z(T), B(u8), K(K), E }
#[derive(Debug)]
pub struct Nd { pub n: N, pub sz: u32, /** a filter for the variables read below: a clear bit means not there */ pub m: u128 }
#[inline] fn bit(x: u32) -> u128 { 1 << (x.wrapping_mul(0x9E3779B1) >> 25) }
pub type T = Rc<Nd>;
use N::*;
pub const BN: [&str; 38] = ["headList", "tailList", "unConstrData", "unListData", "unIData", "unBData", "equalsData", "dropList", "lookupCoin", "unValueData", "lessThanEqualsInteger", "lessThanInteger", "equalsInteger",
    "listData", "iData", "bData", "constrData", "mkCons", "fstPair", "sndPair", "nullList", "equalsByteString", "chooseUnit", "ifThenElse", "chooseList", "unMapData", "addInteger", "subtractInteger", "lessThanEqualsByteString", "lessThanByteString", "mkNilData",
    "sha2_256", "valueContains", "multiplyInteger", "divideInteger", "", "", ""];
pub const FO: [u8; 38] = [1, 1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 2, 1, 0, 1, 1, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
pub const AR: [u8; 38] = [1, 1, 1, 1, 1, 1, 2, 2, 3, 1, 2, 2, 2, 1, 1, 1, 2, 2, 1, 1, 1, 2, 2, 3, 3, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 0, 0, 0];
pub const HEAD: u8 = 0; pub const TAIL: u8 = 1; pub const UNC: u8 = 2; pub const EQD: u8 = 6; pub const DROP: u8 = 7;
thread_local! { static CTR: Cell<u32> = Cell::new(1); }
pub fn fresh(p: u32) -> u32 { CTR.with(|c| { let n = c.get(); c.set((n + 1) & 0xffffff); (p & 0xff000000) | n }) }
pub static NMS: std::sync::RwLock<Vec<String>> = std::sync::RwLock::new(Vec::new());
/// binder names are kept (interned in the top byte) so that subterms of one program can be planted in another
pub fn base(s: &str) -> u32 { let s = s.split('_').next().unwrap().trim_end_matches(|c: char| c.is_ascii_digit()); let s = if s.is_empty() { "u" } else { s }; let i = NMS.read().unwrap().iter().position(|x| x == s); (match i { Some(i) => i, None => { let mut n = NMS.write().unwrap(); match n.iter().position(|x| x == s) { Some(i) => i, None => if n.len() < 250 { n.push(s.to_string()); n.len() - 1 } else { 0 } } } } as u32) << 24 }
fn name(x: u32) -> String { NMS.read().unwrap()[(x >> 24) as usize].clone() }
pub fn mk(n: N) -> T {
    let sz = 1 + match &n { L(_, b) | F(b) | Z(b) => b.sz, A(f, x) => f.sz + x.sz, C(s, bs) => s.sz + bs.iter().map(|b| b.sz).sum::<u32>(), S(_, bs) => bs.iter().map(|b| b.sz).sum(), _ => 0 };
    let m = match &n { V(x) => bit(*x), L(_, b) | F(b) | Z(b) => b.m, A(f, x) => f.m | x.m, C(s, bs) => bs.iter().fold(s.m, |m, b| m | b.m), S(_, bs) => bs.iter().fold(0, |m, b| m | b.m), _ => 0 };
    Rc::new(Nd { n, sz, m })
}
pub fn v(x: u32) -> T { mk(V(x)) }
pub fn lam(x: u32, b: T) -> T { mk(L(x, b)) }
pub fn lams(ns: &[u32], mut b: T) -> T { for &n in ns.iter().rev() { b = lam(n, b) } b }
pub fn app(f: T, x: T) -> T { mk(A(f, x)) }
pub fn apps(mut f: T, xs: &[T]) -> T { for x in xs { f = app(f, x.clone()) } f }
pub fn case(s: T, b: Vec<T>) -> T { mk(C(s, b)) }
pub fn bi(b: u8) -> T { mk(B(b)) }
pub fn err() -> T { mk(E) }
pub fn is_err(t: &T) -> bool { matches!(t.n, E) }
pub fn let_(x: u32, e: T, b: T) -> T { app(lam(x, b), e) }
pub fn letc(es: Vec<T>, ns: &[u32], b: T) -> T { case(mk(S(0, es)), vec![lams(ns, b)]) }
pub fn kids(t: &T) -> Vec<T> { match &t.n { L(_, b) | F(b) | Z(b) => vec![b.clone()], A(f, x) => vec![f.clone(), x.clone()], C(s, bs) => { let mut r = vec![s.clone()]; r.extend(bs.iter().cloned()); r } S(_, bs) => bs.clone(), _ => vec![] } }
pub fn with(t: &T, mut k: Vec<T>) -> T {
    match &t.n { L(x, _) => lam(*x, k.pop().unwrap()), F(_) => mk(F(k.pop().unwrap())), Z(_) => mk(Z(k.pop().unwrap())), A(..) => { let x = k.pop().unwrap(); app(k.pop().unwrap(), x) } C(..) => { let s = k.remove(0); case(s, k) } S(i, _) => mk(S(*i, k)), _ => t.clone() }
}
pub fn map(t: &T, f: &mut dyn FnMut(&T) -> T) -> T {
    let p = |a: &T, b: &T| Rc::ptr_eq(a, b);
    match &t.n { V(_) | B(_) | K(_) | E => t.clone(), L(x, b) => { let r = f(b); if p(&r, b) { t.clone() } else { lam(*x, r) } } A(g, a) => { let r = f(g); let s = f(a); if p(&r, g) && p(&s, a) { t.clone() } else { app(r, s) } }
        C(s, bs) => { let r = f(s); let q: Vec<T> = bs.iter().map(|b| f(b)).collect(); if p(&r, s) && q.iter().zip(bs).all(|(a, b)| p(a, b)) { t.clone() } else { case(r, q) } }
        _ => { let k = kids(t); let r: Vec<T> = k.iter().map(|x| f(x)).collect(); if k.iter().zip(&r).all(|(a, b)| p(a, b)) { t.clone() } else { with(t, r) } } }
}
pub fn occurs(x: u32, t: &T) -> u32 {
    if t.m & bit(x) == 0 { return 0 }
    match &t.n { V(y) => (*y == x) as u32, L(y, b) => if *y == x { 0 } else { occurs(x, b) }, A(f, a) => occurs(x, f) + occurs(x, a), C(s, bs) => occurs(x, s) + bs.iter().map(|b| occurs(x, b)).sum::<u32>(), S(_, bs) => bs.iter().map(|b| occurs(x, b)).sum(), F(b) | Z(b) => occurs(x, b), _ => 0 }
}
pub fn sub(t: &T, x: u32, e: &T) -> T { if t.m & bit(x) == 0 { return t.clone() } match &t.n { V(y) => if *y == x { e.clone() } else { t.clone() }, L(y, _) if *y == x => t.clone(), _ => map(t, &mut |k| sub(k, x, e)) } }
pub fn fv(t: &T, bound: &mut Vec<u32>, out: &mut Vec<u32>) {
    match &t.n { V(x) => if !bound.contains(x) && !out.contains(x) { out.push(*x) }, L(x, b) => { bound.push(*x); fv(b, bound, out); bound.pop(); } A(f, a) => { fv(f, bound, out); fv(a, bound, out) } C(s, bs) => { fv(s, bound, out); for b in bs { fv(b, bound, out) } } S(_, bs) => for b in bs { fv(b, bound, out) }, F(b) | Z(b) => fv(b, bound, out), _ => {} }
}
pub fn free(t: &T) -> Vec<u32> { let mut o = vec![]; fv(t, &mut vec![], &mut o); o }
pub fn uniq(t: &T, m: &mut Vec<(u32, u32)>) -> T {
    match &t.n {
        V(x) => match m.iter().rev().find(|p| p.0 == *x) { Some(p) if p.1 != *x => v(p.1), _ => t.clone() },
        L(x, b) => { let n = fresh(*x); m.push((*x, n)); let r = uniq(b, m); m.pop(); lam(n, r) }
        _ => map(t, &mut |k| uniq(k, m)),
    }
}
/// alpha equality; free variables by name
pub fn aeq(a: &T, b: &T, m: &mut Vec<(u32, u32)>) -> bool {
    if a.sz != b.sz { return false } if m.is_empty() && Rc::ptr_eq(a, b) { return true }
    match (&a.n, &b.n) {
        (V(x), V(y)) => { for p in m.iter().rev() { if p.0 == *x || p.1 == *y { return p.0 == *x && p.1 == *y } } x == y }
        (L(x, p), L(y, q)) => { m.push((*x, *y)); let r = aeq(p, q, m); m.pop(); r }
        (A(f, x), A(g, y)) => aeq(f, g, m) && aeq(x, y, m),
        (C(s, p), C(r, q)) => p.len() == q.len() && aeq(s, r, m) && p.iter().zip(q).all(|(x, y)| aeq(x, y, m)),
        (S(i, p), S(j, q)) => i == j && p.len() == q.len() && p.iter().zip(q).all(|(x, y)| aeq(x, y, m)),
        (F(p), F(q)) | (Z(p), Z(q)) => aeq(p, q, m), (B(x), B(y)) => x == y, (K(x), K(y)) => x == y, (E, E) => true, _ => false,
    }
}
pub fn eq(a: &T, b: &T) -> bool { aeq(a, b, &mut vec![]) }
/// subterm by preorder index, with the binders above it
pub fn at(t: &T, mut i: u32, sc: &mut Vec<u32>) -> T {
    let mut t = t.clone();
    loop { if i == 0 { return t } i -= 1; if let L(x, _) = &t.n { sc.push(*x) } let mut nx = None; for k in kids(&t) { if i < k.sz { nx = Some(k); break } i -= k.sz } t = nx.unwrap(); }
}
pub fn put(t: &T, i: u32, e: &T) -> T { if i == 0 { return e.clone() } let mut j = i - 1; let mut done = false; let k = kids(t).iter().map(|k| if done { k.clone() } else if j < k.sz { done = true; put(k, j, e) } else { j -= k.sz; k.clone() }).collect(); with(t, k) }
pub fn bits(t: &T, a: u32) -> u32 {
    match &t.n { V(_) => a + 12, L(_, b) | F(b) | Z(b) => bits(b, a + 4), A(f, x) => bits(x, bits(f, a + 4)), B(b) => a + 11 + 4 * FO[*b as usize] as u32, E => a + 4,
        C(s, bs) => { let mut a = bits(s, a + 4); for b in bs { a = bits(b, a + 1) } a + 1 }
        S(_, bs) => { let mut a = a + 12; for b in bs { a = bits(b, a + 1) } a + 1 }
        K(k) => match k { K::I(n) => { let mut z = if *n >= 0 { 2 * *n as u64 } else { (-2 * *n - 1) as u64 }; let mut b = 8; while z > 127 { z >>= 7; b += 8 } a + 10 + b } K::U => a + 10, K::B(_) => a + 11, K::Y(y) => ((a + 10) / 8 + 1) * 8 + 8 * (y.len() as u32 + (y.len() as u32 + 254) / 255) + 8, K::D(y) => ((a + 10) / 8 + 1) * 8 + 8 * (y.len() as u32 + (y.len() as u32 + 254) / 255) + 8, K::Nil => a + 21 } }
}
/// size without the filler before Data constants
fn rb(t: &T, a: u32) -> u32 {
    match &t.n { V(_) => a + 12, L(_, b) | F(b) | Z(b) => rb(b, a + 4), A(f, x) => rb(x, rb(f, a + 4)), B(b) => a + 11 + 4 * FO[*b as usize] as u32, E => a + 4,
        C(s, bs) => { let mut a = rb(s, a + 4); for b in bs { a = rb(b, a + 1) } a + 1 }
        S(_, bs) => { let mut a = a + 12; for b in bs { a = rb(b, a + 1) } a + 1 }
        K(k) => match k { K::I(n) => { let mut z = if *n >= 0 { 2 * *n as u64 } else { (-2 * *n - 1) as u64 }; let mut b = 8; while z > 127 { z >>= 7; b += 8 } a + 10 + b } K::U => a + 10, K::B(_) => a + 11, K::Y(y) => a + 10 + 8 * (y.len() as u32 + (y.len() as u32 + 254) / 255) + 8, K::D(y) => a + 10 + 8 * (y.len() as u32 + (y.len() as u32 + 254) / 255) + 8, K::Nil => a + 21 } }
}
pub fn rbits(t: &T) -> u32 { rb(t, 24) }
pub fn closed(t: &T, sc: &mut Vec<u32>) -> bool { let mut o = vec![]; fv(t, sc, &mut o); o.is_empty() }
/// alpha-invariant hash
pub fn hash(t: &T, sc: &mut Vec<u32>) -> u64 {
    let mix = |h: u64, x: u64| (h.rotate_left(23) ^ x).wrapping_mul(0x9E3779B97F4A7C15);
    match &t.n { V(x) => { let i = sc.iter().rev().position(|y| y == x).unwrap_or(999); mix(1, i as u64) } L(x, b) => { sc.push(*x); let h = hash(b, sc); sc.pop(); mix(2, h) }
        B(b) => mix(3, *b as u64), E => mix(4, 0), K(k) => mix(5, match k { K::I(n) => *n as u64, K::U => 1 << 40, K::B(b) => 2 << 40 | *b as u64, K::Y(y) => y.iter().fold(3 << 40, |h, c| mix(h, *c as u64)), K::D(y) => y.iter().fold(5 << 40, |h, c| mix(h, *c as u64)), K::Nil => 4 << 40 }),
        A(..) | C(..) | S(..) | F(_) | Z(_) => { let mut h = match &t.n { A(..) => 6, C(_, b) => 70 + b.len() as u64, S(i, b) => 700 + 10 * *i as u64 + b.len() as u64, F(_) => 8, _ => 9 }; for k in kids(t) { h = mix(h, hash(&k, sc)) } h } }
}
pub fn show(t: &T) -> String {
    let mut m = HashMap::new(); let mut c = 0; fn nm(x: u32, m: &mut HashMap<u32, String>, c: &mut u32) -> String { m.entry(x).or_insert_with(|| { *c += 1; format!("{}{}", name(x), c) }).clone() }
    fn go(t: &T, m: &mut HashMap<u32, String>, c: &mut u32) -> String {
        match &t.n { V(x) => nm(*x, m, c), L(..) => { let mut s = "(\\".to_string(); let mut t = t.clone(); while let L(x, b) = &t.clone().n { s += " "; s += &nm(*x, m, c); t = b.clone() } s + " " + &go(&t, m, c) + ")" }
            A(..) => { let mut xs = vec![]; let mut t = t.clone(); while let A(f, x) = &t.clone().n { xs.push(x.clone()); t = f.clone() } let mut s = "[".to_string() + &go(&t, m, c); for x in xs.iter().rev() { s += " "; s += &go(x, m, c) } s + "]" }
            C(s, bs) => { let mut r = "(case ".to_string() + &go(s, m, c); for b in bs { r += " "; r += &go(b, m, c) } r + ")" } S(i, bs) => { let mut r = format!("(constr {i}"); for b in bs { r += " "; r += &go(b, m, c) } r + ")" }
            F(b) => format!("(! {})", go(b, m, c)), Z(b) => format!("(~ {})", go(b, m, c)), B(b) => format!("#{}", BN[*b as usize]), E => "error".into(), K(k) => match k { K::I(n) => n.to_string(), K::U => "unit".into(), K::B(b) => b.to_string(), K::Y(y) => if y.is_empty() { "$".into() } else { format!("(bytes {})", hex(y)) }, K::D(y) => format!("(data {})", hex(y)), K::Nil => "nil".into() } }
    }
    go(t, &mut m, &mut c)
}
pub fn hex(b: &[u8]) -> String { b.iter().map(|x| format!("{x:02x}")).collect() }
fn unhex(r: &str) -> Vec<u8> { (0..r.len() / 2).map(|i| u8::from_str_radix(&r[2 * i..2 * i + 2], 16).unwrap()).collect() }
/// prefix tokens written by lab/c3/cases.py: a variable is the level of its binder
pub fn read(s: &str) -> T {
    let mut it = s.split_whitespace();
    fn go<'a>(it: &mut dyn Iterator<Item = &'a str>, sc: &mut Vec<u32>) -> T {
        let mut nx = || it.next().unwrap();
        match nx() { "v" => v(sc[nx().parse::<usize>().unwrap()]), "l" => { let x = fresh(base("v")); sc.push(x); let b = go(it, sc); sc.pop(); lam(x, b) } "a" => { let f = go(it, sc); let x = go(it, sc); app(f, x) }
            "c" => { let n: usize = nx().parse().unwrap(); let s = go(it, sc); let b = (0..n).map(|_| go(it, sc)).collect(); case(s, b) } "s" => { let i: u32 = nx().parse().unwrap(); let n: usize = nx().parse().unwrap(); let b = (0..n).map(|_| go(it, sc)).collect(); mk(S(i, b)) }
            "b" => { let s = nx(); bi(BN.iter().position(|b| *b == s).unwrap_or_else(|| panic!("the moves search has no builtin {s}")) as u8) } "e" => err(), "ki" => mk(K(K::I(nx().parse().unwrap()))), "ky" => mk(K(K::Y(unhex(&nx()[1..])))), "kd" => mk(K(K::D(unhex(nx())))),
            "ku" => mk(K(K::U)), "kt" => mk(K(K::B(true))), "kf" => mk(K(K::B(false))), "kn" => mk(K(K::Nil)), x => panic!("token {x}") }
    }
    go(&mut it, &mut vec![])
}

/// back to the tokens that read() takes
pub fn tok(t: &T) -> String { fn go(t: &T, sc: &mut Vec<u32>, o: &mut String) { match &t.n { V(x) => { let i = sc.iter().rposition(|y| y == x).unwrap(); o.push_str(&format!("v {i} ")) } L(x, b) => { o.push_str("l "); sc.push(*x); go(b, sc, o); sc.pop(); } A(f, x) => { o.push_str("a "); go(f, sc, o); go(x, sc, o) }
    C(s, b) => { o.push_str(&format!("c {} ", b.len())); go(s, sc, o); for x in b { go(x, sc, o) } } S(i, b) => { o.push_str(&format!("s {i} {} ", b.len())); for x in b { go(x, sc, o) } } B(b) => o.push_str(&format!("b {} ", BN[*b as usize])), E => o.push_str("e "),
    K(k) => o.push_str(&match k { K::I(n) => format!("ki {n} "), K::Y(y) => format!("ky x{} ", hex(y)), K::D(y) => format!("kd {} ", hex(y)), K::U => "ku ".into(), K::B(b) => if *b { "kt ".into() } else { "kf ".into() }, K::Nil => "kn ".into() }), F(_) | Z(_) => panic!("no force") } }
    let mut o = String::new(); go(t, &mut vec![], &mut o); o.trim_end().to_string() }
