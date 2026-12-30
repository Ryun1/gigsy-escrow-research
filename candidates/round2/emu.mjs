// emu.mjs NEW.hex REF.hex : the Round 2 design in the judge's own emulator (adapted from Gigsy's scripts/cheaper/judge.mjs).
import fs from 'node:fs';
const G = new URL('../../third_party/Gigsy/', import.meta.url);
import { Constr, Data, Emulator, Lucid, PROTOCOL_PARAMETERS_DEFAULT, credentialToAddress, generateEmulatorAccount, paymentCredentialOf, validatorToAddress } from 'lucid-judge';
import { Data as AppData } from '@lucid-evolution/lucid';
import { createScalusEvaluator } from '@lucid-evolution/scalus-uplc';
const { addressToData, bountyDatum, escrowValidator } = await import(new URL('src/utils/escrow.ts', G));
const V3 = JSON.parse(fs.readFileSync(new URL('scripts/cheaper/v3-costs.json', G), 'utf8'));
const PARAMS = { ...PROTOCOL_PARAMETERS_DEFAULT, maxTxExMem: 16_500_000n, costModels: { ...PROTOCOL_PARAMETERS_DEFAULT.costModels, PlutusV3: V3 } };
const ADA = 1_000_000n, TOKEN = `${'ab'.repeat(28)}746f6b656e`, HOUR = 3_600_000;
const price = (b, m, c) => Math.ceil(b * PARAMS.minFeeA + m * PARAMS.priceMem + c * PARAMS.priceStep);
const R1 = { type: 'PlutusV3', script: escrowValidator().script }, R1b = { type: 'PlutusV3', script: fs.readFileSync(new URL('./r1-other.hex', import.meta.url), 'utf8').trim() };
const open = async (script) => {
  const guard = { type: 'PlutusV3', script };
  const P = Object.fromEntries(['poster', 'builder', 'thief'].map((p) => [p, generateEmulatorAccount({ lovelace: 30_000n * ADA, [TOKEN]: 1000n })]));
  const emulator = new Emulator(Object.values(P), PARAMS); emulator.time = 1_800_000_000_000;
  const lucid = await Lucid(emulator, 'Custom', { evaluator: createScalusEvaluator({ protocolMajorVersion: 11 }) });
  const addr = (g) => validatorToAddress('Preprod', g), deadline = emulator.now() + 48 * HOUR, key = (p) => paymentCredentialOf(P[p].address).hash;
  const at = (p) => p === 'contract' ? addr(guard) : p === 'r1' ? addr(R1) : p.endsWith('*') ? credentialToAddress('Preprod', { type: 'Key', hash: key(p.slice(0, -1)) }) : P[p].address;
  const as = (p) => lucid.selectWallet.fromSeed(P[p].seedPhrase); as('poster');
  const send = async (tx) => { const h = await (await (await tx.complete()).sign.withWallet().complete()).submit(); emulator.awaitBlock(1); return h; };
  const lock = async (assets, g = guard, who = 'poster') => { const h = await send(lucid.newTx().pay.ToAddressWithData(addr(g), { kind: 'inline', value: bountyDatum(key(who), deadline) }, assets)); return (await lucid.utxosAt(addr(g))).find((u) => u.txHash === h); };
  const locks = { a: await lock({ lovelace: 100n * ADA }), b: await lock({ lovelace: 100n * ADA }), big: await lock({ lovelace: 7000n * ADA }), small: await lock({ lovelace: 2n * ADA }),
    token: await lock({ lovelace: 100n * ADA, [TOKEN]: 5n }), theirs: await lock({ lovelace: 100n * ADA }, guard, 'builder'), r1: await lock({ lovelace: 100n * ADA }, R1), r1b: await lock({ lovelace: 100n * ADA }, R1b) };
  const coins = {};
  for (const l of ['a', 'big']) { coins[l] = {}; while (!coins[l].before || !coins[l].after) { const h = await send(lucid.newTx().pay.ToAddress(P.poster.address, { lovelace: 77n * ADA })); const c = (await lucid.utxosAt(P.poster.address)).find((u) => u.txHash === h && u.assets.lovelace === 77n * ADA); coins[l][h < locks[l].txHash ? 'before' : 'after'] ??= c; } }
  const r1award = (p) => Data.to(new Constr(0, [Data.from(AppData.to(addressToData(at(p))))]));
  const own = (d) => ({ kind: 'self', makeRedeemer: (i) => Data.to(BigInt(i) + BigInt(d)) });
  const run = async (c) => {
    as(c.by ?? 'poster'); let tx = lucid.newTx();
    try {
      for (const l of c.spend) tx = tx.collectFrom([locks[l]], c.red ?? own(c.off ?? 0)); if (c.spend.length) tx = tx.attach.SpendingValidator(guard);
      for (const [l, w] of c.r1 ?? []) tx = tx.collectFrom([locks[l]], r1award(w)).attach.SpendingValidator(l === 'r1' ? R1 : R1b);
      if (c.coin) tx = tx.collectFrom([coins[c.spend[0]][c.coin]]);
      for (const [to, ada, extra] of c.pays ?? []) tx = tx.pay.ToAddress(at(to), { lovelace: typeof ada === 'bigint' ? ada : BigInt(ada) * ADA, ...extra });
      for (const s of c.signed ?? []) tx = tx.addSignerKey(key(s));
      if (c.from !== undefined) tx = tx.validFrom(deadline + c.from); if (c.to !== undefined) tx = tx.validTo(deadline + c.to);
      const done = (await tx.complete()).toTransaction(), units = [...done.witness_set().redeemers().to_json().matchAll(/"mem":\s*"?(\d+)"?[^}]*?"steps":\s*"?(\d+)/g)];
      return { mem: units.reduce((n, u) => n + Number(u[1]), 0), cpu: units.reduce((n, u) => n + Number(u[2]), 0), size: done.to_cbor_bytes().length };
    } catch (e) { const why = String(e?.message ?? e); if (/\b\w+\[\d+\] failed:/.test(why)) return null; throw new Error('setup: ' + why.slice(0, 200)); }
  };
  return run;
};
const ok = { spend: ['a'], pays: [['builder', 100]], signed: ['poster'] }, REF = Data.to(999n), back = { spend: ['a'], red: REF, pays: [['poster', 100]], signed: ['poster'] };
const awards = [ok, { ...ok, from: -HOUR, to: 0 }, { ...ok, spend: ['big'], pays: [['builder', 7000]] }, { ...ok, pays: [['thief', 100]] }, { ...ok, pays: [['builder', 100], ['thief', 3]] }, { ...ok, pays: [['builder*', 100]] }];
const refunds = [{ ...back, from: 1000 }, { spend: ['big'], red: REF, signed: ['poster'], from: 5 * HOUR, to: 9 * HOUR }];
const both = (l) => l.flatMap((c) => [{ ...c, coin: 'before' }, { ...c, coin: 'after' }]);
const yes = [...both(awards), ...both(refunds), { ...ok, from: 1000 }, { ...ok, spend: ['token'], pays: [['builder', 100, { [TOKEN]: 5n }]] }, { ...ok, spend: ['small'], pays: [['builder', 2]] }, { ...back, spend: ['a', 'b'], from: 1000 }, { ...back, pays: [['thief', 100]], from: 1000 }];
const no = { 'two locks, one payout': { ...ok, spend: ['a', 'b'] }, 'two locks, two payouts': { ...ok, spend: ['a', 'b'], pays: [['builder', 100], ['builder', 100]] }, 'shared with a Round 1 lock': { ...ok, r1: [['r1', 'builder']] },
  'nobody paid': { ...ok, pays: [] }, 'one lovelace short': { ...ok, pays: [['builder', 100n * ADA - 1n]] }, 'paid second': { ...ok, pays: [['thief', 3], ['builder', 100]] }, 'tokens kept': { ...ok, spend: ['token'] }, 'pays the poster': { ...ok, pays: [['poster', 100]] }, 'pays the poster, no stake': { ...ok, pays: [['poster*', 100]] },
  'not signed': { ...ok, by: 'thief', signed: ['thief'] }, 'wrong poster': { ...ok, spend: ['theirs'] }, 'no signers listed': { ...ok, signed: [] }, 'wrong position': { ...ok, off: -1, coin: 'before' }, 'position of the coin': { ...ok, off: 1, coin: 'after' },
  'refund at the deadline': { ...back, from: 0 }, 'refund before': { ...back, from: -1000 }, 'refund, no start time': back, 'refund, end time only': { ...back, to: HOUR }, 'refund by a thief': { ...back, by: 'thief', signed: ['thief'], from: 1000 },
  'award and refund together': { ...ok, spend: ['a', 'b'], red: undefined, from: 1000 }, 'redeemer Constr': { ...ok, red: Data.to(new Constr(0, [0n])) }, 'redeemer bytes': { ...ok, red: Data.to('00') } };
const [new_, ref_] = process.argv.slice(2).map((p) => fs.readFileSync(p, 'utf8').trim()); let bad = 0;
for (const [name, script] of [['new', new_], ['readable', ref_]]) {
  const run = await open(script), avg = async (l) => { let m = 0, c = 0, s = 0; for (const x of both(l)) { const r = await run(x); if (!r) throw new Error(name + ' refused a priced case'); m += r.mem; c += r.cpu; s += r.size; } const n = l.length * 2; return [Math.round(m / n), Math.round(c / n), Math.round(s / n)]; };
  const A = await avg(awards), F = await avg(refunds), B = script.length / 2; console.log(name, B, 'bytes; award', price(B, A[0], A[1]), 'refund', price(B, F[0], F[1]), 'mem', A[0], 'cpu', A[1], 'whole tx', A[2], 'bytes');
  let y = 0, n = 0; for (const c of yes) (await run(c)) ? y++ : (bad++, console.log('  WRONGLY REFUSED', JSON.stringify(c)));
  for (const [k, c] of Object.entries(no)) { let r; try { r = await run(c); } catch (e) { console.log('  setup problem:', k, e.message); bad++; continue; } if (r) { bad++; console.log('  WRONGLY ALLOWED', k); } else n++; }
  console.log(`  allowed ${y} of ${yes.length}, refused ${n} of ${Object.keys(no).length}`);
  if (name === 'new') { const h = await run({ spend: [], r1: [['r1', 'builder'], ['r1b', 'builder']], pays: [['builder', 100]], signed: ['poster'] }); console.log('  Round 1 rules, two different contracts holding 200 ADA, one 100 ADA payout:', h ? 'ALLOWED' : 'refused'); }
}
console.log(bad ? `${bad} problems` : 'all as expected');
