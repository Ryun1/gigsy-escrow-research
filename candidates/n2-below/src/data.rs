//! Interned ledger data and the test transactions.
use std::collections::HashMap;
#[derive(Clone, Copy, Debug)]
pub struct Dn { pub k: u8, pub v: i64, pub st: u32, pub len: u32, pub size: u32, pub nodes: u32 }
#[derive(Default)]
pub struct Db { pub n: Vec<Dn>, pub kids: Vec<u32>, pub bytes: Vec<Vec<u8>>, bm: HashMap<Vec<u8>, u32>, nm: HashMap<(u8, i64, Vec<u32>), u32> }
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
    pub fn load(&mut self, path: &str, set: u8, out: &mut Vec<Group>) {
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
        for _ in 0..h[1] { let l: Vec<usize> = it.next().unwrap().split(' ').map(|x| x.parse().unwrap()).collect(); let _ = set; out.push(Group { runs: l[1..].iter().map(|x| map[*x]).collect(), want: false, set: l[0] as u8 }); }
    }
}
