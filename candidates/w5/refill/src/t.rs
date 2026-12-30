//! Owned terms: reading tokens, printing, sizes, positions.
use crate::m::*;
#[derive(Clone, Debug, PartialEq)]
pub enum T { Fo(Box<T>), De(Box<T>), Rw(u8), V(u8), L(u8, Box<T>), A(Box<T>, Box<T>), C(Box<T>, Vec<T>), S(u8, Vec<T>), B(u8), I(i64), U, Bo(bool), Dc, E, H(u8) }
use T::*;
pub static DC: std::sync::OnceLock<u32> = std::sync::OnceLock::new();
pub fn read(s: &str) -> T {
    fn go(it: &mut std::str::SplitWhitespace, d: u8) -> T { let mut nx = || it.next().unwrap(); match nx() { "f" => Fo(Box::new(go(it, d))), "d" => De(Box::new(go(it, d))), "r" => { let s = nx(); Rw(BN.iter().position(|b| *b == s).unwrap() as u8) } "v" => V(nx().parse().unwrap()), "l" => L(d, Box::new(go(it, d + 1))), "a" => { let f = go(it, d); A(Box::new(f), Box::new(go(it, d))) } "b" => { let s = nx(); B(BN.iter().position(|b| *b == s).unwrap_or_else(|| panic!("{s}")) as u8) } "e" => E, "ku" => U, "kt" => Bo(true), "kf" => Bo(false),
        "ki" => I(nx().parse().unwrap()), "kd" => { assert_eq!(nx(), "82d87980d87a80"); Dc } "c" => { let n: usize = nx().parse().unwrap(); let s = go(it, d); C(Box::new(s), (0..n).map(|_| go(it, d)).collect()) } "s" => { let t = nx().parse().unwrap(); let n: usize = nx().parse().unwrap(); S(t, (0..n).map(|_| go(it, d)).collect()) } x => panic!("{x}") } }
    go(&mut s.split_whitespace(), 0)
}
pub fn add(p: &mut P, t: &T) -> u32 {
    let o = match t { Fo(x) => { let x = add(p, x); Op::Force(x) } De(x) => { let x = add(p, x); Op::Delay(x) } Rw(b) => Op::Raw(*b), V(s) => Op::Var(*s), L(s, b) => { let b = add(p, b); Op::Lam(*s, b) } A(f, x) => { let f = add(p, f); let x = add(p, x); Op::App(f, x) } C(s, b) => { let s = add(p, s); let v: Vec<u32> = b.iter().map(|x| add(p, x)).collect(); let st = p.bl.len() as u32; p.bl.extend(&v); Op::Case(s, st, v.len() as u8) }
        S(t, b) => { let v: Vec<u32> = b.iter().map(|x| add(p, x)).collect(); let st = p.bl.len() as u32; p.bl.extend(&v); Op::Cons(*t, st, v.len() as u8) } B(b) => Op::Bi(*b), I(i) => Op::Con(crate::m::V::I(*i)), U => Op::Con(crate::m::V::U), Bo(b) => Op::Con(crate::m::V::Bo(*b)), Dc => Op::Con(crate::m::V::D(*DC.get().unwrap())), E => Op::Err, H(r) => Op::Hole(*r) };
    p.o.push(o); p.o.len() as u32 - 1
}
pub fn get(p: &P, i: u32, h: &[Option<T>]) -> T {
    match p.o[i as usize] { Op::Force(x) => Fo(Box::new(get(p, x, h))), Op::Delay(x) => De(Box::new(get(p, x, h))), Op::Raw(b) => Rw(b), Op::Var(s) => V(s), Op::Lam(s, b) => L(s, Box::new(get(p, b, h))), Op::App(f, x) => A(Box::new(get(p, f, h)), Box::new(get(p, x, h))), Op::Case(s, b, n) => C(Box::new(get(p, s, h)), (0..n as u32).map(|j| get(p, p.bl[(b + j) as usize], h)).collect()), Op::Cons(t, b, n) => S(t, (0..n as u32).map(|j| get(p, p.bl[(b + j) as usize], h)).collect()),
        Op::Bi(b) => B(b), Op::Err => E, Op::Hole(r) => h.get(r as usize).cloned().flatten().unwrap_or(H(r)), Op::Con(v) => match v { crate::m::V::I(i) => I(i), crate::m::V::U => U, crate::m::V::Bo(b) => Bo(b), crate::m::V::D(_) => Dc, _ => panic!() } }
}
pub fn bits(t: &T, a: u32) -> u32 { match t { Fo(x) | De(x) => bits(x, a + 4), Rw(_) => a + 11, V(_) => a + 12, L(_, b) => bits(b, a + 4), A(f, x) => bits(x, bits(f, a + 4)), B(b) => a + 11 + 4 * FO[*b as usize] as u32, E => a + 4, H(_) => a, U => a + 10, Bo(_) => a + 11, I(i) => { let mut z = if *i >= 0 { 2 * *i as u64 } else { (-2 * *i - 1) as u64 }; let mut b = 8; while z > 127 { z >>= 7; b += 8 } a + 10 + b }
    Dc => ((a + 10) / 8 + 1) * 8 + 8 * 8 + 8, C(s, b) => { let mut a = bits(s, a + 4); for x in b { a = bits(x, a + 1) } a + 1 } S(_, b) => { let mut a = a + 12; for x in b { a = bits(x, a + 1) } a + 1 } } }
