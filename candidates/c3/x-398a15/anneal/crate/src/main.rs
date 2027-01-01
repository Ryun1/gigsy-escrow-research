//! Annealing over whole programs for Challenge 3, from a copy of lab/c3/moves (term type, moves, evaluator). See ../../memo.md.
#[allow(dead_code)] mod data; mod eval; #[allow(dead_code)] mod moves; #[allow(dead_code)] mod term; mod gen; mod join; mod more; #[allow(dead_code)] mod run; mod mac; mod val; mod walk;
fn main() { std::thread::Builder::new().stack_size(1 << 30).spawn(walk::main).unwrap().join().unwrap() }
