mod data; mod eval; #[allow(dead_code)] mod moves; #[allow(dead_code)] mod term; mod gen; mod join; mod run;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(run::main).unwrap().join().unwrap() }
