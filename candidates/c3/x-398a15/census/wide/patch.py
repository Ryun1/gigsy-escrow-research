import re
s=open('src/m.rs').read()
names=["chooseUnit","chooseData","mapData","mkPairData","mkNilPairData","listToArray","indexArray","lengthOfArray","insertCoin","unionValue","scaleValue","valueData","quotientInteger","remainderInteger","modInteger","lengthOfByteString","indexByteString"]
fo=[1,1,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0]; ar=[2,6,1,2,1,1,2,1,4,2,2,1,2,2,2,1,2]
n=34+len(names)
s=s.replace('pub const BN: [&str; 34]',f'pub const BN: [&str; {n}]').replace('"multiplyInteger", "divideInteger"]','"multiplyInteger", "divideInteger", '+', '.join(f'"{x}"' for x in names)+']')
s=s.replace('pub const FO: [u8; 34]',f'pub const FO: [u8; {n}]').replace('pub const AR: [u8; 34]',f'pub const AR: [u8; {n}]')
def ext(l,name):
    global s
    m=re.search(r'(pub const %s: \[u8; \d+\] = \[[^\]]*)\]'%name,s); s=s.replace(m.group(0),m.group(1)+', '+', '.join(map(str,l))+']')
ext(fo,'FO'); ext(ar,'AR')
s=s.replace('Val(u32), Err, Unk(u32) }','Val(u32), Err, Unk(u32), Ar(u32, u32) }')
s=s.replace('V::K(t, s, n) => { let mut h = mix(11','V::Ar(s, n) => { let mut h = 16; for i in 0..n { h = mix(h, self.n(db, self.kid(db, s + i)).h) } h }\n            V::K(t, s, n) => { let mut h = mix(11',1)
new='''            V::Bi(b, n, s) if b >= 34 => { if n + 1 == AR[b as usize] { let mut a = [V::U; 6]; for i in 0..n as usize { a[i] = self.args[s as usize + i] } a[n as usize] = x; Some(S::Ret(self.bw(db, b, &a[..n as usize + 1])?, k)) } else { let st = self.args.len() as u32; for i in 0..n as u32 { let z = self.args[(s + i) as usize]; self.args.push(z) } self.args.push(x); Some(S::Ret(V::Bi(b, n + 1, st), k)) } }
'''
s=s.replace('            V::Bi(b, n, s) => if n + 1 == AR',new+'            V::Bi(b, n, s) => if n + 1 == AR',1)
bw='''    /// the builtins the original doesn't have (census)
    fn bw(&mut self, db: &Db, b: u8, a: &[V]) -> Option<V> {
        use V::*; let bl = |n: u64| (64 - n.leading_zeros()) as u64;
        Some(match (b, a) {
            (34, [U, y]) => { self.c(61462, 4); *y }
            (35, [D(i), c, m, l, z, y]) => { self.c(94375, 32); match self.n(db, *i).k { b'C' => *c, b'M' => *m, b'L' => *l, b'I' => *z, _ => *y } }
            (36, [LP(s, n)]) => { self.c(68246, 32); self.newd(db, b'M', 0, *s, 2 * n) }
            (37, [D(p), D(q)]) => { self.c(11546, 32); PM(*p, *q) } (38, [U]) => { self.c(7391, 32); LP(0, 0) }
            (39, [L(s, n)]) => { self.c(1000 + 24838 * *n as u64, 7 + *n as u64); Ar(*s, *n) }
            (40, [Ar(s, n), I(i)]) => { self.c(232010, 32); if *i < 0 || *i >= *n as i64 { return None } D(self.kid(db, s + *i as u32)) }
            (41, [Ar(_, n)]) => { self.c(231883, 10); I(*n as i64) }
            (42, [By(p), By(t), I(q), Val(v)]) => { let mut v = self.val(db, *v)?; let d = bl(v.len() as u64); self.c(356924 + 18413 * d, 45 + 21 * d); v.retain(|x| x.0 != *p || x.1 != *t); if *q != 0 { if db.by[*p as usize].len() > 32 || db.by[*t as usize].len() > 32 { return None } v.push((*p, *t, *q)) } self.mkval(db, v) }
            (43, [Val(x), Val(y)]) => { let (mut p, q) = (self.val(db, *x)?, self.val(db, *y)?); let (m, n) = (p.len() as u64, q.len() as u64); self.c(1000 + 172116 * m + 183150 * n + 6 * m * n, 24 + 21 * (m + n)); for t in q { match p.iter_mut().find(|u| u.0 == t.0 && u.1 == t.1) { Some(u) => u.2 = u.2.saturating_add(t.2), _ => p.push(t) } } p.retain(|x| x.2 != 0); self.mkval(db, p) }
            (44, [I(k), Val(x)]) => { let mut p = self.val(db, *x)?; let m = p.len() as u64; self.c(1000 + 277577 * m, 12 + 21 * m); for u in p.iter_mut() { u.2 = u.2.checked_mul(*k)? } p.retain(|x| x.2 != 0); self.mkval(db, p) }
            (45, [Val(x)]) => { let m = self.val(db, *x)?.len() as u64; self.c(1000 + 38159 * m, 2 + 22 * m); D(*x) }
            (46, [I(x), I(y)]) => { self.c(132341, 1); I(x.checked_div(*y)?) } (47, [I(x), I(y)]) => { self.c(132341, 1); I(x.checked_rem(*y)?) } (48, [I(x), I(y)]) => { self.c(132341, 1); if *y == 0 { return None } I(x.wrapping_rem(*y).wrapping_add(*y).wrapping_rem(*y)) }
            (49, [By(x)]) => { self.c(22100, 10); I(db.by[*x as usize].len() as i64) } (50, [By(x), I(i)]) => { self.c(13169, 4); if *i < 0 { return None } I(*db.by[*x as usize].get(*i as usize)? as i64) }
            _ => return None,
        })
    }
    /// a Value from (policy, name, amount), kept as its Data
    fn mkval(&mut self, db: &Db, mut v: Vec<(u32, u32, i64)>) -> V {
        v.sort_by(|x, y| (&db.by[x.0 as usize], &db.by[x.1 as usize]).cmp(&(&db.by[y.0 as usize], &db.by[y.1 as usize]))); let mut top = vec![]; let mut i = 0;
        let id = |v: V| if let V::D(i) = v { i } else { unreachable!() };
        while i < v.len() { let p = v[i].0; let mut in_ = vec![]; while i < v.len() && v[i].0 == p { let t = self.newb(db, v[i].1); let q = id(self.newd(db, b'I', v[i].2, 0, 0)); in_.push(t); in_.push(q); i += 1 } let s = self.dk.len() as u32 | DY; let n = in_.len() as u32; self.dk.extend(in_); let m = id(self.newd(db, b'M', 0, s, n)); let c = self.newb(db, p); top.push(c); top.push(m) }
        let s = self.dk.len() as u32 | DY; let n = top.len() as u32; self.dk.extend(top); V::Val(id(self.newd(db, b'M', 0, s, n)))
    }
    fn newb(&mut self, db: &Db, a: u32) -> u32 { let v = self.newd(db, b'B', a as i64, 0, 0); if let V::D(i) = v { self.dn[(i ^ DY) as usize].size = 4 + bsz(db, a) as u32; i } else { 0 } }
    /// a Value in the ledger's own form, as'''
s=s.replace("    /// a Value in the ledger's own form, as",bw,1)
open('src/m.rs','w').write(s)
m=open('src/main.rs').read()
m=m.replace('if let Some(i) = a.iter().position(|x| x == "--with")','if a.iter().any(|x| x == "--wide") { for b in 0..BN.len() as u8 { if ![23u8, 29].contains(&b) && !cx.blt.contains(&b) { cx.blt.push(b) } } } if let Some(i) = a.iter().position(|x| x == "--with")',1)
open('src/main.rs','w').write(m)
