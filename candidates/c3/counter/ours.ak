use aiken/collection/list
use cardano/transaction.{InlineDatum, OutputReference, Transaction}

/// The counter. Anyone can add one, and nobody can do anything else.
/// Datum: a whole number. Redeemer: anything.
/// Everything has to go back to the same address in one output, with an inline datum one higher.
/// Nothing else may go to that address, and no other contract may run.
validator counter {
  spend(datum: Option<Int>, _redeemer: Data, own: OutputReference, tx: Transaction) {
    expect Some(count) = datum
    expect [_] = tx.redeemers
    expect Some(input) = list.find(tx.inputs, fn(input) { input.output_reference == own })
    expect [next] = list.filter(tx.outputs, fn(output) { output.address == input.output.address })
    let one_more: Data = count + 1
    and {
      next.value == input.output.value,
      next.datum == InlineDatum(one_more),
    }
  }

  else(_) {
    fail
  }
}
