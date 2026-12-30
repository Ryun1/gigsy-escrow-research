//! One step that edits a helper and its callers together. Nothing here knows a particular helper: bindings, call sites and shared outer steps are all read off the term.
use crate::term::{*, N::*, K as Kc}; use crate::moves; use crate::gen::{Cx, spine}; use std::collections::HashMap;
type Em<'a> = &'a mut dyn FnMut(T, &'static str);
/// every variable bound to a known term, with the place of that term: plain lets, several lets in one application, and case (constr 0 ..)
pub fn bindings(root: &T) -> Vec<(u32, u32, T)> {
    fn go(t: &T, i: u32, pend: &mut Vec<(u32, T)>, o: &mut Vec<(u32, u32, T)>) { match &t.n {
        A(f, a) => { let j = i + 1 + f.sz; go(a, j, &mut vec![], o); pend.push((j, a.clone())); go(f, i + 1, pend, o) }
        L(x, b) => { if let Some((j, e)) = pend.pop() { o.push((*x, j, e)) } go(b, i + 1, pend, o) }
        C(s, bs) => { let mut k = i + 1 + s.sz; if let (S(0, es), 1) = (&s.n, bs.len()) { let mut j = i + 2; let mut q = vec![]; for e in es { go(e, j, &mut vec![], o); q.push((j, e.clone())); j += e.sz } let mut p = std::mem::take(pend); q.reverse(); p.extend(q); go(&bs[0], k, &mut p, o) }
            else { go(s, i + 1, &mut vec![], o); for b in bs { go(b, k, &mut vec![], o); k += b.sz } } }
        _ => { let mut k = i + 1; for c in kids(t) { go(&c, k, &mut vec![], o); k += c.sz } } } }
    let mut o = vec![]; go(root, 0, &mut vec![], &mut o); o
}
/// an outer step: a function given the value, an argument given to the value, or a case on it. Names that stand for builtins are written out, so that a step means the same everywhere
#[derive(Clone)] enum W { F(T), G(T), Q(Vec<T>) }
impl W {
    fn on(&self, z: &T) -> T { match self { W::F(f) => app(f.clone(), z.clone()), W::G(a) => app(z.clone(), a.clone()), W::Q(b) => case(z.clone(), b.clone()) } }
    fn same(&self, o: &W) -> bool { match (self, o) { (W::F(a), W::F(b)) | (W::G(a), W::G(b)) => eq(a, b), (W::Q(a), W::Q(b)) => a.len() == b.len() && a.iter().zip(b).all(|(x, y)| eq(x, y)), _ => false } }
    fn free(&self) -> Vec<u32> { match self { W::F(a) | W::G(a) => free(a), W::Q(b) => b.iter().flat_map(|x| free(x)).collect() } }
    fn small(&self) -> bool { match self { W::F(a) | W::G(a) => a.sz <= 24, W::Q(b) => b.iter().map(|x| x.sz).sum::<u32>() <= 24 } }
}
/// the ways to read t as step(inner), with the place of inner relative to t
fn views(t: &T, al: &HashMap<u32, T>) -> Vec<(W, u32)> { let r = |u: &T| al.iter().fold(u.clone(), |u, (x, e)| if occurs(*x, &u) > 0 { sub(&u, *x, e) } else { u }); let mut o = vec![];
    match &t.n { A(f, a) => { o.push((W::F(r(f)), 1 + f.sz)); o.push((W::G(r(a)), 1)); if let A(g, b) = &f.n { if matches!(g.n, B(6 | 12 | 21)) { let _ = b; o.push((W::F(app(g.clone(), r(a))), 2 + g.sz)) } } }
        C(s, bs) if !matches!(s.n, S(..)) => o.push((W::Q(bs.iter().map(|b| r(b)).collect()), 1)), _ => {} } o }
fn ident() -> T { let x = fresh(0); lam(x, v(x)) }
/// q waiting for p arguments, with the step put around its result
fn wrap(w: &W, q: &T, p: usize) -> T { let ys: Vec<u32> = (0..p).map(|_| fresh(0)).collect(); let a: Vec<T> = ys.iter().map(|y| v(*y)).collect(); let b = match &q.n { L(x, b) if p == 1 => sub(b, *x, &a[0]), _ => apps(q.clone(), &a) }; lams(&ys, w.on(&b)) }
/// where a helper may end: every body of a function and every branch of a case, errors aside; with the variables bound inside the helper above it
fn ends(e: &T) -> Vec<(u32, Vec<u32>)> { fn go(t: &T, i: u32, tail: bool, sc: &mut Vec<u32>, o: &mut Vec<(u32, Vec<u32>)>) { if tail && !matches!(t.n, L(..) | E) { o.push((i, sc.clone())) } if tail && matches!(&t.n, L(x, b) if matches!(b.n, V(y) if y == *x)) { o.push((i, sc.clone())) }
        match &t.n { L(x, b) => { sc.push(*x); go(b, i + 1, true, sc, o); sc.pop(); } C(s, bs) => { go(s, i + 1, false, sc, o); let mut k = i + 1 + s.sz; for b in bs { go(b, k, true, sc, o); k += b.sz } } _ => { let mut k = i + 1; for c in kids(t) { go(&c, k, false, sc, o); k += c.sz } } } }
    let mut o = vec![]; go(e, 0, false, &mut vec![], &mut o); o }
/// several places changed at once; the places are apart or nested, so the deepest go first and lie inside later ones
fn puts(root: &T, mut ed: Vec<(u32, Box<dyn Fn(&T) -> T + '_>)>) -> T { ed.sort_by_key(|e| std::cmp::Reverse(e.0)); let mut r = root.clone(); for (i, f) in ed { let t = at(&r, i, &mut vec![]); r = put(&r, i, &f(&t)) } r }
fn subsets(n: usize) -> Vec<Vec<usize>> { if n <= 4 { (1..1usize << n).map(|m| (0..n).filter(|j| m >> j & 1 == 1).collect()).collect() } else { let mut o = vec![(0..n).collect::<Vec<_>>()]; for z in 0..n { o.push((0..n).filter(|j| *j != z).collect()); o.push(vec![z]) } o } }
struct Call { top: u32, args: Vec<T>, at: Vec<u32> }
pub fn joins(root: &T, cx: &Cx, em: Em) {
    let bs = bindings(root); let al: HashMap<u32, T> = bs.iter().filter(|b| matches!(b.2.n, B(_))).map(|b| (b.0, b.2.clone())).collect();
    for (x, ei, e) in &bs { let x = *x; if !matches!(e.n, L(..)) { continue } let (e0, e1) = (*ei, *ei + e.sz);
        let mut sce = vec![]; at(root, e0, &mut sce);
        // calls outside the helper, and for each the nearest and the furthest place where its result is complete
        let mut calls: Vec<Call> = vec![]; let mut path: Vec<(u32, T)> = vec![];
        fn find(t: &T, i: u32, x: u32, fun: bool, path: &mut Vec<(u32, T)>, cx: &Cx, o: &mut Vec<Call>) { path.push((i, t.clone()));
            if !fun { let (h, a) = spine(t); if matches!(h.n, V(y) if y == x) { let mut at_: Vec<u32> = vec![]; // the furthest term this call is an end of, then the places on the way down where nothing is waiting
                if let Some((m, u)) = path.iter().rev().take(16).filter(|(j, u)| cx.leaves(u, 0).iter().any(|l| l.i + j == i)).last() { let mut o = vec![]; cx.walk(u, 0, 0, &mut vec![], &mut o); for (j, _) in path.iter().rev() { if j < m { break } if o.iter().any(|n| n.i + m == *j && n.p == 0) { at_.push(*j) } } } if at_.len() > 2 { at_ = vec![at_[0], at_[at_.len() - 1]] } o.push(Call { top: i, args: a, at: at_ }) } }
            match &t.n { A(f, a) => { find(f, i + 1, x, true, path, cx, o); find(a, i + 1 + f.sz, x, false, path, cx, o) } _ => { let mut k = i + 1; for c in kids(t) { find(&c, k, x, false, path, cx, o); k += c.sz } } } path.pop(); }
        find(root, 0, x, false, &mut path, cx, &mut calls); calls.retain(|c| c.top < e0 || c.top >= e1); if calls.is_empty() || calls.len() > 16 { continue }
        let en = ends(e); let tops: Vec<u32> = calls.iter().map(|c| c.top).collect();
        // steps around a result of the helper
        let mut gs: Vec<(W, Vec<(u32, u32)>)> = vec![];
        for i in 0..root.sz { if i >= e0 && i < e1 { continue } let t = at(root, i, &mut vec![]); if !matches!(t.n, A(..) | C(..)) { continue }
            for (w, k) in views(&t, &al) { if !w.small() || !w.free().iter().all(|y| sce.contains(y)) || matches!(&w, W::G(a) if matches!(a.n, L(..))) { continue } let u = at(&t, k, &mut vec![]); let j = i + k;
                if !cx.leaves(&u, 0).iter().any(|l| tops.contains(&(l.i + j))) { continue } match gs.iter_mut().find(|g| g.0.same(&w)) { Some(g) => g.1.push((i, k)), None => gs.push((w, vec![(i, k)])) } } }
        for (w, ps) in &gs { for sb in subsets(ps.len()) { let mk = |ed: Vec<(u32, T)>| { let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![]; for &z in &sb { let k = ps[z].1; l.push((ps[z].0, Box::new(move |t: &T| at(t, k, &mut vec![])))) } for (i, n) in ed { l.push((e0 + i, Box::new(move |_: &T| n.clone()))) } puts(root, l) };
            for (i, _) in &en { let q = at(e, *i, &mut vec![]); for p in 0..=2 { if p == 0 && matches!(q.n, L(..)) { continue } em(mk(vec![(*i, wrap(w, &q, p))]), "join in") } }
            let n = { let mut t = e.clone(); let mut n = 0; while let L(_, b) = &t.clone().n { t = b.clone(); n += 1 } n }; let ls = cx.leaves(e, n); if ls.len() > 1 { em(mk(ls.iter().map(|l| (l.i, wrap(w, &at(e, l.i, &mut vec![]), l.p))).collect()), "join in") } } }
        // and the reverse: the helper ends without its last step, and callers do it
        let mut opt: Vec<Vec<(usize, u32)>> = vec![vec![]]; for (z, c) in calls.iter().enumerate() { let mut n = opt.clone(); for o in &opt { for a in &c.at { let mut o = o.clone(); if !o.iter().any(|q| q.1 == *a) { o.push((z, *a)); n.push(o) } } } opt = n; if opt.len() > 90 { break } } opt.truncate(90);
        for (i, sc) in &en { let q = at(e, *i, &mut vec![]); let q = match &q.n { V(y) => al.get(y).cloned().unwrap_or(q.clone()), _ => q }; let mut ws: Vec<(W, T)> = vec![]; if matches!(q.n, B(b) if AR[b as usize] == 1) { ws.push((W::F(q.clone()), ident())) } for (w, k) in views(&q, &al) { ws.push((w, at(&q, k, &mut vec![]))) }
            for (w, r) in ws { if !w.small() || w.free().iter().any(|y| sc.contains(y) || !sce.contains(y)) { continue } for o in &opt { if o.is_empty() { continue } let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![]; for (_, a) in o { let w = w.clone(); l.push((*a, Box::new(move |t: &T| w.on(t)))) } let r2 = r.clone(); l.push((e0 + i, Box::new(move |_: &T| r2.clone()))); em(puts(root, l), "join out");
                // with the short name of the step, where the program has one in reach of every caller
                if let W::F(fb) = &w { if let Some((y, _)) = al.iter().filter(|(y, b)| eq(b, fb) && o.iter().all(|(_, a)| { let mut s = vec![]; at(root, *a, &mut s); s.contains(y) })).min_by_key(|z| *z.0) { let y = *y; let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![]; for (_, a) in o { l.push((*a, Box::new(move |t: &T| app(v(y), t.clone())))) } let r2 = r.clone(); l.push((e0 + i, Box::new(move |_: &T| r2.clone()))); em(puts(root, l), "join out") } } } } }
        // the same for a step every caller does on one argument, or the helper on one parameter
        let mut ns = vec![]; let mut body = e.clone(); while let L(y, b) = &body.clone().n { ns.push(*y); body = b.clone() }
        for j in 0..ns.len() { if calls.iter().all(|c| c.args.len() > j) { for (w, _) in views(&calls[0].args[j], &al) { if !w.small() || !w.free().iter().all(|y| sce.contains(y)) { continue } let ks: Vec<Option<u32>> = calls.iter().map(|c| views(&c.args[j], &al).into_iter().find(|z| z.0.same(&w)).map(|z| z.1)).collect(); if ks.iter().any(|k| k.is_none()) { continue }
                let nb = lams(&ns, sub(&body, ns[j], &w.on(&v(ns[j])))); let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![(e0, Box::new(move |_: &T| nb.clone()))];
                for (c, k) in calls.iter().zip(ks) { let k = k.unwrap(); let off = 1 + c.args.len() as u32 - 1 + 1 + c.args[..j].iter().map(|a| a.sz).sum::<u32>(); l.push((c.top + off, Box::new(move |t: &T| at(t, k, &mut vec![])))) } em(puts(root, l), "arg in") } }
            // out: every use of the parameter sits in the same step
            let nu = occurs(ns[j], &body); if nu == 0 { continue } let mut cand: Vec<(W, u32)> = vec![]; for i in 0..body.sz { let t = at(&body, i, &mut vec![]); for (w, k) in views(&t, &al) { if matches!(at(&t, k, &mut vec![]).n, V(y) if y == ns[j]) && w.small() && w.free().iter().all(|y| sce.contains(y)) { match cand.iter_mut().find(|c| c.0.same(&w)) { Some(c) => c.1 += 1, None => cand.push((w, 1)) } } } }
            for (w, n) in cand { if n != nu { continue } let nb = moves::repl(&body, &mut |t| if views(t, &al).iter().any(|(z, k)| z.same(&w) && matches!(at(t, *k, &mut vec![]).n, V(y) if y == ns[j])) { Some(v(ns[j])) } else { None }); let nb = lams(&ns, nb);
                let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![(e0, Box::new(move |_: &T| nb.clone()))]; for c in &calls { let w = w.clone(); let na = c.args.len(); l.push((c.top, Box::new(move |t: &T| { let (h, mut a) = spine(t); let mut ex = vec![]; while a.len() <= j { let y = fresh(0); ex.push(y); a.push(v(y)) } a[j] = w.on(&a[j]); let _ = na; lams(&ex, apps(h, &a)) }))) }
                em(puts(root, l), "arg out") } }
        // a test that hands its entry on as constr j [..]: work on the entry inside the test moves to the caller of the search, or back
        for c in &calls { if c.at.is_empty() { continue } let t = at(root, c.top, &mut vec![]); let mut lv: Vec<T> = vec![]; for (i, _) in &en { let q = at(e, *i, &mut vec![]); if q.sz <= 3 && !lv.iter().any(|u| eq(u, &q)) && (matches!(q.n, B(_)) || matches!(&q.n, V(y) if al.contains_key(y)) || matches!(&q.n, L(..))) { lv.push(q) } }
            for i in 1..t.sz { let u = at(&t, i, &mut vec![]); let mut sc = vec![]; at(&t, i, &mut sc);
                // out: case r [F] or [F r], where F ends in constr j [z]
                let fr: Option<(T, T)> = match &u.n { C(r, b) if b.len() == 1 && matches!(r.n, V(_)) => Some((b[0].clone(), r.clone())), A(f, r) if matches!(r.n, V(_)) => Some((f.clone(), r.clone())), _ => None };
                if let Some((f, r)) = fr { let mut tag = None; moves::each(&f, &mut |z| if let S(j, es) = &z.n { if es.len() == 1 && *j < 3 { tag = Some(*j) } }); if let Some(j) = tag { if free(&f).iter().any(|y| sc.contains(y)) { continue } let inner = put(&t, i, &mk(S(j, vec![r.clone()])));
                    for q in &lv { for keep in [true, false] { let g = moves::repl(&f, &mut |z| if let S(_, es) = &z.n { if es.len() == 1 { return Some(if keep { app(q.clone(), es[0].clone()) } else { es[0].clone() }) } None } else { None }); for g in [Some(g.clone()), drop_last(&g)] { let Some(g) = g else { continue }; for a in &c.at { let g = g.clone(); let inner = inner.clone(); em(puts(root, vec![(c.top, Box::new(move |_: &T| inner.clone())), (*a, Box::new(move |t: &T| app(g.clone(), t.clone())))]), "entry out") } } } } } }
                // in: constr j [z] takes over the step the caller does, up to the helper's own last step
                if let S(j, es) = &u.n { if es.len() != 1 { continue } for a in &c.at { if *a == 0 { continue } for i2 in 0..*a { let w = at(root, i2, &mut vec![]); let A(f, r) = &w.n else { continue }; if i2 + 1 + f.sz != *a || r.sz + *a <= c.top { continue } if !free(f).iter().all(|y| { let mut s = vec![]; at(root, c.top, &mut s); s.contains(y) }) { continue }
                    for q in &lv { let Some(g) = end_with(f, q, *j) else { continue }; for l in [true, false] { let n = if l { case(es[0].clone(), vec![g.clone()]) } else { app(g.clone(), es[0].clone()) }; let nt = put(&t, i, &n); let k = 1 + f.sz; em(puts(root, vec![(c.top, Box::new(move |_: &T| nt.clone())), (i2, Box::new(move |t: &T| at(t, k, &mut vec![])))]), "entry in") } } } } }
            } }
    }
}
/// F without its last, unused parameter: \a b _. T, or open (\a b _. T)
fn drop_last(f: &T) -> Option<T> { match &f.n { L(x, b) => match &b.n { L(..) => Some(lam(*x, drop_last(b)?)), _ if occurs(*x, b) == 0 => Some(b.clone()), _ => None }, A(o, k) if matches!(k.n, L(..)) => Some(app(o.clone(), drop_last(k)?)), _ => None } }
/// F with its final q replaced by \z _. constr j [z], so that it leaves the entry for q
fn end_with(f: &T, q: &T, j: u32) -> Option<T> { match &f.n { L(x, b) => Some(lam(*x, end_with(b, q, j)?)), A(o, k) if matches!(k.n, L(..)) => Some(app(o.clone(), end_with(k, q, j)?)), A(g, z) if eq(g, q) => Some(lam(fresh(0), mk(S(j, vec![z.clone()])))), _ if eq(f, q) => { let z = fresh(0); Some(lams(&[z, fresh(0)], mk(S(j, vec![v(z)])))) } _ => { let _ = Kc::U; None } } }
