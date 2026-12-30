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
                    for (q, more) in lv.iter().flat_map(|q| [(q, true), (q, false)]) { let Some(g) = end_with(f, q, *j, more) else { continue }; for l in [true, false] { let n = if l { case(es[0].clone(), vec![g.clone()]) } else { app(g.clone(), es[0].clone()) }; let nt = put(&t, i, &n); let k = 1 + f.sz; em(puts(root, vec![(c.top, Box::new(move |_: &T| nt.clone())), (i2, Box::new(move |t: &T| at(t, k, &mut vec![])))]), "entry in") } } } } }
            } }
    }
}
/// F without its last, unused parameter: \a b _. T, or open (\a b _. T)
fn drop_last(f: &T) -> Option<T> { match &f.n { L(x, b) => match &b.n { L(..) => Some(lam(*x, drop_last(b)?)), _ if occurs(*x, b) == 0 => Some(b.clone()), _ => None }, A(o, k) if matches!(k.n, L(..)) => Some(app(o.clone(), drop_last(k)?)), _ => None } }
/// F with its final q replaced by constr j, so that it leaves the entry for q; `more`: one further argument comes and is dropped
fn end_with(f: &T, q: &T, j: u32, more: bool) -> Option<T> { let w = |t: T| if more { lam(fresh(0), t) } else { t }; match &f.n { L(x, b) => Some(lam(*x, end_with(b, q, j, more)?)), A(o, k) if matches!(k.n, L(..)) => Some(app(o.clone(), end_with(k, q, j, more)?)), A(g, z) if eq(g, q) => Some(w(mk(S(j, vec![z.clone()])))), _ if eq(f, q) => { let z = fresh(0); Some(lam(z, w(mk(S(j, vec![v(z)]))))) } _ => None } }

