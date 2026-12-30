//// Gigsy bounty escrow (Plutus V3). Preprod only.
////
//// Fund:   the creator pays ADA to this script with an inline `BountyDatum`.
//// Award:  the creator signs and names a winner. The transaction must pay the
////         winner at least the locked lovelace, and the winner must not be the
////         creator's own payment key.
//// Refund: the creator signs, and the transaction's validity range must start
////         strictly after the deadline, so funds cannot be pulled back early.
////
//// Every spend may consume only one UTxO from this script, so one payout can
//// never satisfy two bounties at once (double satisfaction).
////
//// Known limitation: the creator chooses the winner. Nothing on-chain stops a
//// creator awarding a second wallet they own; an arbiter co-signature would be
//// the next step if that matters.

use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use aiken/interval.{Finite}
use cardano/address.{Address, Script, VerificationKey}
use cardano/assets
use cardano/transaction.{
  Input, Output, OutputReference, Transaction, ValidityRange,
}

pub type BountyDatum {
  /// Payment key hash of the bounty creator.
  creator: VerificationKeyHash,
  /// POSIX time in milliseconds after which the creator may refund.
  deadline: Int,
}

pub type BountyRedeemer {
  Award { winner: Address }
  Refund
}

validator escrow {
  spend(
    datum: Option<BountyDatum>,
    redeemer: BountyRedeemer,
    own_ref: OutputReference,
    tx: Transaction,
  ) {
    expect Some(BountyDatum { creator, deadline }) = datum
    expect Some(own_input) = transaction.find_input(tx.inputs, own_ref)
    let own_credential = own_input.output.address.payment_credential
    let locked = assets.flatten(own_input.output.value)

    let script_inputs = list.count(
      tx.inputs,
      fn(input) { input.output.address.payment_credential == own_credential },
    )

    and {
      list.length(tx.redeemers) == 1,
      script_inputs == 1,
      list.has(tx.extra_signatories, creator),
      when redeemer is {
        Award { winner } -> and {
            when winner.payment_credential is {
              VerificationKey(hash) -> hash != creator
              Script(hash) -> hash != creator
            },
            list.any(
              tx.outputs,
              fn(output) {
                output.address == winner && list.all(
                  locked,
                  fn(asset) {
                    let (policy, name, amount) = asset
                    assets.quantity_of(output.value, policy, name) >= amount
                  },
                )
              },
            ),
          }
        Refund -> starts_after(tx.validity_range, deadline)
      },
    }
  }

  else(_) {
    fail
  }
}

/// True when the whole validity range lies strictly after `time`.
pub fn starts_after(range: ValidityRange, time: Int) -> Bool {
  when range.lower_bound.bound_type is {
    Finite(start) -> start > time
    _ -> False
  }
}

