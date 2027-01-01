use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use aiken/interval.{Finite}
use cardano/transaction.{OutputReference, Transaction}

pub type Later {
  owner: VerificationKeyHash,
  opens: Int,
}

/// The time lock. The owner can open it, but not before a set time.
/// Datum: `Constr 0 [owner, opens]`. Redeemer: anything.
validator time_lock {
  spend(datum: Option<Later>, _redeemer: Data, _own: OutputReference, tx: Transaction) {
    expect Some(Later { owner, opens }) = datum
    expect Finite(start) = tx.validity_range.lower_bound.bound_type
    and {
      list.has(tx.extra_signatories, owner),
      start >= opens,
    }
  }

  else(_) {
    fail
  }
}
