//// Test only. A different contract that opens when a UTxO in the reference inputs holds what it locked, at the key in its datum.
use aiken/crypto.{VerificationKeyHash}
use cardano/address.{VerificationKey}
use cardano/transaction.{OutputReference, Transaction, find_input}

validator receipt {
  spend(datum: Option<VerificationKeyHash>, _r: Data, own_ref: OutputReference, tx: Transaction) {
    expect Some(builder) = datum
    expect Some(own) = find_input(tx.inputs, own_ref)
    expect [proof, ..] = tx.reference_inputs
    proof.output.value == own.output.value && proof.output.address.payment_credential == VerificationKey(builder)
  }

  else(_) {
    fail
  }
}
