import { world, outcome, FORMS, PARAMS, ADA, HOUR, L } from './lib.mjs';
const { Data, Constr, validatorToRewardAddress, credentialToAddress, mintingPolicyToId } = L;
const say = (n, o) => console.log('  ', o.r.padEnd(8), n, o.r === 'open' ? `fee ${o.d.toTransaction().body().fee()} size ${o.d.toTransaction().to_cbor_bytes().length} units ${JSON.stringify([...(o.d.toTransaction().witness_set().redeemers()?.to_json() ?? '').matchAll(/"(mem|steps)":\s*"?(\d+)/g)].map((x) => x[2]))}` : o.why);
for (const [form, guard] of Object.entries(FORMS)) {
  console.log('=====', form);
  const w = await world(guard), { lucid, P, key } = w, W = 100n * ADA, sig = (t, ...p) => p.reduce((x, q) => x.addSignerKey(key(q)), t), B = P.builder.address;
  const a = await w.lock(); w.as('poster');
  // other purposes
  const reward = validatorToRewardAddress('Custom', guard);
  say('register the escrow hash as a stake key', await outcome(() => sig(lucid.newTx().register.Stake(reward).attach.CertificateValidator(guard), 'poster')));
  say('deregister with a redeemer', await outcome(() => sig(lucid.newTx().deRegisterStake(reward, Data.to(0n)).attach.CertificateValidator(guard), 'poster')));
  say('withdraw 0 from the escrow hash beside an award', await outcome(() => sig(w.spend(a).withdraw(reward, 0n, Data.to(0n)).attach.WithdrawalValidator(guard).pay.ToAddress(B, { lovelace: W }), 'poster')));
  // two signers in both orders
  for (const q of ['builder', 'thief']) say(`award, ${q} also listed as signer; poster sorts ${key('poster') < key(q) ? 'first' : 'second'}`, await outcome(() => sig(w.spend(a).pay.ToAddress(B, { lovelace: W }), 'poster', q)));
  // same transaction id, output index 2 beside 10
  { const send = await (async () => { let t = lucid.newTx(); for (let i = 0; i < 12; i++) t = i === 2 || i === 10 ? t.pay.ToAddressWithData(w.addr(guard), { kind: 'inline', value: w.datum() }, { lovelace: W }) : t.pay.ToAddress(P.poster.address, { lovelace: 30n * ADA }); return w.submit(t); })();
    const at = await lucid.utxosAt(w.addr(guard)), mine = await lucid.utxosAt(P.poster.address);
    for (const [l, c] of [[10, 3], [2, 11], [10, 11], [2, 1]]) { const u = at.find((x) => x.txHash === send && x.outputIndex === l), k = mine.find((x) => x.txHash === send && x.outputIndex === c); say(`award, lock is output ${l}, coin is output ${c} of the same transaction`, await outcome(() => sig(lucid.newTx().collectFrom([k]).collectFrom([u], w.pos()).attach.SpendingValidator(guard).pay.ToAddress(B, { lovelace: W }), 'poster'))); } }
  // small lock, long winner address
  for (const n of [1_000_000n, 1_100_000n, 1_200_000n, 2_000_000n]) { let u; try { u = await w.lock({ assets: { lovelace: n } }); } catch (e) { console.log('   cannot lock', n, String(e.message ?? e).slice(0, 90)); continue; } say(`lock really holds ${u.assets.lovelace}, award`, await outcome(() => sig(w.spend(u).pay.ToAddress(B, u.assets), 'poster'))); }
  // many inputs
  for (const n of [50, 150, 250]) { let t = lucid.newTx(); for (let i = 0; i < n; i++) t = t.pay.ToAddress(P.poster.address, { lovelace: 2n * ADA }); const h = []; try { h.push(await w.submit(t)); } catch (e) { console.log('   split failed', n, String(e.message ?? e).slice(0, 80)); continue; }
    const cs = (await lucid.utxosAt(P.poster.address)).filter((x) => h.includes(x.txHash)); say(`award beside ${cs.length} coins`, await outcome(() => sig(lucid.newTx().collectFrom(cs).collectFrom([a], w.pos()).attach.SpendingValidator(guard).pay.ToAddress(B, { lovelace: W }), 'poster')));
    say(`refund beside ${cs.length} coins`, await outcome(() => sig(lucid.newTx().collectFrom(cs).collectFrom([a], w.past).attach.SpendingValidator(guard).validFrom(w.deadline + 1000), 'poster'))); }
  // payout that carries a big reference script
  { const { applyDoubleCborEncoding } = L; const big = { type: 'PlutusV3', script: guard.script }; say('payout carries a reference script', await outcome(() => sig(w.spend(a).pay.ToAddressWithData(B, undefined, { lovelace: W }, big), 'poster'))); }
}
// a lock with many tokens
for (const [form, guard] of Object.entries(FORMS)) {
  const units = Array.from({ length: 110 }, (_, i) => (i % 40).toString(16).padStart(2, '0').repeat(28) + i.toString(16).padStart(2, '0'));
  const rich = L.generateEmulatorAccount({ lovelace: 900n * ADA, ...Object.fromEntries(units.map((u) => [u, 5n])) }), w = await world(guard, { accounts: [rich] });
  w.lucid.selectWallet.fromSeed(rich.seedPhrase); const k = L.paymentCredentialOf(rich.address).hash;
  const h = await w.submit(w.lucid.newTx().pay.ToAddressWithData(w.addr(guard), { kind: 'inline', value: w.datum({ creator: k }) }, { lovelace: 100n * ADA, ...Object.fromEntries(units.map((u) => [u, 5n])) }));
  const u = (await w.lucid.utxosAt(w.addr(guard))).find((x) => x.txHash === h);
  say(form + ': award of a lock with 110 tokens under 40 policies', await outcome(() => w.spend(u).pay.ToAddress(w.P.builder.address, u.assets).addSignerKey(k)));
}
