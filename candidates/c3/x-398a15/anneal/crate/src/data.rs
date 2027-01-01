//! Interned ledger data and the judge's transactions, from a .cases file (lab/c3/cases.py): scored ones are set 0, other allowed ones 1, refused ones 2.
use std::collections::HashMap;
#[derive(Clone, Copy, Debug)]
pub struct Dn { pub k: u8, pub v: i64, pub st: u32, pub len: u32, pub size: u32, pub nodes: u32 }
#[derive(Default)]
pub struct Db { pub n: Vec<Dn>, pub kids: Vec<u32>, pub bytes: Vec<Vec<u8>>, pub sha: Vec<u32>, pub cons: HashMap<Vec<u8>, u32>, bm: HashMap<Vec<u8>, u32>, nm: HashMap<(u8, i64, Vec<u32>), u32> }
pub struct Group { pub runs: Vec<u32>, pub want: bool, pub set: u8 }
impl Db {
    pub fn byte(&mut self, b: &[u8]) -> u32 {
        if let Some(&i) = self.bm.get(b) { return i; }
        let i = self.bytes.len() as u32; self.bytes.push(b.to_vec()); self.bm.insert(b.to_vec(), i); i
    }
    pub fn node(&mut self, k: u8, v: i64, ks: Vec<u32>) -> u32 {
        let key = (k, v, ks);
        if let Some(&i) = self.nm.get(&key) { return i; }
        let ks = key.2.clone();
        let size = match k { b'I' => 5, b'B' => { let l = self.bytes[v as usize].len(); 4 + if l == 0 { 1 } else { (l as u32 - 1) / 8 + 1 } } _ => 4 + ks.iter().map(|&x| self.n[x as usize].size).sum::<u32>() };
        let nodes = 1 + ks.iter().map(|&x| self.n[x as usize].nodes).sum::<u32>();
        let st = self.kids.len() as u32; self.kids.extend(&ks);
        let i = self.n.len() as u32; self.n.push(Dn { k, v, st, len: ks.len() as u32, size, nodes }); self.nm.insert(key, i); i
    }
    pub fn load(&mut self, path: &str, out: &mut Vec<Group>) {
        let s = std::fs::read_to_string(path).unwrap_or_else(|_| panic!("{path}")); let mut it = s.lines();
        let h: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); let mut map = vec![];
        for _ in 0..h[0] {
            let l = it.next().unwrap(); let k = l.as_bytes()[0]; let r = l[1..].trim();
            let id = match k {
                b'I' => { let v = r.parse::<i128>().unwrap().clamp(i64::MIN as i128, i64::MAX as i128) as i64; self.node(k, v, vec![]) }
                b'B' => { let b: Vec<u8> = (0..r.len() / 2).map(|i| u8::from_str_radix(&r[2 * i..2 * i + 2], 16).unwrap()).collect(); let v = self.byte(&b); self.node(k, v as i64, vec![]) }
                _ => { let mut w = r.split_whitespace(); let v = if k == b'C' { w.next().unwrap().parse().unwrap() } else { 0 }; let ks = w.map(|x| map[x.parse::<usize>().unwrap()]).collect(); self.node(k, v, ks) }
            };
            map.push(id);
        }
        for z in 0..h[1] { let w: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); let want = w[0] == 1; out.push(Group { want, runs: w[1..].iter().map(|&i| map[i]).collect(), set: if z < h[2] { 0 } else if want { 1 } else { 2 } }); }
    }
    /// a constant the program uses, so that the machine can find it
    pub fn constant(&mut self, b: &[u8]) { let i = self.cbor(b, &mut 0); self.cons.insert(b.to_vec(), i); }
    /// the SHA-256 of every byte string, worked out once
    pub fn hashes(&mut self) { let n = self.bytes.len(); let mut r = vec![]; for i in 0..n { let h = sha256(&self.bytes[i]); r.push(self.byte(&h)) } r.resize(self.bytes.len(), u32::MAX); self.sha = r }
}
pub fn sha256(m: &[u8]) -> Vec<u8> {
    let mut p = vec![]; let mut x = 2u64; while p.len() < 64 { if (2..x).take_while(|d| d * d <= x).all(|d| x % d != 0) { p.push(x) } x += 1 }
    let root = |x: u64, c: bool| -> u32 { let (mut lo, mut hi) = (0u128, 1u128 << 37); while lo + 1 < hi { let z = (lo + hi) / 2; let (t, s) = if c { (z * z * z, 96) } else { (z * z, 64) }; if t <= (x as u128) << s { lo = z } else { hi = z } } lo as u32 };
    let k: Vec<u32> = p.iter().map(|&x| root(x, true)).collect(); let mut h: Vec<u32> = p[..8].iter().map(|&x| root(x, false)).collect();
    let mut b = m.to_vec(); b.push(128); while b.len() % 64 != 56 { b.push(0) } b.extend((m.len() as u64 * 8).to_be_bytes());
    for c in b.chunks(64) { let mut w: Vec<u32> = c.chunks(4).map(|x| u32::from_be_bytes([x[0], x[1], x[2], x[3]])).collect(); for i in 16..64 { let (a, z) = (w[i - 15], w[i - 2]); let s0 = a.rotate_right(7) ^ a.rotate_right(18) ^ a >> 3; let s1 = z.rotate_right(17) ^ z.rotate_right(19) ^ z >> 10; w.push(w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1)) }
        let mut v = h.clone(); for i in 0..64 { let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25); let ch = v[4] & v[5] ^ !v[4] & v[6]; let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(k[i]).wrapping_add(w[i]); let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22); let mj = v[0] & v[1] ^ v[0] & v[2] ^ v[1] & v[2]; let t2 = s0.wrapping_add(mj); v = vec![t1.wrapping_add(t2), v[0], v[1], v[2], v[3].wrapping_add(t1), v[4], v[5], v[6]] } for i in 0..8 { h[i] = h[i].wrapping_add(v[i]) } }
    h.iter().flat_map(|x| x.to_be_bytes()).collect()
}
impl Db {
    /// a Data constant from its CBOR
    pub fn cbor(&mut self, b: &[u8], p: &mut usize) -> u32 {
        fn head(b: &[u8], p: &mut usize) -> (u8, u64, bool) { let x = b[*p]; *p += 1; let i = x & 31; if i < 24 { return (x >> 5, i as u64, false) } if i == 31 { return (x >> 5, 0, true) } let n = 1usize << (i - 24); let mut v = 0u64; for _ in 0..n { v = v << 8 | b[*p] as u64; *p += 1 } (x >> 5, v, false) }
        let (k, n, open) = head(b, p);
        match k { 0 => self.node(b'I', n as i64, vec![]), 1 => self.node(b'I', -1 - n as i64, vec![]),
            2 => { let y = if open { let mut y = vec![]; while b[*p] != 255 { let (_, n, _) = head(b, p); y.extend(&b[*p..*p + n as usize]); *p += n as usize } *p += 1; y } else { let y = b[*p..*p + n as usize].to_vec(); *p += n as usize; y }; let v = self.byte(&y); self.node(b'B', v as i64, vec![]) }
            4 | 5 => { let mut v = vec![]; let m = if k == 5 { 2 * n } else { n }; if open { while b[*p] != 255 { v.push(self.cbor(b, p)) } *p += 1 } else { for _ in 0..m { v.push(self.cbor(b, p)) } } self.node(if k == 4 { b'L' } else { b'M' }, 0, v) }
            6 => { let (t, i) = if n == 102 { let _ = head(b, p); let (_, t, _) = head(b, p); (t as i64, self.cbor(b, p)) } else { (if n < 1280 { n as i64 - 121 } else { n as i64 - 1280 + 7 }, self.cbor(b, p)) }; let x = self.n[i as usize]; let v = self.kids[x.st as usize..(x.st + x.len) as usize].to_vec(); self.node(b'C', t, v) }
            _ => panic!("a Data constant this can't read") }
    }
}
