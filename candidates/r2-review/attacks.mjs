// attacks.mjs : review of escrow2 in the judge's emulator (scalus, protocol 11). Run from the repo root: bun candidates/r2-review/attacks.mjs [extra.hex]
import fs from 'node:fs';
const G = new URL('../../third_party/Gigsy/', import.meta.url);
import { Constr, Data, Emulator, Lucid, PROTOCOL_PARAMETERS_DEFAULT, credentialToAddress, credentialToRewardAddress, generateEmulatorAccount, getAddressDetails, mintingPolicyToId, paymentCredentialOf, validatorToAddress, validatorToRewardAddress, validatorToScriptHash, scriptFromNative } from 'lucid-judge';
import { Data as AppData } from '@lucid-evolution/lucid';
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
const { addressToData, bountyDatum, escrowValidator } = await import(new URL('src/utils/escrow.ts', G));
const V3 = JSON.parse(fs.readFileSync(new URL('scripts/cheaper/v3-costs.json', G), 'utf8'));
const PARAMS = { ...PROTOCOL_PARAMETERS_DEFAULT, maxTxExMem: 16_500_000n, costModels: { ...PROTOCOL_PARAMETERS_DEFAULT.costModels, PlutusV3: V3 } };
const ADA = 1_000_000n, HOUR = 3_600_000, U = Data.void(), TOKEN = 'ab'.repeat(28) + '746f6b';
const hex = (p) => fs.readFileSync(p, 'utf8').trim();
const T3 = { type: 'PlutusV3', script: '450101002499' }, T2s = { type: 'PlutusV2', script: '46010000222499' }, T2m = { type: 'PlutusV2', script: '46010000224981' }, T1s = { type: 'PlutusV1', script: '46010000222499' }, T1m = { type: 'PlutusV1', script: '46010000224981' };
const LATE = Data.to(999n), pos = (d = 0) => ({ kind: 'self', makeRedeemer: (i) => Data.to(BigInt(i) + BigInt(d)) });

