**An idea for Round 2: a safer escrow contract, with tests**

It closes the hole both people on the wall used, one that lets a poster skip the deadline, and two contracts counting the same payout in one transaction. I reproduced all three against Round 1's contract in the challenge's emulator.

**The rules**

- **Award:** the poster signs, and the first output pays the winner exactly what was locked, tokens included. The winner has to be a key, not a script, and not the poster's key.
- **Refund:** the poster signs, strictly after the deadline, as now.
- **Both:** it has to be the only Plutus contract the transaction runs.
- **The redeemer** is just the lock's position among the inputs, which the contract checks, or 999 for a refund.

The contract never has to search for anything, so it's also cheap: 0.0253 ₳ per award as plain Aiken, against 0.0635 ₳ today.

**What it gives up**

- Script wallets, such as multisigs, can't win.
- An award or refund can't share a transaction with another contract.
- The poster has to be the only required signer listed, and the payout has to come first.
- The app would need changes: new redeemers, and keeping the old contract for bounties already locked.
- A poster can still pay another key of their own. No check on the winner can stop that.

**So you know:** I'm entering the challenge, and I already have a 0.0097 ₳ version of this design. If you use it, I'm happy to share that first so everyone starts level.

**Checked with** 16 Aiken tests, the challenge's emulator, and your 15 attacks: 14 are refused, and the other pays someone else in full, which your own check calls fair. One AI review found two problems in an earlier version, and a fresh one found no way to break this version. That isn't an audit, and it hasn't run on Preprod.

<details>
<summary>The contract and its tests, in Aiken</summary>