/// a helper's parameter goes: its commonest argument is written into the helper, and a caller that passed something else has its test hand over what it needs
pub fn unparam(root: &T, cx: &Cx, em: Em) {
    let bs = bindings(root); let al: HashMap<u32, T> = bs.iter().filter(|b| matches!(b.2.n, B(_))).map(|b| (b.0, b.2.clone())).collect(); let full = |u: &T| al.iter().fold(u.clone(), |u, (x, e)| if occurs(*x, &u) > 0 { sub(&u, *x, e) } else { u });
    for (x, ei, e) in &bs { let x = *x; let mut ns = vec![]; let mut body = e.clone(); while let L(y, b) = &body.clone().n { ns.push(*y); body = b.clone() } if ns.is_empty() { continue } let (e0, e1) = (*ei, *ei + e.sz); let mut sce = vec![]; at(root, e0, &mut sce);
        let mut calls: Vec<(u32, Vec<T>)> = vec![]; let mut inside = false;
        fn find(t: &T, i: u32, x: u32, fun: bool, o: &mut Vec<(u32, Vec<T>)>) { if !fun { let (h, a) = spine(t); if matches!(h.n, V(y) if y == x) { o.push((i, a)) } } match &t.n { A(f, a) => { find(f, i + 1, x, true, o); find(a, i + 1 + f.sz, x, false, o) } _ => { let mut k = i + 1; for c in kids(t) { find(&c, k, x, false, o); k += c.sz } } } }
        find(root, 0, x, false, &mut calls); for c in &calls { inside |= c.0 >= e0 && c.0 < e1 } if inside || calls.is_empty() || calls.len() > 16 { continue }
        // the reverse: something fixed that the helper ends in becomes its first parameter
        for (i, _) in ends(e) { let q = full(&at(e, i, &mut vec![])); if q.sz > 6 || !free(&q).is_empty() { continue } let y = fresh(0); let ne = lam(y, put(e, i, &v(y))); let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![(e0, Box::new(move |_: &T| ne.clone()))]; for c in &calls { let q = q.clone(); l.push((c.0, Box::new(move |t: &T| { let (h, mut a) = spine(t); a.insert(0, q.clone()); apps(h, &a) }))) } em(puts(root, l), "param") }
        for j in 0..ns.len() { if !calls.iter().all(|c| c.1.len() > j) { continue } let vals: Vec<T> = calls.iter().map(|c| full(&c.1[j])).collect(); let mut done: Vec<T> = vec![];
            for m in &vals { if done.iter().any(|d| eq(d, m)) { continue } done.push(m.clone()); if m.sz > 30 || !free(m).iter().all(|y| sce.contains(y)) { continue } let odd: Vec<usize> = (0..vals.len()).filter(|z| !eq(&vals[*z], m)).collect(); if odd.len() > 2 || odd.len() == vals.len() { continue }
                let mut ms = ns.clone(); ms.remove(j); let ne = crate::gen::norm(&lams(&ms, sub(&body, ns[j], m)), cx);
                // what the odd caller's other argument (its test) may become; every choice for one odd caller, the plain drop for the rest
                let mut ch: Vec<Option<(usize, usize, T)>> = vec![None]; let lv: Vec<T> = { let mut lv: Vec<T> = vec![bi(HEAD), bi(TAIL)]; for (i, _) in ends(&ne) { let q = at(&ne, i, &mut vec![]); if q.sz <= 4 && !lv.iter().any(|u| eq(u, &q)) { lv.push(q) } } lv };
                for &z in &odd { for (q, more) in lv.iter().flat_map(|q| [(q, false), (q, true)]) { let Some(k) = end_with(&vals[z], q, 1, more) else { continue }; for (ti, t) in calls[z].1.iter().enumerate() { if ti == j { continue }
                    for t2 in guard(&full(t), &k, cx) { ch.push(Some((z, ti, t2))) } } } }
                // one odd caller comes into line by itself, the parameter stays
                for c in ch.iter().flatten() { let (z, ti, t2) = c.clone(); let m = m.clone(); em(puts(root, vec![(calls[z].0, Box::new(move |t: &T| { let (h, mut a) = spine(t); a[ti] = t2.clone(); a[j] = m.clone(); apps(h, &a) }))]), "shift") }
                for c in ch { let mut l: Vec<(u32, Box<dyn Fn(&T) -> T>)> = vec![]; let n2 = ne.clone(); l.push((e0, Box::new(move |_: &T| n2.clone())));
                    // nested calls: work from the inside, on the text as it then stands
                    for (z, w) in calls.iter().enumerate() { let ch = c.clone(); l.push((w.0, Box::new(move |t: &T| { let (h, mut a) = spine(t); if let Some((z2, ti, t2)) = &ch { if *z2 == z { a[*ti] = t2.clone() } } a.remove(j); apps(h, &a) }))) }
                    em(puts(root, l), "unparam") } } } }
}
/// test t and hand-over k of one entry, as one test: \h. case (t h) false (k h), and with the entry opened once where both open it the same way
fn guard(t: &T, k: &T, cx: &Cx) -> Vec<T> { let no = mk(K(Kc::B(false))); let h = fresh(0); let ap2 = |f: &T, a: u32, b: u32| cx.ap(&cx.ap(f, &v(a)), &v(b)); let mut o = vec![];
    if let (A(p, f), A(q, g)) = (&t.n, &k.n) { if eq(p, q) && matches!(p.n, V(_)) { let (a, b) = (fresh(0), fresh(0)); o.push(app(p.clone(), lams(&[a, b], case(ap2(f, a, b), vec![no.clone(), ap2(g, a, b)])))) } }
    o.push(lam(h, case(cx.ap(t, &v(h)), vec![no, cx.ap(k, &v(h))]))); o }