const world = async (guard, r1, many = 0) => {
  const bundle = Object.fromEntries(Array.from({ length: many }, (_, i) => [(i + 16).toString(16).padStart(56, '0') + '746f6b656e', 5n]));
  const mk = () => generateEmulatorAccount({ lovelace: 30_000n * ADA, [TOKEN]: 100n, ...bundle });
  let P; do P = { poster: mk(), builder: mk() }; while (!(paymentCredentialOf(P.builder.address).hash < paymentCredentialOf(P.poster.address).hash)); // builder sorts first
  const emulator = new Emulator(Object.values(P), PARAMS); emulator.time = 1_800_000_000_000;
  const lucid = await Lucid(emulator, 'Custom', { evaluator: createScalusEvaluator({ protocolMajorVersion: 11 }) });
  const deadline = emulator.now() + 48 * HOUR, key = (p) => paymentCredentialOf(P[p].address).hash, stakeOf = (p) => getAddressDetails(P[p].address).stakeCredential, self = validatorToAddress('Preprod', guard);
  const as = (p) => lucid.selectWallet.fromSeed(P[p].seedPhrase); as('poster');
  const send = async (tx, also) => { let s = (await tx.complete()).sign.withWallet(); if (also) s = s.sign.withPrivateKey(also); const h = await (await s.complete()).submit(); emulator.awaitBlock(1); return h; };
  const find = async (a, h) => (await lucid.utxosAt(a)).find((u) => u.txHash === h);
  const lock = async (assets = { lovelace: 100n * ADA }, g = guard, datum = { kind: 'inline', value: bountyDatum(key('poster'), deadline) }) => { const h = await send(lucid.newTx().pay.ToAddressWithData(validatorToAddress('Preprod', g), datum, assets)); return find(validatorToAddress('Preprod', g), h); };
  const award = (l, to, red) => lucid.newTx().collectFrom([l], red ?? (r1 ? Data.to(new Constr(0, [Data.from(AppData.to(addressToData(to)))])) : pos())).attach.SpendingValidator(guard).addSignerKey(key('poster'));
  const refund = (l) => lucid.newTx().collectFrom([l], r1 ? Data.to(new Constr(1, [])) : LATE).attach.SpendingValidator(guard).addSignerKey(key('poster'));
  const late = () => emulator.awaitSlot((48 + 5) * 3600);
  const hashed = { kind: 'asHash', value: bountyDatum(key('poster'), deadline) };
  return { hashed, late, P, emulator, lucid, deadline, key, stakeOf, self, as, send, find, lock, award, refund, guard, bundle };
};
const pay = (w, tx, to = w.P.builder.address, a = { lovelace: 100n * ADA }) => tx.pay.ToAddress(to, a);
const inline = (value) => ({ kind: 'inline', value });
const tries = {
  // --- getting it back early
  'control: a plain award': async (w) => { const l = await w.lock(); return w.send(pay(w, w.award(l, w.P.builder.address))); },
  '1 recycle: award into the same contract with a past deadline, then refund, all before the real deadline': async (w) => {
    const l = await w.lock(); const h = await w.send(w.award(l, w.self).pay.ToAddressWithData(w.self, inline(bountyDatum(w.key('poster'), 0)), { lovelace: 100n * ADA }));
    const again = await w.find(w.self, h); const h2 = await w.send(w.refund(again).validFrom(w.emulator.now()).pay.ToAddress(w.P.poster.address, { lovelace: 100n * ADA }));
    if (w.emulator.now() >= w.deadline) throw new Error('setup: too late'); return h2; },
  '1b recycle through an always-true script': async (w) => { const l = await w.lock(), a = validatorToAddress('Preprod', T3); const h = await w.send(w.award(l, a).pay.ToAddressWithData(a, inline(U), { lovelace: 100n * ADA }));
    return w.send(w.lucid.newTx().collectFrom([await w.find(a, h)], U).attach.SpendingValidator(T3)); },
  '1c recycle through a native script signed by the poster': async (w) => { const n = scriptFromNative({ type: 'sig', keyHash: w.key('poster') }), a = validatorToAddress('Preprod', n), l = await w.lock(); const h = await w.send(pay(w, w.award(l, a), a));
    return w.send(w.lucid.newTx().collectFrom([await w.find(a, h)]).attach.SpendingValidator(n).addSignerKey(w.key('poster'))); },
  "1d pay the poster's own stake key used as a payment key (same wallet)": async (w) => { const l = await w.lock(), a = credentialToAddress('Preprod', w.stakeOf('poster')); return w.send(pay(w, w.award(l, a), a)); },
  '1e pay Script(poster key hash): how both Round 1 breaks were done': async (w) => { const l = await w.lock(), a = credentialToAddress('Preprod', { type: 'Script', hash: w.key('poster') }); return w.send(pay(w, w.award(l, a), a)); },
  "2 pay the builder's key with the poster's stake key": async (w) => { const l = await w.lock(), a = credentialToAddress('Preprod', { type: 'Key', hash: w.key('builder') }, w.stakeOf('poster')); return w.send(pay(w, w.award(l, a), a)); },
  '3 pay an always-true V2 script with no datum': async (w) => { const l = await w.lock(), a = validatorToAddress('Preprod', T2s); return w.send(pay(w, w.award(l, a), a)); },
  '3b payout with a 6,000 byte reference script': async (w) => { const l = await w.lock(); const big = { type: 'PlutusV3', script: '591770' + '00'.repeat(6000) }; return w.send(w.award(l, w.P.builder.address).pay.ToAddressWithData(w.P.builder.address, undefined, { lovelace: 100n * ADA }, big)); },
  '4 position -1 with the lock first': async (w) => { const l = await w.lock(); return w.send(pay(w, w.award(l, w.P.builder.address, Data.to(-1n)))); },
  '5 late, position 999, builder paid 2 ADA of 100': async (w) => { const l = await w.lock(); w.late(); return w.send(pay(w, w.refund(l).validFrom(w.deadline + HOUR), w.P.builder.address, { lovelace: 2n * ADA })); },
  '5b early, position 999, builder paid in full': async (w) => { const l = await w.lock(); return w.send(pay(w, w.refund(l).validFrom(w.emulator.now()))); },
  // --- other contracts beside an award; each has a control that swaps the award for a late refund
  ...Object.fromEntries(Object.entries({
    'V3 spend': async (w, tx) => tx.collectFrom([await w.lock(undefined, T3)], U).attach.SpendingValidator(T3),
    'V2 spend': async (w, tx) => tx.collectFrom([await w.lock(undefined, T2s)], U).attach.SpendingValidator(T2s),
    'V1 spend (hashed datum)': async (w, tx) => tx.collectFrom([await w.lock(undefined, T1s, { kind: 'asHash', value: U })], U).attach.SpendingValidator(T1s),
    'V3 mint': async (w, tx) => tx.mintAssets({ [mintingPolicyToId(T3) + '00']: 1n }, U).attach.MintingPolicy(T3),
    'V2 mint': async (w, tx) => tx.mintAssets({ [mintingPolicyToId(T2m) + '00']: 1n }, U).attach.MintingPolicy(T2m),
    'V1 mint': async (w, tx) => tx.mintAssets({ [mintingPolicyToId(T1m) + '00']: 1n }, U).attach.MintingPolicy(T1m),
    'V3 zero withdrawal': async (w, tx) => tx.withdraw(await reg(w, T3), 0n, U).attach.WithdrawalValidator(T3),
    'V2 zero withdrawal': async (w, tx) => tx.withdraw(await reg(w, T2m), 0n, U).attach.WithdrawalValidator(T2m),
    'V3 certificate': async (w, tx) => tx.register.Stake(validatorToRewardAddress('Preprod', T3), U).attach.CertificateValidator(T3),
    'V3 proposal guardrail': async (w, tx) => tx.propose({ returnAddress: await reg(w, T2m), action: { type: 'TreasuryWithdrawals', withdrawals: [{ rewardAddress: validatorToRewardAddress('Preprod', T2m), amount: 1n }], policyHash: validatorToScriptHash(T3) }, anchor: { url: 'https://example.com', dataHash: '00'.repeat(32) }, deposit: 1000n * ADA }, U).attach.ProposeValidator(T3),
    'V3 vote': async (w, tx) => tx.vote({ type: 'DRep', credential: { type: 'Script', hash: validatorToScriptHash(T3) } }, { txHash: '11'.repeat(32), index: 0 }, 'Yes', undefined, U).attach.VoteValidator(T3),
  }).flatMap(([n, add]) => [
    [`7 award beside ${n}`, async (w) => { const l = await w.lock(...(n.startsWith('V1') ? [undefined, w.guard, w.hashed] : [])); return w.dry(await add(w, pay(w, w.award(l, w.P.builder.address)))); }],
    [`7   control, late refund beside ${n}`, async (w) => { const l = await w.lock(...(n.startsWith('V1') ? [undefined, w.guard, w.hashed] : [])); const t = await add(w, w.refund(l)); w.late(); return w.dry(t.validFrom(w.deadline + HOUR)); }]])),
  '6 one payout, two bounties: a different contract later reads the payout as a reference input': async (w) => {
    const Z = { type: 'PlutusV3', script: hex('candidates/r2-review/receipt.hex') }, a = validatorToAddress('Preprod', Z), l = await w.lock(), z = await w.lock(undefined, Z, inline(Data.to(w.key('builder'))));
    const h = await w.send(pay(w, w.award(l, w.P.builder.address))), proof = (await w.lucid.utxosAt(w.P.builder.address)).find((u) => u.txHash === h);
    return w.send(w.lucid.newTx().collectFrom([z], U).readFrom([proof]).attach.SpendingValidator(Z).pay.ToAddress(w.P.poster.address, { lovelace: 100n * ADA })); },
  '7 award beside a native-script mint': async (w) => { const l = await w.lock(), n = scriptFromNative({ type: 'sig', keyHash: w.key('poster') }); return w.send(pay(w, w.award(l, w.P.builder.address)).mintAssets({ [mintingPolicyToId(n) + '00']: 1n }).attach.MintingPolicy(n)); },
  // --- stuck or awkward
  '8 the builder is also a required signer (sorts first)': async (w) => { const l = await w.lock(); return w.dry(pay(w, w.award(l, w.P.builder.address)).addSignerKey(w.key('builder'))); },
  '8b late refund with another required signer that sorts first': async (w) => { const l = await w.lock(); w.late(); return w.dry(w.refund(l).validFrom(w.deadline + HOUR).addSignerKey(w.key('builder'))); },
  '9 hashed datum, award': async (w) => { const l = await w.lock(undefined, w.guard, { kind: 'asHash', value: bountyDatum(w.key('poster'), w.deadline) }); return w.send(pay(w, w.award(l, w.P.builder.address))); },
  '9b no datum, late refund': async (w) => { const h = await w.send(pay(w, w.lucid.newTx(), w.self)); const l = await w.find(w.self, h); w.late(); return w.send(w.refund(l).validFrom(w.deadline + HOUR)); },
  '10 lock at the smallest ADA the chain allows, award in full': async (w) => { const l = await w.lock({ lovelace: 1n }); w.note = `locked ${l.assets.lovelace}`; return w.send(pay(w, w.award(l, w.P.builder.address), w.P.builder.address, l.assets)); },
  '10b same, but the winner output needs an inline datum of 100 bytes': async (w) => { const l = await w.lock({ lovelace: 1n }); return w.send(w.award(l, w.P.builder.address).pay.ToAddressWithData(w.P.builder.address, inline(Data.to('00'.repeat(100))), l.assets)); },
  '10c lock with 60 different tokens': async (w) => { const l = await w.lock({ lovelace: 20n * ADA, ...w.bundle }); return w.send(pay(w, w.award(l, w.P.builder.address), w.P.builder.address, l.assets)); },
  '11 lock at output 10, coin at output 2 of one transaction': async (w) => { let t = w.lucid.newTx(); for (let i = 0; i < 10; i++) t = t.pay.ToAddress(w.P.poster.address, { lovelace: 60n * ADA }); const h = await w.send(t.pay.ToAddressWithData(w.self, inline(bountyDatum(w.key('poster'), w.deadline)), { lovelace: 100n * ADA }));
    const l = await w.find(w.self, h), c = (await w.lucid.utxosAt(w.P.poster.address)).filter((u) => u.txHash === h && u.outputIndex === 2); w.note = `lock at ${l.outputIndex}`; return w.send(pay(w, w.award(l, w.P.builder.address).collectFrom(c))); },
  '12 wallet change placed before the payout': async (w) => { const l = await w.lock(); return w.dry(w.award(l, w.P.builder.address).pay.ToAddress(w.P.poster.address, { lovelace: 5n * ADA }).pay.ToAddress(w.P.builder.address, { lovelace: 100n * ADA })); },
  '14 two late refunds in one transaction, judged by the challenge bot': async (w) => { const a = await w.lock(), b = await w.lock(); w.late(); const d = (await w.refund(a).collectFrom([b], w.r1 ? Data.to(new Constr(1, [])) : LATE).validFrom(w.deadline + HOUR).complete()).toTransaction(), body = d.body(), list = (l) => Array.from({ length: l?.len() ?? 0 }, (_, i) => l.get(i));
    const { broken } = await import(new URL('scripts/challenge/fair.mjs', G)); w.note = 'bot: ' + broken({ signers: list(body.required_signers()).map((k) => k.to_hex()), spent: [a, b].map((l) => ({ lovelace: l.assets.lovelace, creator: w.key('poster'), deadline: w.deadline })), outputs: [], from: w.deadline + HOUR }); },
  '13 two bounties, two payouts': async (w) => { const a = await w.lock(), b = await w.lock(); return w.dry(pay(w, pay(w, w.award(a, w.P.builder.address)).collectFrom([b], pos()))); },
};
const reg = async (w, s) => { const a = validatorToRewardAddress('Preprod', s); await w.send(w.lucid.newTx().register.Stake(a, U).attach.CertificateValidator(s)); return a; };
const only = process.env.ONLY, extra = process.argv[2];
const sets = [['compact', { type: 'PlutusV3', script: hex('candidates/round2/hand4.hex') }], ['readable', { type: 'PlutusV3', script: hex('candidates/round2/ref.hex') }], ['round1', { type: 'PlutusV3', script: escrowValidator().script }, true], ...(extra ? [['fixed', { type: 'PlutusV3', script: hex(extra) }]] : [])];
for (const [name, f] of Object.entries(tries)) {
  if (only && !name.startsWith(only)) continue;
  const row = []; let why = '';
  for (const [who, guard, r1] of sets) {
    let w; try { w = await world(guard, r1, name.startsWith('10c') ? 60 : 0); w.r1 = r1; w.dry = async (tx) => { const d = await tx.complete(); w.reds = d.toTransaction().witness_set().redeemers()?.to_json(); return 'built'; }; await f(w); row.push(`${who} ALLOWED${w.note ? ` (${w.note})` : ''}`); }
    catch (e) { const m = String(e?.message ?? e).replace(/\s+/g, ' '), hit = m.match(/(\w+)\[(\d+)\] failed:?[^,}]{0,90}/); row.push(`${who} ${hit ? 'refused' : 'ERROR'}`); if (!hit || process.env.WHY) why += `\n        ${who}: ${hit ? hit[0] : m.slice(0, 260)}`; }
  }
  console.log(name + '\n     ' + row.join(' | ') + why);
}
