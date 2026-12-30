mod data; mod term; mod eval; mod moves; mod search; mod xover; mod beam;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(search::main).unwrap().join().unwrap(); }
