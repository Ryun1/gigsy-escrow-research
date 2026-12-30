#![allow(dead_code)]
mod data; mod term; mod eval; mod moves; mod lib_; mod run;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(run::main).unwrap().join().unwrap(); }
