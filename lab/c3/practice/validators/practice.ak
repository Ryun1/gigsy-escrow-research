//// Practice contracts of our own, to test the tools before Challenge 3 opens. Not the organiser's.
use aiken/builtin.{sha2_256}
use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use cardano/address.{Address} as address
use cardano/assets.{PolicyId, lovelace_of, quantity_of}
use aiken/interval.{Finite}
use cardano/transaction.{InlineDatum, OutputReference, Transaction}

pub type Hashed {
  hash: ByteArray,
  owner: VerificationKeyHash,
}

/// Whoever knows the word opens it, if the owner signs.
validator secret {
  spend(datum: Option<Hashed>, word: ByteArray, _own: OutputReference, tx: Transaction) {
    expect Some(d) = datum
    and { sha2_256(word) == d.hash, list.has(tx.extra_signatories, d.owner) }
  }
  else(_) { fail }
}

pub type Sale {
  seller: Address,
  price: Int,
}

/// Anyone can buy it by paying the seller the price or more, in one output.
validator sale {
  spend(datum: Option<Sale>, _r: Data, _own: OutputReference, tx: Transaction) {
    expect Some(d) = datum
    list.any(tx.outputs, fn(o) { o.address == d.seller && lovelace_of(o.value) >= d.price })
  }
  else(_) { fail }
}

/// Whoever pays themselves a certain token opens it.
validator token {
  spend(datum: Option<PolicyId>, _r: Data, _own: OutputReference, tx: Transaction) {
    expect Some(p) = datum
    list.any(tx.outputs, fn(o) { quantity_of(o.value, p, "token") >= 1 })
  }
  else(_) { fail }
}

pub type Until {
  owner: VerificationKeyHash,
  time: Int,
}

/// The owner can open it, once the time has come.
validator later {
  spend(datum: Option<Until>, _r: Data, _own: OutputReference, tx: Transaction) {
    expect Some(d) = datum
    expect Finite(from) = tx.validity_range.lower_bound.bound_type
    and { from >= d.time, list.has(tx.extra_signatories, d.owner) }
  }
  else(_) { fail }
}

/// Anyone can add one to the number, if everything goes back.
validator count {
  spend(datum: Option<Int>, _r: Data, own: OutputReference, tx: Transaction) {
    expect Some(n) = datum
    expect Some(i) = list.find(tx.inputs, fn(i) { i.output_reference == own })
    list.any(tx.outputs, fn(o) { o.address == i.output.address && o.value == i.output.value && o.datum == InlineDatum(n + 1) })
  }
  else(_) { fail }
}

pub type Offer {
  owner: VerificationKeyHash,
  price: Int,
}

/// The owner can take it back. Anyone else pays the owner the price, and nothing else of this kind can happen in the same transaction.
validator offer {
  spend(datum: Option<Offer>, _r: Data, _own: OutputReference, tx: Transaction) {
    expect Some(d) = datum
    if list.has(tx.extra_signatories, d.owner) {
      True
    } else {
      expect [_] = tx.redeemers
      list.any(tx.outputs, fn(o) { o.address.payment_credential == address.VerificationKey(d.owner) && lovelace_of(o.value) >= d.price })
    }
  }
  else(_) { fail }
}