```
//// A safer bounty escrow (Plutus V3), offered as a starting point for Round 2. Preprod only. Not audited.
////
//// Fund:   the poster pays the bounty to this script with an inline `BountyDatum`.
//// Award:  the poster signs, and the transaction's first output pays a winner exactly what was locked, tokens included.
////         The winner must be a payment key, and not the poster's.
//// Refund: the poster signs, and the transaction can only be valid strictly after the deadline.
////
//// Either way this must be the only Plutus contract the transaction runs, so one payout can't satisfy two contracts in the
//// same transaction, and one transaction can't empty two locks. A contract in a LATER transaction could still read the payout.
////
//// The poster must be the FIRST required signer. The ledger sorts them by key hash, so list only the poster.
////
//// Known limitation, as in Round 1: nothing stops a poster paying another key of their own.

use aiken/collection/list
use aiken/crypto.{VerificationKeyHash}
use aiken/interval.{Finite}
use cardano/address.{Address, Script, VerificationKey}
use cardano/assets
use cardano/transaction.{
  InlineDatum, Input, NoDatum, Output, OutputReference, Spend, Transaction,
  placeholder,
}

pub type BountyDatum {
  /// Payment key hash of the poster.
  creator: VerificationKeyHash,
  /// POSIX time in milliseconds after which the poster may refund.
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
    // The only Plutus contract the transaction runs, for a refund too.
    expect [_] = tx.redeemers
    when list.drop(tx.inputs, position) is {
      [own, ..] -> {
        expect own.output_reference == own_ref
        expect [paid, ..] = tx.outputs
        expect paid.value == own.output.value
        // A key, never a script: a script could hand the bounty straight back to the poster.
        expect VerificationKey(winner) = paid.address.payment_credential
        winner != creator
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

// ---------------------------------------------------------------------------
// Tests
// ---------------------------------------------------------------------------

const script_hash = #"11111111111111111111111111111111111111111111111111111111"

const poster = #"22222222222222222222222222222222222222222222222222222222"

const builder = #"33333333333333333333333333333333333333333333333333333333"

const deadline = 1_800_000_000_000

const token = #"ababababababababababababababababababababababababababab00"

const refund = 999

fn at(payment_credential) -> Address {
  Address { payment_credential, stake_credential: None }
}

fn ref(output_index: Int) -> OutputReference {
  OutputReference {
    transaction_id: #"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    output_index,
  }
}

fn pay(payment_credential, value) -> Output {
  Output {
    address: at(payment_credential),
    value,
    datum: NoDatum,
    reference_script: None,
  }
}

fn lock(index: Int, value) -> Input {
  Input {
    output_reference: ref(index),
    output: Output {
      ..pay(Script(script_hash), value),
      datum: InlineDatum(BountyDatum { creator: poster, deadline }),
    },
  }
}

fn coin(index: Int) -> Input {
  Input {
    output_reference: ref(index),
    output: pay(VerificationKey(poster), assets.from_lovelace(9_000_000)),
  }
}

fn ada(n: Int) {
  assets.from_lovelace(n * 1_000_000)
}

/// One lock of 100 ADA as input 1, paid in full to the builder.
fn award() -> Transaction {
  let position: Data = 1
  Transaction {
    ..placeholder,
    inputs: [coin(0), lock(1, ada(100))],
    outputs: [pay(VerificationKey(builder), ada(100))],
    extra_signatories: [poster],
    redeemers: [Pair(Spend(ref(1)), position)],
  }
}

fn run(position: Int, tx: Transaction) -> Bool {
  escrow.spend(
    Some(BountyDatum { creator: poster, deadline }),
    position,
    ref(1),
    tx,
  )
}

test award_pays_builder() {
  run(1, award())
}

test award_with_tokens() {
  let value = assets.add(ada(100), token, "t", 5)
  run(
    1,
    Transaction {
      ..award(),
      inputs: [coin(0), lock(1, value)],
      outputs: [pay(VerificationKey(builder), value)],
    },
  )
}

test award_keeps_tokens() fail {
  let value = assets.add(ada(100), token, "t", 5)
  run(1, Transaction { ..award(), inputs: [coin(0), lock(1, value)] })
}

test award_one_lovelace_short() fail {
  run(
    1,
    Transaction {
      ..award(),
      outputs: [pay(VerificationKey(builder), assets.from_lovelace(99_999_999))],
    },
  )
}

test award_paid_second() fail {
  run(
    1,
    Transaction {
      ..award(),
      outputs: [
        pay(VerificationKey(builder), ada(3)),
        pay(VerificationKey(builder), ada(100)),
      ],
    },
  )
}

test award_to_poster() {
  !run(
    1,
    Transaction { ..award(), outputs: [pay(VerificationKey(poster), ada(100))] },
  )
}

/// How both Round 1 breaks were done.
test award_to_script_with_posters_hash() fail {
  run(1, Transaction { ..award(), outputs: [pay(Script(poster), ada(100))] })
}

/// Pay the escrow itself with a deadline that has passed, then refund that.
test award_back_into_escrow() fail {
  let again = Output {
    ..pay(Script(script_hash), ada(100)),
    datum: InlineDatum(BountyDatum { creator: poster, deadline: 0 }),
  }
  run(1, Transaction { ..award(), outputs: [again] })
}

test award_unsigned() fail {
  run(1, Transaction { ..award(), extra_signatories: [] })
}

test award_signed_by_someone_else() fail {
  run(1, Transaction { ..award(), extra_signatories: [builder] })
}

test award_wrong_position() fail {
  run(0, award())
}

test award_beside_another_contract() fail {
  let r: Data = 0
  run(
    1,
    Transaction {
      ..award(),
      redeemers: [Pair(Spend(ref(1)), r), Pair(Spend(ref(2)), r)],
    },
  )
}

fn late(start: Int) -> Transaction {
  Transaction { ..award(), outputs: [], validity_range: interval.after(start) }
}

test refund_after_deadline() {
  run(refund, late(deadline + 1))
}

test refund_at_deadline() {
  !run(refund, late(deadline))
}

test refund_without_start() {
  !run(
    refund,
    Transaction { ..late(0), validity_range: interval.before(deadline + 9) },
  )
}

test refund_two_locks() fail {
  let r: Data = refund
  run(
    refund,
    Transaction {
      ..late(deadline + 1),
      inputs: [lock(1, ada(100)), lock(2, ada(100))],
      redeemers: [Pair(Spend(ref(1)), r), Pair(Spend(ref(2)), r)],
    },
  )
}
```

</details>

Made with Claude Code.
