// Writes award transactions that run a second script, for a second evaluator (aiken tx simulate). bun candidates/r2-review/dump_tx.mjs
import fs from 'node:fs';
import { CML, Constr, Data, Emulator, Lucid, PROTOCOL_PARAMETERS_DEFAULT, generateEmulatorAccount, mintingPolicyToId, paymentCredentialOf, utxoToCore, validatorToAddress, validatorToRewardAddress } from 'lucid-judge';
const fake = (n) => ({ evaluate: undefined });
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
const T3 = { type: 'PlutusV3', script: '450101002499' }, T2m = { type: 'PlutusV2', script: '46010000224981' }, U = Data.void(), O = 'candidates/r2-review/out/';
const g = { type: 'PlutusV3', script: fs.readFileSync('candidates/round2/hand4.hex', 'utf8').trim() };
const A = generateEmulatorAccount({ lovelace: 900_000_000n }), B = generateEmulatorAccount({ lovelace: 5_000_000n }), k = paymentCredentialOf(A.address).hash;
const real = createScalusEvaluator({ protocolMajorVersion: 11 });
// The lock is an always-true script while the transaction is built; the caller then overrides it with the contract, so the transaction exists even when the contract says no.
const stand = { type: 'PlutusV3', script: '46010100222499'.replace('46010100222499', '450101002499') };
const V3 = JSON.parse(fs.readFileSync('third_party/Gigsy/scripts/cheaper/v3-costs.json', 'utf8'));
const e = new Emulator([A, B], { ...PROTOCOL_PARAMETERS_DEFAULT, costModels: { ...PROTOCOL_PARAMETERS_DEFAULT.costModels, PlutusV3: V3 } }), lucid = await Lucid(e, 'Custom', { evaluator: real }); lucid.selectWallet.fromSeed(A.seedPhrase);
const go = async (t) => { const h = await (await (await t.complete()).sign.withWallet().complete()).submit(); e.awaitBlock(1); return h; };
const a = validatorToAddress('Custom', stand), ra = validatorToRewardAddress('Custom', T2m);
await go(lucid.newTx().register.Stake(ra, U).attach.CertificateValidator(T2m));
const h = await go(lucid.newTx().pay.ToAddressWithData(a, { kind: 'inline', value: Data.to(new Constr(0, [k, 9999999999999n])) }, { lovelace: 100_000_000n })), l = (await lucid.utxosAt(a)).find((u) => u.txHash === h);
for (const [n, add] of Object.entries({ alone: (t) => t, mint_v2: (t) => t.mintAssets({ [mintingPolicyToId(T2m) + '00']: 1n }, U).attach.MintingPolicy(T2m), withdraw_v2: (t) => t.withdraw(ra, 0n, U).attach.WithdrawalValidator(T2m), mint_v3_other: (t) => t.mintAssets({ [mintingPolicyToId(T3) + '00']: 1n }, U).attach.MintingPolicy(T3) })) {
  const d = (await add(lucid.newTx().collectFrom([l], { kind: 'self', makeRedeemer: (i) => Data.to(i) }).attach.SpendingValidator(stand).pay.ToAddress(B.address, { lovelace: 100_000_000n }).addSignerKey(k)).complete()).toTransaction();
  const all = [...await lucid.utxosAt(a), ...await lucid.utxosAt(A.address)], ins = CML.TransactionInputList.new(), outs = CML.TransactionOutputList.new();
  const list = d.body().inputs(); for (let i = 0; i < list.len(); i++) { const x = list.get(i), u = all.find((u) => u.txHash === x.transaction_id().to_hex() && BigInt(u.outputIndex) === BigInt(x.index())), c = utxoToCore(u); ins.add(c.input()); outs.add(c.output()); }
  const arr = (l) => '8' + l.len().toString(16) + Array.from({ length: l.len() }, (_, i) => l.get(i).to_cbor_hex()).join('');
  fs.writeFileSync(O + n + '.tx', d.to_cbor_hex()); fs.writeFileSync(O + n + '.in', arr(ins)); fs.writeFileSync(O + n + '.out', arr(outs));
}
console.log(paymentCredentialOf(a).hash);
