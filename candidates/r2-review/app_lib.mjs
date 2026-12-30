// Does the library the app ships run the compact contract? Its own emulator and default evaluator. bun candidates/r2-review/app_lib.mjs
import fs from 'node:fs';
import { Constr, Data, Emulator, Lucid, generateEmulatorAccount, paymentCredentialOf, validatorToAddress } from '@lucid-evolution/lucid';
for (const f of ['round2/hand4', 'round2/ref', 'r2-review/fixed', 'r2-review/fixed-readable']) {
  const g = { type: 'PlutusV3', script: fs.readFileSync(`candidates/${f}.hex`, 'utf8').trim() }, A = generateEmulatorAccount({ lovelace: 900_000_000n }), B = generateEmulatorAccount({ lovelace: 5_000_000n });
  const emulator = new Emulator([A, B]), lucid = await Lucid(emulator, 'Custom'), a = validatorToAddress('Custom', g); lucid.selectWallet.fromSeed(A.seedPhrase);
  const k = paymentCredentialOf(A.address).hash;
  const h = await (await (await lucid.newTx().pay.ToAddressWithData(a, { kind: 'inline', value: Data.to(new Constr(0, [k, 1n])) }, { lovelace: 100_000_000n }).complete()).sign.withWallet().complete()).submit(); emulator.awaitBlock(1);
  const [l] = await lucid.utxosAt(a);
  try { const s = await (await lucid.newTx().collectFrom([l], { kind: 'self', makeRedeemer: (i) => Data.to(i) }).attach.SpendingValidator(g).pay.ToAddress(B.address, l.assets).addSignerKey(k).complete()).sign.withWallet().complete(); console.log(f, 'award ok', (await s.submit()).length); }
  catch (e) { console.log(f, 'award FAILS:', String(e?.message ?? e).replace(/\s+/g, ' ').slice(0, 400)); }
}
