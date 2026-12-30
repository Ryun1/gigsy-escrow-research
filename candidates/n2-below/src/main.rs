#![allow(dead_code)]
mod data; mod term; mod eval; mod moves; mod below;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(below::main).unwrap().join().unwrap(); }