/// the ways t takes its value apart: Some((opener, value, continuation)); opener None is a plain case on a list
fn opening(t: &T, cx: &Cx) -> Option<(Option<T>, T, T)> { match &t.n { A(f, z) => { if let A(o, k) = &f.n { if matches!(o.n, V(y) if Some(y) == cx.open) { return Some((Some(o.clone()), z.clone(), k.clone())) } } if let B(b) = f.n { if (b == HEAD || b == TAIL) && cx.ek(z) != 0 { let (x, y) = (fresh(0), fresh(0)); return Some((None, z.clone(), lams(&[x, y], v(if b == HEAD { x } else { y })))) } } None }
    C(z, bs) if bs.len() == 1 && matches!(cx.ek(z), 2 | 3 | 4) => Some((None, z.clone(), bs[0].clone())), _ => None } }
/// two or more openings of one value in one scope become one, around the smallest term that holds them or any larger one
pub fn merge(root: &T, cx: &Cx, em: Em) {
    let mut os: Vec<(u32, Option<T>, T, T)> = vec![]; for i in 0..root.sz { if let Some((o, z, k)) = opening(&at(root, i, &mut vec![]), cx) { if z.sz <= 12 { os.push((i, o, z, k)) } } }
    for i in 1..root.sz { let mut sc = vec![]; let u = at(root, i, &mut sc); let mut seen: Vec<&T> = vec![];
        for (p, o, z, _) in &os { if *p < i || *p >= i + u.sz || seen.iter().any(|s| eq(s, z)) || !free(z).iter().all(|y| sc.contains(y)) { continue } seen.push(z);
            let same: Vec<&(u32, Option<T>, T, T)> = os.iter().filter(|q| q.0 >= i && q.0 < i + u.sz && eq(&q.2, z) && match (&q.1, o) { (Some(a), Some(b)) => eq(a, b), (None, None) => true, _ => false }).collect(); if same.len() < 2 { continue }
            // only where some kid does not already hold all of them, or a few steps above that
            let mut d = 0; { let mut t = u.clone(); let mut b = i; while d < 6 { let mut k = b + 1; let mut nx = None; for c in kids(&t) { if same.iter().all(|s| s.0 >= k && s.0 < k + c.sz) { nx = Some((k, c)); break } k += c.sz } match nx { Some((k, c)) => { b = k; t = c; d += 1 } None => break } } } if d >= 6 { continue }
            let (a, b) = (fresh(0), fresh(0)); let l: Vec<(u32, Box<dyn Fn(&T) -> T + '_>)> = same.iter().map(|s| (s.0 - i, Box::new(move |t: &T| { let k = opening(t, cx).map(|z| z.2).unwrap_or(t.clone()); cx.ap(&cx.ap(&k, &v(a)), &v(b)) }) as Box<dyn Fn(&T) -> T + '_>)).collect();
            let n = lams(&[a, b], puts(&u, l)); let r = match o { Some(o) => apps(o.clone(), &[n, z.clone()]), None => case(z.clone(), vec![n]) }; em(put(root, i, &r), "merge") } }
}

/// does some loop end a hit in headList? A loop is a case with one branch that starts it again ([s s]); a hit is any other branch of that case
pub fn head_hit(root: &T) -> bool {
    let al: Vec<u32> = bindings(root).into_iter().filter(|b| matches!(b.2.n, B(HEAD))).map(|b| b.0).collect();
    fn again(t: &T) -> bool { let mut f = false; moves::each(t, &mut |u| if let A(g, a) = &u.n { if let (V(x), V(y)) = (&g.n, &a.n) { f |= x == y } }); f }
    // headList itself, by its short name, or only passed its argument: \x. headList x; also under further lambdas or a case that leads nowhere else
    fn head(t: &T, al: &[u32]) -> bool { match &t.n { B(HEAD) => true, V(x) => al.contains(x), L(x, b) => matches!(&b.n, A(f, a) if head(f, al) && matches!(a.n, V(y) if y == *x)) || head(b, al), C(_, bs) => bs.iter().any(|b| head(b, al)), _ => false } }
    let mut r = false; moves::each(root, &mut |t| if let C(_, bs) = &t.n { if bs.len() > 1 { let g: Vec<bool> = bs.iter().map(again).collect(); if g.iter().any(|x| *x) { r |= bs.iter().zip(&g).any(|(b, g)| !g && head(b, &al)) } } }); r
}

