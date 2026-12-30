import { world, outcome, FORMS, R1, ADA, HOUR, TOKEN, L } from './lib.mjs';
const { Data, Constr, scriptFromNative, validatorToScriptHash, validatorToRewardAddress, mintingPolicyToId, credentialToAddress } = L;
const only = process.argv[2]; let bad = 0;
const always = { type: 'PlutusV3', script: '4e4d01000033222220051200120011' }; // replaced below if it doesn't run
for (const [form, guard] of Object.entries(FORMS)) {
  if (only && only !== form) continue;
  const w = await world(guard), { lucid, P, key } = w, W = 100n * ADA, sig = (t, ...p) => p.reduce((x, q) => x.addSignerKey(key(q)), t);
  const a = await w.lock(), b = await w.lock(), tok = await w.lock({ assets: { lovelace: W, [TOKEN]: 5n } }), hashed = await w.lock({ kind: 'asHash' }), theirs = await w.lock({ creator: key('thief') }), old = await w.lock({ guard: R1 });
  const other = FORMS[form === 'readable' ? 'compact' : 'readable'], sib = await w.lock({ guard: other });
  const staked = await w.lock({ address: credentialToAddress('Custom', { type: 'Script', hash: validatorToScriptHash(guard) }, { type: 'Key', hash: w.stake('poster') }) });
  const nat = scriptFromNative({ type: 'sig', keyHash: key('poster') }), natA = L.validatorToAddress('Custom', nat);
  w.as('poster'); await w.submit(lucid.newTx().pay.ToAddress(natA, { lovelace: W })); const natU = (await lucid.utxosAt(natA))[0];
  const refH = await w.submit(lucid.newTx().pay.ToAddressWithData(P.thief.address, undefined, { lovelace: 60n * ADA }, guard)); const refU = (await lucid.utxosAt(P.thief.address)).find((u) => u.txHash === refH);
  const pay = (t, to, v = { lovelace: W }) => t.pay.ToAddress(to, v), B = P.builder.address, late = w.deadline + 1000;
  const r1red = Data.to(new Constr(0, [new Constr(0, [new Constr(0, [key('builder')]), new Constr(0, [new Constr(0, [new Constr(0, [w.stake('builder')])])])])]));
  const T = [];
  const t = (want, name, f, by = 'poster') => T.push([want, name, f, by]);
  // honest
  t('open', 'award', () => sig(pay(w.spend(a), B), 'poster'));
  t('open', 'award after the deadline', () => sig(pay(w.spend(a), B), 'poster').validFrom(late));
  t('open', 'award with tokens', () => sig(pay(w.spend(tok), B, tok.assets), 'poster'));
  t('open', 'award, datum given by hash', () => sig(pay(w.spend({ ...hashed, datum: w.datum() }), B), 'poster'));
  t('open', 'award, lock address with a staking half', () => sig(pay(w.spend(staked), B), 'poster'));
  t('open', 'award through a reference script', () => sig(pay(lucid.newTx().readFrom([refU]).collectFrom([a], w.pos()), B), 'poster'));
  t('open', 'refund', () => sig(w.spend(a, w.past), 'poster').validFrom(late));
  t('open', 'refund of the staked lock', () => sig(w.spend(staked, w.past), 'poster').validFrom(late));
  t('open', 'award beside a native script (runs no phase-2 script)', () => sig(pay(w.spend(a).collectFrom([natU]).attach.SpendingValidator(nat), B), 'poster'));
  t('open', 'award with the winner cosigning as a required signer when poster sorts first', () => sig(pay(w.spend(a), B), 'poster', ...(key('builder') > key('poster') ? ['builder'] : [])));
  t('open', 'award to an address with the poster staking half (franken)', () => sig(pay(w.spend(a), w.keyAddr(key('builder'), { type: 'Key', hash: w.stake('poster') })), 'poster'));
  t('open', 'UNAVOIDABLE award to the poster staking key used as a payment key', () => sig(pay(w.spend(a), w.keyAddr(w.stake('poster'))), 'poster'));
  t('open', 'payout with a datum on it', () => sig(w.spend(a).pay.ToAddressWithData(B, { kind: 'inline', value: w.datum() }, { lovelace: W }), 'poster'));
  // poster, early
  t('refused', 'pay self', () => sig(pay(w.spend(a), P.poster.address), 'poster'));
  t('refused', 'pay self, no staking half', () => sig(pay(w.spend(a), w.keyAddr(key('poster'))), 'poster'));
  t('refused', 'pay self, builder staking half', () => sig(pay(w.spend(a), w.keyAddr(key('poster'), { type: 'Key', hash: w.stake('builder') })), 'poster'));
  t('refused', 'pay the escrow itself, fresh datum', () => sig(w.spend(a).pay.ToAddressWithData(w.addr(guard), { kind: 'inline', value: w.datum({ deadline: 0 }) }, { lovelace: W }), 'poster'));
  t('refused', 'pay a native script of the poster', () => sig(pay(w.spend(a), natA), 'poster'));
  t('refused', 'pay the old contract', () => sig(w.spend(a).pay.ToAddressWithData(w.addr(R1), { kind: 'inline', value: w.datum() }, { lovelace: W }), 'poster'));
  t('refused', 'one lovelace short', () => sig(pay(w.spend(a), B, { lovelace: W - 1n }), 'poster'));
  t('refused', 'one lovelace over', () => sig(pay(w.spend(a), B, { lovelace: W + 1n }), 'poster'));
  t('refused', 'builder paid second', () => sig(pay(pay(w.spend(a), P.thief.address, { lovelace: 3n * ADA }), B), 'poster'));
  t('refused', 'tokens kept', () => sig(pay(w.spend(tok), B), 'poster'));
  t('refused', 'nobody paid', () => sig(w.spend(a), 'poster'));
  for (const [n, r] of [['negative position', -1n], ['very negative', -(10n ** 30n)], ['past end', 99n], ['just past the end', 1n], ['huge position', 10n ** 30n]]) t('refused', 'early, ' + n, () => sig(pay(lucid.newTx().collectFrom([a], Data.to(r)).attach.SpendingValidator(guard), P.poster.address), 'poster'));
  t('refused', 'refund, no start', () => sig(w.spend(a, w.past), 'poster'));
  t('refused', 'refund, end only', () => sig(w.spend(a, w.past), 'poster').validTo(w.deadline + 9 * HOUR));
  t('refused', 'refund at the deadline', () => sig(w.spend(a, w.past), 'poster').validFrom(w.deadline));
  t('refused', 'refund before, to after', () => sig(w.spend(a, w.past), 'poster').validFrom(w.deadline - HOUR).validTo(w.deadline + HOUR));
  // one payout counted twice
  t('refused', 'two locks, one payout', () => sig(pay(w.spend(a).collectFrom([b], w.pos()), B), 'poster'));
  t('refused', 'two locks, two payouts', () => sig(pay(pay(w.spend(a).collectFrom([b], w.pos()), B), B), 'poster'));
  t('refused', 'two refunds after the deadline', () => sig(w.spend(a, w.past).collectFrom([b], w.past), 'poster').validFrom(late));
  t('refused', 'award one, refund one, after the deadline', () => sig(pay(w.spend(a).collectFrom([b], w.past), B), 'poster').validFrom(late));
  t('refused', 'beside the current contract', () => sig(pay(w.spend(a).collectFrom([old], r1red).attach.SpendingValidator(R1), B), 'poster'));
  t('refused', 'beside the other form of this contract', () => sig(pay(w.spend(a).collectFrom([sib], w.pos()).attach.SpendingValidator(other), B), 'poster'));
  t('refused', 'beside its own staked address', () => sig(pay(w.spend(a).collectFrom([staked], w.pos()), B), 'poster'));
  // anyone else
  t('refused', 'nobody listed as signer', () => pay(w.spend(a), P.thief.address), 'thief');
  t('refused', 'thief signs', () => sig(pay(w.spend(a), P.thief.address), 'thief'), 'thief');
  t('refused', 'thief refunds late', () => sig(w.spend(a, w.past), 'thief').validFrom(late), 'thief');
  t('refused', 'thief beside own lock', () => sig(pay(w.spend(a).collectFrom([theirs], w.pos()), B), 'thief'), 'thief');
  t('refused', 'poster signs but is not listed as required', () => pay(w.spend(a), B));
  // the escrow hash used for something other than spending
  t('refused', 'mint under the escrow hash', () => sig(lucid.newTx().mintAssets({ [mintingPolicyToId(guard) + '00']: 1n }, Data.to(0n)).attach.MintingPolicy(guard), 'poster'));
  t('refused', 'mint beside an award', () => sig(pay(w.spend(a).mintAssets({ [mintingPolicyToId(guard) + '00']: 1n }, Data.to(0n)).attach.MintingPolicy(guard), B), 'poster'));
  // malformed redeemers and datums
  for (const [n, r] of [['Constr 0 [0]', new Constr(0, [0n])], ['list', [0n]], ['bytes', '00'], ['old refund', new Constr(1, [])], ['old award', Data.from(r1red)], ['map', new Map()]]) t('refused', 'redeemer ' + n, () => sig(pay(lucid.newTx().collectFrom([a], Data.to(r)).attach.SpendingValidator(guard), B), 'poster'));
  const D = { 'extra field': new Constr(0, [key('poster'), BigInt(w.deadline), 0n]), 'constructor 1': new Constr(1, [key('poster'), BigInt(w.deadline)]), 'no deadline': new Constr(0, [key('poster')]), 'deadline is bytes': new Constr(0, [key('poster'), '00']), 'creator is an integer': new Constr(0, [5n, BigInt(w.deadline)]), 'fields swapped': new Constr(0, [BigInt(w.deadline), key('poster')]), 'a list': [key('poster'), BigInt(w.deadline)], 'deadline 10^30': new Constr(0, [key('poster'), 10n ** 30n]), 'deadline negative': new Constr(0, [key('poster'), -1n]) };
  for (const [n, d] of Object.entries(D)) { const u = await w.lock({ datum: Data.to(d) }); t('?', `datum ${n}: award`, () => sig(pay(w.spend(u), B), 'poster')); t('?', `datum ${n}: refund late`, () => sig(w.spend(u, w.past), 'poster').validFrom(late)); }
  let n = 0; console.log('=====', form);
  for (const [want, name, f, by] of T) { w.as(by); const o = await outcome(f); n++; const wrong = want !== '?' && o.r !== want; if (wrong) bad++; if (wrong || want === '?' || o.r === 'setup' || /UNAV|franken|native/.test(name)) console.log(wrong ? '  !!' : '    ', o.r.padEnd(8), name, o.r === 'setup' || wrong ? '| ' + (o.why ?? '') : ''); }
  console.log(`  ${n} cases, ${T.filter((x) => x[0] !== '?').length} with an expected answer`);
}
console.log(bad ? `${bad} not as expected` : 'all as expected');
