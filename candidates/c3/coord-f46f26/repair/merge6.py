m=open('../../x-9ee18e/holes/merge.py').read().replace('tool/src/main.rs','src/main.rs')
s=open('src/main.rs').read()
L="/** --loose: the cheapest program for each set of refused transactions it lets out */ loose: Option<HashMap<u64, (f64, u32, u32, T)>> }"
assert s.count(", "+L)==1; s=s.replace(", "+L," }"); I='loose: if a.iter().any(|x| x == "--loose") { Some(HashMap::new()) } else { None } }'; assert s.count(", "+I)==1; s=s.replace(", "+I," }"); open('src/main.rs','w').write(s)
exec(m)
s=open('src/main.rs').read()
assert s.count("back: bool, cons: bool }\nextern")==1; s=s.replace("back: bool, cons: bool }\nextern","back: bool, cons: bool, "+L+"\nextern")
assert s.count('any(|w| w == "s") };')==1; s=s.replace('any(|w| w == "s") };','any(|w| w == "s"), '+I+';'); open('src/main.rs','w').write(s)