/// a last step shared by every way out of a term moves outside it, or an outside step moves into every way out. A way out that ends in what the step would give for branch k hands over k
pub fn endings(root: &T, cx: &Cx, em: Em) {
    let al: HashMap<u32, T> = bindings(root).into_iter().filter(|b| matches!(b.2.n, B(_))).map(|b| (b.0, b.2)).collect(); let full = |u: &T| al.iter().fold(u.clone(), |u, (x, e)| if occurs(*x, &u) > 0 { sub(&u, *x, e) } else { u });
    for i in 1..root.sz { let mut sc = vec![]; let u = at(root, i, &mut sc); if !matches!(u.n, C(..) | A(..)) { continue }
        // into: the step goes round every end of its inner term, errors aside; an end that already picks a branch takes it
        for (w, k) in views(&u, &al) { if !w.small() || matches!(&w, W::F(_)) && k == 1 { continue } let z = at(&u, k, &mut vec![]); if !matches!(z.n, C(..) | A(..)) { continue } let ls = cx.leaves(&z, 0); if ls.is_empty() || ls[0].i == 0 { continue }
            let mut r = z.clone(); for l in ls.iter().rev() { let q = at(&z, l.i, &mut vec![]); r = put(&r, l.i, &wrap(&w, &q, l.p)) } em(put(root, i, &r), "end in") }
        // out of
        let mut ch = vec![]; cx.walk(&u, 0, 0, &mut vec![], &mut ch); if ch.iter().filter(|n| n.leaf).count() < 2 { continue } let ts: Vec<T> = ch.iter().map(|n| at(&u, n.i, &mut vec![])).collect();
        let mut ws: Vec<W> = vec![]; for (n, t) in ch.iter().zip(&ts) { if n.i == 0 || n.p > 0 { continue } for (w, _) in views(t, &al) { if w.small() && w.free().iter().all(|y| sc.contains(y)) && !ws.iter().any(|x| x.same(&w)) { ws.push(w) } } }
        for w in ws { let mut ed: Vec<(u32, T)> = vec![]; let mut end = 0u32; let mut ok = true; let mut hit = 0; let mut odd: Vec<(u32, T)> = vec![];
            for (n, t) in ch.iter().zip(&ts) { if n.i < end { continue } if n.p == 0 && n.i > 0 { if let Some((_, k)) = views(t, &al).into_iter().find(|z| z.0.same(&w)) { ed.push((n.i, at(t, k, &mut vec![]))); end = n.i + t.sz; hit += 1; continue } }
                if n.leaf { let pick = match &w { W::Q(bs) if n.p == 0 => bs.iter().position(|b| eq(b, &full(t))), _ => None }; match pick { Some(j) => odd.push((n.i, mk(if j < 2 { K(Kc::B(j == 1)) } else { K(Kc::I(j as i64)) }))), None => { ok = false; break } } } }
            if !ok || hit == 0 || hit + odd.len() < 2 { continue } ed.extend(odd); ed.sort_by_key(|e| std::cmp::Reverse(e.0)); let mut r = u.clone(); for (j, n) in ed { r = put(&r, j, &n) } em(put(root, i, &w.on(&r)), "end out") }
        // two independent checks change places
        if let C(a, p) = &u.n { for (x, b) in p.iter().enumerate() { if let C(c, q) = &b.n { let rest_fails = |v: &Vec<T>, k: usize| v.iter().enumerate().all(|(z, t)| z == k || is_err(t)); for (y, d) in q.iter().enumerate() { if p.len() > 1 && q.len() > 1 && rest_fails(p, x) && rest_fails(q, y) || (p.len() == 1 && q.len() == 1 && !matches!(p[0].n, L(..)) && !matches!(d.n, L(..))) { let mut p2 = p.clone(); p2[x] = d.clone(); let mut q2 = q.clone(); q2[y] = case(a.clone(), p2); em(put(root, i, &case(c.clone(), q2)), "order2") } } } } }
    }
}

