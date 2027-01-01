from pathlib import Path
p=Path('core/src/main.rs'); s=p.read_text()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
# --asc, a control only: must open only where a later signer's key comes after the first matching signer's
r("let refu: Vec<Vec<u8>> = all.iter()","if has(\"--asc\") { acc.retain(|c| { let k: Vec<u8> = c.iter().copied().filter(|&p| p <= 3).collect(); k[1..].iter().any(|&q| q > k[0]) }) } let refu: Vec<Vec<u8>> = all.iter()")
p.write_text(s)
