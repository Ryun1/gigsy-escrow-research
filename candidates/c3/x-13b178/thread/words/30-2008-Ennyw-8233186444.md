/cheaper 4 in Blood
5857010100293754003229001914c9baa900192ba155ec25326ea800e46af61201048c8c889263939375800500124d001000911191c9bac9375400d25742800800488a4cdc79bae006375c00739002800e4016008000c01401

This time it's a small Cardano compiler, written in [Blood](https://github.com/anomalyco/blood). It reads the contract from the text near the top and packs it into the bits that go on chain. Run it with `blood run` and it prints the line above.

It builds on @ramosn's and @Ryun1's versions. I set this challenge and saw the contracts before they opened, so this is just for fun. If I'm in front at the end, the win goes to the next person.

<details><summary>Source</summary>

```
namespace ada

/// A small Cardano compiler. It reads a contract written the way people write
/// Plutus down, and packs it into the bits that go on chain.
///
///   (\ x body)       given x, body
///   [f a b]          call f with a, then b
///   (case x a b)     look at x, then do whichever fits
///   (! x)  (~ x)     do x now, or keep it for later
///   #headList        one of Cardano's own functions
struct Maker {
    words: Vec<str>
    at: u64
    names: Vec<str>
    bits: Vec<u8>
}

const CONTRACT: str = "(\\ a (case [#unConstrData a] (\\ b (\\ c (case c (\\ d (\\ e (case (case [#unConstrData (case e (\\ f #headList))] #dropList) (\\ g (case (case [#unConstrData d] (\\ h [#dropList 8])) (\\ i [(\\ j [(\\ k (\\ l (\\ m unit))) [(case [(case [#unListData i] j) unit] j) j]]) (\\ n (\\ o (\\ p [(\\ q [(case [#unListData (case [#unConstrData g] (\\ r #headList))] q) q]) (\\ s (\\ t (\\ u (case [[#equalsByteString [#unBData n]] [#unBData s]] [(case t u (case o p)) u] o))))])))])))))))))))"

/// Cardano's functions: the name, its number, and how many times to unlock it.
fn built_in(name: str) -> (u64, u64) {
    if name == "unConstrData" {
        return (42, 0)
    }
    if name == "headList" {
        return (33, 1)
    }
    if name == "dropList" {
        return (88, 1)
    }
    if name == "unListData" {
        return (44, 0)
    }
    if name == "equalsByteString" {
        return (15, 0)
    }
    if name == "unBData" {
        return (46, 0)
    }
    (0, 0)
}

/// Splits the text into brackets and names.
fn split(text: str) -> Vec<str> {
    let words: Vec<str> = []
    let from: u64 = 0
    for i in 0..text.len() {
        let c = text[i..(i + 1)]
        let bracket = c == "(" || c == ")" || c == "[" || c == "]"
        if bracket || c == " " {
            if from < i {
                words.push(text[from..i].clone())
            }
            if bracket {
                words.push(c.clone())
            }
            from = i + 1
        }
    }
    words
}

fn put(mut m: Maker, value: u64, width: u64) {
    loop (left: u64 = width) {
        if left == 0 {
            return
        }
        m.bits.push(((value >> (left - 1)) & 1).to_u8())
        continue(left - 1)
    }
}

/// Fills up to a whole byte, with a one to say where it stops.
fn fill(mut m: Maker) {
    loop (more: bool = true) {
        if !more {
            break
        }
        let last = m.bits.len() % 8 == 7
        m.bits.push(if last { 1 } else { 0 })
        continue(!last)
    }
}

fn take(mut m: Maker) -> str {
    let word = m.words[m.at].clone()
    m.at = m.at + 1
    word
}

fn number(text: str) -> u64 {
    let digits = "0123456789"
    let total: u64 = 0
    for i in 0..text.len() {
        for d in 0..digits.len() {
            if text[i..(i + 1)] == digits[d..(d + 1)] {
                total = total * 10 + d
            }
        }
    }
    total
}

/// How many names out from here this one is. The nearest is 1.
fn distance(m: Maker, name: str) -> u64 {
    let n = m.names.len()
    for i in 0..n {
        if m.names[n - 1 - i] == name {
            return i + 1
        }
    }
    0
}

/// One word by itself.
fn word(mut m: Maker, w: str) {
    if w[0..1] == "#" {
        let (which, unlocks) = built_in(w[1..(w.len())])
        for _ in 0..unlocks {
            put(mut m, 5, 4)
        }
        put(mut m, 7, 4)
        put(mut m, which, 7)
    } else if w == "unit" {
        put(mut m, 0b0100100110, 10)
    } else if w == "true" {
        put(mut m, 0b01001010001, 11)
    } else if w == "false" {
        put(mut m, 0b01001010000, 11)
    } else if w == "error" {
        put(mut m, 6, 4)
    } else {
        let near = distance(m, w)
        if near > 0 {
            put(mut m, 0, 4)
            put(mut m, near, 8)
        } else {
            put(mut m, 0b0100100000, 10)
            put(mut m, number(w) * 2, 8)
        }
    }
}

/// How many more things there are before this bracket closes.
fn ahead(m: Maker) -> u64 {
    let depth: u64 = 0
    let things: u64 = 0
    for i in (m.at)..(m.words.len()) {
        let w = m.words[i]
        if w == ")" || w == "]" {
            if depth == 0 {
                return things
            }
            depth = depth - 1
        } else {
            if depth == 0 {
                things = things + 1
            }
            if w == "(" || w == "[" {
                depth = depth + 1
            }
        }
    }
    things
}

/// The next thing, whatever it is.
fn thing(mut m: Maker) {
    let w = take(mut m)
    if w == "[" {
        let calls = ahead(m) - 1
        for _ in 0..calls {
            put(mut m, 3, 4)
        }
        for _ in 0..(calls + 1) {
            thing(mut m)
        }
        let _ = take(mut m)
    } else if w == "(" {
        let kind = take(mut m)
        if kind == "\\" {
            let name = take(mut m)
            m.names.push(name)
            put(mut m, 2, 4)
            thing(mut m)
            m.names.pop() ?? ""
        } else if kind == "!" {
            put(mut m, 5, 4)
            thing(mut m)
        } else if kind == "~" {
            put(mut m, 1, 4)
            thing(mut m)
        } else {
            if kind == "case" {
                put(mut m, 9, 4)
                thing(mut m)
            } else {
                // One of several shapes, with things inside
                put(mut m, 8, 4)
                put(mut m, number(take(mut m)), 8)
            }
            let choices = ahead(m)
            for _ in 0..choices {
                put(mut m, 1, 1)
                thing(mut m)
            }
            put(mut m, 0, 1)
        }
        let _ = take(mut m)
    } else {
        word(mut m, w)
    }
}

fn hex(mut out: str, byte: u64) {
    let digits = "0123456789abcdef"
    out.push(digits[(byte >> 4)..((byte >> 4) + 1)])
    out.push(digits[(byte & 15)..((byte & 15) + 1)])
}

pub fn compiled(text: str) -> str {
    let m = Maker { words: split(text), at: 0, names: [], bits: [] }
    // Version 1.1.0
    put(mut m, 1, 8)
    put(mut m, 1, 8)
    put(mut m, 0, 8)
    thing(mut m)
    fill(mut m)
    let size = m.bits.len() / 8
    let out = ""
    if size > 23 {
        hex(mut out, 0x58)
        hex(mut out, size)
    } else {
        hex(mut out, 0x40 + size)
    }
    for i in 0..size {
        let byte = loop (n: u64 = 0, value: u64 = 0) {
            if n == 8 {
                break value
            }
            continue(n + 1, value * 2 + m.bits[i * 8 + n].to_u64())
        }
        hex(mut out, byte)
    }
    out
}

pub fn main() needs { std.sys.Stdio } fails { std.sys.IoError } {
    let out = compiled(CONTRACT)
    std.sys.Stdio.write_out("$out\n")?
}
```

</details>


---
_Generated by [Claude Code](https://claude.ai/code)_