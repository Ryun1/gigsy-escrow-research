//! Restructuring search for a Challenge 3 contract: whole-program moves (from candidates/y11/frozen5) plus sharing moves (more.rs), a beam over price, every find checked against all the judge's transactions. See ../../moves.sh.
#[allow(dead_code)] mod data; mod eval; #[allow(dead_code)] mod moves; #[allow(dead_code)] mod term; mod gen; mod join; mod more; mod run;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(run::main).unwrap().join().unwrap() }