pub fn kids(t: &T) -> Vec<&T> { match t { L(_, b) | Fo(b) | De(b) => vec![b], A(f, x) => vec![f, x], C(s, b) => { let mut v: Vec<&T> = vec![s]; v.extend(b.iter()); v } S(_, b) => b.iter().collect(), _ => vec![] } }
pub fn kid_mut(t: &mut T, i: usize) -> &mut T { match t { L(_, b) | Fo(b) | De(b) => b, A(f, x) => if i == 0 { f } else { x }, C(s, b) => if i == 0 { s } else { &mut b[i - 1] }, S(_, b) => &mut b[i], _ => panic!() } }
pub fn at<'a>(t: &'a T, p: &[usize]) -> &'a T { let mut t = t; for &i in p { t = kids(t)[i] } t }
pub fn put(t: &T, p: &[usize], x: T) -> T { let mut r = t.clone(); { let mut m = &mut r; for &i in p { m = kid_mut(m, i) } *m = x } r }
pub fn depth(t: &T, p: &[usize]) -> u8 { let mut t = t; let mut d = 0; for &i in p { if let L(..) = t { d += 1 } t = kids(t)[i] } d }
pub fn paths(t: &T, at: &mut Vec<usize>, out: &mut Vec<Vec<usize>>) { out.push(at.clone()); for (i, k) in kids(t).iter().enumerate() { at.push(i); paths(k, at, out); at.pop(); } }
pub fn free(t: &T, bound: &mut Vec<u8>, out: &mut Vec<u8>) { match t { V(s) => if !bound.contains(s) && !out.contains(s) { out.push(*s) }, L(s, b) => { bound.push(*s); free(b, bound, out); bound.pop(); } _ => for k in kids(t) { free(k, bound, out) } } }
/// rename: free symbols through m; inner binders to fresh high symbols
pub fn ren(t: &T, m: &mut Vec<(u8, u8)>, c: &mut u8) -> T { match t { Fo(x) => Fo(Box::new(ren(x, m, c))), De(x) => De(Box::new(ren(x, m, c))), V(s) => V(m.iter().rev().find(|p| p.0 == *s).map(|p| p.1).unwrap_or(*s)), L(s, b) => { let n = *c; *c += 1; m.push((*s, n)); let b = ren(b, m, c); m.pop(); L(n, Box::new(b)) } A(f, x) => { let f = ren(f, m, c); A(Box::new(f), Box::new(ren(x, m, c))) } C(s, b) => { let s = ren(s, m, c); C(Box::new(s), b.iter().map(|x| ren(x, m, c)).collect()) } S(t, b) => S(*t, b.iter().map(|x| ren(x, m, c)).collect()), _ => t.clone() } }
/// binder symbols back to levels
pub fn norm(t: &T, m: &mut Vec<(u8, u8)>) -> T { match t { Fo(x) => Fo(Box::new(norm(x, m))), De(x) => De(Box::new(norm(x, m))), V(s) => V(m.iter().rev().find(|p| p.0 == *s).map(|p| p.1).unwrap_or(*s)), L(s, b) => { let n = m.len() as u8; m.push((*s, n)); let b = norm(b, m); m.pop(); L(n, Box::new(b)) } A(f, x) => A(Box::new(norm(f, m)), Box::new(norm(x, m))), C(s, b) => C(Box::new(norm(s, m)), b.iter().map(|x| norm(x, m)).collect()), S(t, b) => S(*t, b.iter().map(|x| norm(x, m)).collect()), _ => t.clone() } }
pub fn show(t: &T) -> String { match t { Fo(x) => format!("(! {})", show(x)), De(x) => format!("(~ {})", show(x)), Rw(b) => format!("RAW{}", BN[*b as usize]), V(s) => format!("v{s}"), L(..) => { let mut s = "(\\".to_string(); let mut t = t; while let L(x, b) = t { s += &format!(" v{x}"); t = b } s + " " + &show(t) + ")" } A(..) => { let mut xs = vec![]; let mut t = t; while let A(f, x) = t { xs.push(x); t = f } let mut s = "[".to_string() + &show(t); for x in xs.iter().rev() { s += " "; s += &show(x) } s + "]" }
    C(s, b) => format!("(case {}{})", show(s), b.iter().map(|x| " ".to_string() + &show(x)).collect::<String>()), S(t, b) => format!("(constr {t}{})", b.iter().map(|x| " ".to_string() + &show(x)).collect::<String>()), B(b) => format!("#{}", BN[*b as usize]), I(i) => i.to_string(), U => "unit".into(), Bo(b) => b.to_string(), Dc => "(data 82d87980d87a80)".into(), E => "error".into(), H(r) => format!("?{r}") } }
