use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use cardano/transaction.{OutputReference, Transaction}

/// Two of three. Any two of three people can open it together.
/// Datum: a list of three different key hashes. Redeemer: anything.
validator two_of_three {
  spend(
    datum: Option<List<VerificationKeyHash>>,
    _redeemer: Data,
    _own: OutputReference,
    tx: Transaction,
  ) {
    expect Some(keys) = datum
    list.count(keys, fn(key) { list.has(tx.extra_signatories, key) }) >= 2
  }

  else(_) {
    fail
  }
}
