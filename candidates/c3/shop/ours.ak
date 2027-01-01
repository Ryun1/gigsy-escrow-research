use aiken/collection/list
use cardano/address.{Address}
use cardano/assets.{lovelace_of}
use cardano/transaction.{OutputReference, Transaction}

pub type Sale {
  seller: Address,
  price: Int,
}

/// The shop. Anyone can take what's inside, if they pay the seller.
/// Datum: `Constr 0 [seller, price]`, the price in lovelace. Redeemer: anything.
/// One payment has to be enough by itself, and no other contract may run, so it can't count twice.
validator shop {
  spend(datum: Option<Sale>, _redeemer: Data, _own: OutputReference, tx: Transaction) {
    expect Some(Sale { seller, price }) = datum
    expect [_] = tx.redeemers
    list.any(
      tx.outputs,
      fn(output) {
        output.address == seller && lovelace_of(output.value) >= price
      },
    )
  }

  else(_) {
    fail
  }
}
