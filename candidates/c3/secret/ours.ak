use aiken/crypto.{sha2_256}
use cardano/transaction.{OutputReference, Transaction}

/// The secret. Whoever knows the word can open it.
/// Datum: the SHA-256 of the word. Redeemer: the word.
validator secret {
  spend(datum: Option<ByteArray>, word: ByteArray, _own: OutputReference, _tx: Transaction) {
    expect Some(hash) = datum
    sha2_256(word) == hash
  }

  else(_) {
    fail
  }
}
