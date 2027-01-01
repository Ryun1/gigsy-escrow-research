use aiken/collection/list
use cardano/address.{Address}
use cardano/assets.{AssetName, PolicyId, quantity_of}
use cardano/transaction.{OutputReference, Transaction}

pub type Offer {
  maker: Address,
  policy: PolicyId,
  name: AssetName,
  amount: Int,
}

/// The swap. Anyone can take what's inside, if they pay the maker in the token they asked for.
/// Datum: `Constr 0 [maker, policy, name, amount]`. Redeemer: anything.
validator swap {
  spend(datum: Option<Offer>, _redeemer: Data, _own: OutputReference, tx: Transaction) {
    expect Some(Offer { maker, policy, name, amount }) = datum
    expect [_] = tx.redeemers
    list.any(
      tx.outputs,
      fn(output) {
        output.address == maker && quantity_of(output.value, policy, name) >= amount
      },
    )
  }

  else(_) {
    fail
  }
}
