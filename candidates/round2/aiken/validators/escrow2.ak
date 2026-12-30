//// A design for Round 2: the same promises as Round 1's escrow, without the shared-payout hole. Not audited.
////
//// Fund:   the creator pays the bounty to this script with an inline `BountyDatum`.
//// Award:  the creator signs, and the transaction's first output pays the winner exactly what was locked, tokens included.
////         This must be the only contract the transaction runs, so no other contract can count the same payout.
//// Refund: the creator signs, and the transaction can only be valid strictly after the deadline.
////
//// Known limitation, as in Round 1: nothing stops a creator paying a second wallet of their own.

use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use aiken/interval.{Finite}
use cardano/address.{Script, VerificationKey}
use cardano/transaction.{OutputReference, Transaction}

pub type BountyDatum {
  creator: VerificationKeyHash,
  deadline: Int,
}

validator escrow {
  /// `position` is where the lock is among the inputs, from 0. Past the end means a refund.
  spend(
    datum: Option<BountyDatum>,
    position: Int,
    own_ref: OutputReference,
    tx: Transaction,
  ) {
    expect Some(BountyDatum { creator, deadline }) = datum
    expect [signer, ..] = tx.extra_signatories
    expect signer == creator
    when list.drop(tx.inputs, position) is {
      [own, ..] -> {
        expect [_] = tx.redeemers
        expect own.output_reference == own_ref
        expect [paid, ..] = tx.outputs
        expect paid.value == own.output.value
        when paid.address.payment_credential is {
          VerificationKey(hash) -> hash != creator
          Script(hash) -> hash != creator
        }
      }
      [] ->
        when tx.validity_range.lower_bound.bound_type is {
          Finite(start) -> start > deadline
          _ -> False
        }
    }
  }

  else(_) {
    fail
  }
}