/// a second helper made from the first, for the callers it suits: [o K] where two or more callers give the same K, and \\k. [o [o k]] where two or more nest the helper in itself
pub fn derive(root: &T, em: Em) {
    for (x, _, e) in bindings(root) { if !matches!(e.n, L(..)) { continue } let Some((li, lb)) = (0..root.sz).find_map(|i| match &at(root, i, &mut vec![]).n { L(y, b) if *y == x => Some((i, b.clone())), _ => None }) else { continue };
        let on = |t: &T| match &t.n { A(o, k) if matches!(o.n, V(y) if y == x) => Some(k.clone()), _ => None }; let mut ks: Vec<(T, u32)> = vec![]; let mut dbl = 0; moves::each(&lb, &mut |t| if let Some(k) = on(t) { if on(&k).is_some() { dbl += 1 } else if !matches!(k.n, V(_)) && free(&k).is_empty() { match ks.iter_mut().find(|z| eq(&z.0, &k)) { Some(z) => z.1 += 1, None => ks.push((k, 1)) } } });
        let mut place = |def: T, b: T, y: u32, em: &mut dyn FnMut(T, &'static str)| em(put(root, li, &lam(x, app(lam(y, b), def))), "derive");
        if dbl >= 2 { let (y, k) = (fresh(base("two")), fresh(0)); let b = moves::repl(&lb, &mut |t| on(t).and_then(|k| on(&k)).map(|k| app(v(y), nest(&k, x, y)))); place(lam(k, app(v(x), app(v(x), v(k)))), b, y, em) }
        for (k, n) in ks { if n < 2 { continue } let y = fresh(base("part")); let b = moves::repl(&lb, &mut |t| if on(t).map_or(false, |z| eq(&z, &k)) { Some(v(y)) } else { None }); place(app(v(x), k.clone()), b, y, em) } }
}
/// the same replacement further down
fn nest(t: &T, x: u32, y: u32) -> T { let on = |t: &T| match &t.n { A(o, k) if matches!(o.n, V(z) if z == x) => Some(k.clone()), _ => None }; moves::repl(t, &mut |t| on(t).and_then(|k| on(&k)).map(|k| app(v(y), nest(&k, x, y)))) }

/// a closed piece written out three times or more gets a name, just inside the last helper's binding
pub fn share(root: &T, em: Em) {
    let bs = bindings(root); let hs: Vec<u32> = bs.iter().filter(|b| matches!(b.2.n, L(..))).map(|b| b.0).collect(); let Some((li, lb)) = (0..root.sz).filter_map(|i| match &at(root, i, &mut vec![]).n { L(y, b) if hs.contains(y) => Some((i, b.clone())), _ => None }).last() else { return };
    let mut ks: Vec<(T, u32)> = vec![]; moves::each(&lb, &mut |t| if matches!(t.n, L(..)) && t.sz >= 2 && t.sz <= 12 && free(t).is_empty() { match ks.iter_mut().find(|z| eq(&z.0, t)) { Some(z) => z.1 += 1, None => ks.push((t.clone(), 1)) } });
    for (k, n) in ks { if n < 3 { continue } let y = fresh(base("part")); let b = moves::repl(&lb, &mut |t| if eq(t, &k) { Some(v(y)) } else { None }); { let L(x, _) = &at(root, li, &mut vec![]).n else { return }; em(put(root, li, &lam(*x, app(lam(y, b), k.clone()))), "share") } }
}
