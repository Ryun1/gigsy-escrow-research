use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use cardano/transaction.{OutputReference, Transaction}

/// The owner. Only they can open it.
/// Datum: the owner's key hash. Redeemer: anything.
validator owner {
  spend(datum: Option<VerificationKeyHash>, _redeemer: Data, _own: OutputReference, tx: Transaction) {
    expect Some(owner) = datum
    list.has(tx.extra_signatories, owner)
  }

  else(_) {
    fail
  }
}
