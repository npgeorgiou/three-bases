/* Steps 8.3 and 8.6: the core of the real-game tests, shared by the command line (kwtest.js) and the page
   (kwtest_page.js -> factions/roster/kwtest.html). makeKwCore(game source, test cards, evalCode, opts) loads the game's
   rules with the hooks below, and returns runOne (one block of games), priceKeyword and playTry. evalCode runs code and
   returns its globalThis.__api; opts.draws sets the cards drawn each round; opts.log prints a line.
   The menu of effects, the test cards and the keyword's test: see kwtest.js. */
'use strict';
function makeKwCore(gameSrc, TESTCARDS, evalCode, opts = {}) {
let src = gameSrc;
const LOG = opts.log || (s => console.log(s));
// each hook is a small text change to the loaded rules; a change that no longer applies stops the tool
const PATCH = [
  // group EH: hooks fitted to today's game rules (stat gains are ps/pd, permanent; bs/bd are the game's position bonuses)
  ["  log(s, `${unitName(u)} (${deckName(s, ctl(u))}) dies${why ? ' — ' + why : ''}.`);", "  log(s, `${unitName(u)} (${deckName(s, ctl(u))}) dies${why ? ' — ' + why : ''}.`);\n  __on(s, 'dies', u);"],
  ["  if (dies) { kill(s, target, 'hit by ' + source, { killer: sourceId, silent: true }); return { killed: true, excess: str - def, t: target }; }",
   "  if (dies) { kill(s, target, 'hit by ' + source, { killer: sourceId, silent: true }); __on(s, 'kills', byId(s, sourceId), target, str - def); return { killed: true, excess: str - def, t: target }; }"],
  ['  const def = defenceOf(target), dies = str >= def;', '  if (cardOf(target).armor) { str -= 1; if (cardOf(target).kwcard) s.fires = (s.fires || 0) + 1; if (str <= 0) return null; }\n  const def = defenceOf(target), dies = str >= def;'],
  ['    const card = CARDS[k];\n', '    const card = CARDS[k];\n    if (card.spell) { __spellActs(s, p, k, hi, out); return; }\n'],
  ['if (deployFits(s, p, lane, k, r, c, o)) out.push(', 'if (deployFits(s, p, lane, k, r, c, o) && __placeOk(s, p, card, lane, r, c, o)) out.push('],
  ["  if (a.t === 'deploy') return CARDS[hand[a.hi]].cost;", "  if (a.t === 'deploy' || a.t === 'spell') return CARDS[hand[a.hi]].cost;"],
  ["  if (a.t === 'pass' || a.t === 'deploy' || PENDING_STEPS.has(a.t)) return false;", "  if (a.t === 'pass' || a.t === 'deploy' || a.t === 'spell' || PENDING_STEPS.has(a.t)) return false;"],
  ['  const c = cardOf(u), str = fixedStr !== undefined ? fixedStr : strengthOf(u),', '  if (cardOf(u).kwcard && cardOf(u).brace) s.fires = (s.fires || 0) + 1;\n  const c = cardOf(u), str = fixedStr !== undefined ? fixedStr : (cardOf(u).brace ? defenceOf(u) : strengthOf(u)),'],
  ["const attackCost = u => (kw(u, 'flurry') && (u.atk || 0) >= 1 ? 0 : unitSupply(u));", "const attackCost = u => (u.freeAtk ? 0 : kw(u, 'flurry') && (u.atk || 0) >= 1 ? 0 : unitSupply(u));"],
  ['  return reaches(a, t);\n}', '  if (!reaches(a, t)) return false;\n  return !(!cardOf(t).guard && s.units.some(g => g.owner === t.owner && g.lane === t.lane && cardOf(g).guard && reaches(a, g)));\n}'],
  ["  target.dmg = (target.dmg || 0) + str;", "  target.dmg = (target.dmg || 0) + str;\n  __on(s, 'hit', target, sourceId);"],
  ["    s.units.push(u);", "    s.units.push(u);\n    __on(s, 'placed', u);"],
  ["    strike(s, u, t, unitName(u));", "    if (cardOf(t).guard && cardOf(t).kwcard) s.fires = (s.fires || 0) + 1;\n    strike(s, u, t, unitName(u));\n    __on(s, 'attacks', byId(s, u.id));"],
  ["    Object.assign(u, { lane, r: a.r, c: a.c, o, moved: u.mv >= maxMoves(u) });", "    const kwMoved = a.r !== u.r || a.c !== u.c || lane !== u.lane;\n    if (kwMoved && lane !== u.lane && cardOf(u).kwcard && cardOf(u).barge) s.fires = (s.fires || 0) + 1;\n    Object.assign(u, { lane, r: a.r, c: a.c, o, moved: u.mv >= maxMoves(u) });\n    if (kwMoved) __on(s, 'moves', u);"],
  ["    s.owner[lane] = o;", "    const was = s.owner[lane];\n    s.owner[lane] = o;\n    __on(s, 'base', lane, o, was);"],
  ["    log(s, deckName(s, p) + ' passes.');", "    log(s, deckName(s, p) + ' passes.');\n    __on(s, 'pass', p);"],
  ["  for (const [, n] of moved) P.reserve += n;", "  for (const [, n] of moved) P.reserve += n;\n  if (P.reserve > before) __on(s, 'carry', p);"],
  ["  log(s, `Both sides pass. Round ${s.round} ends.`);", "  log(s, `Both sides pass. Round ${s.round} ends.`);\n  __on(s, 'round_end');"],
  ["  for (const u of s.units) { u.moved = false; u.attacked = false; u.atk = 0; u.mv = 0; u.armUsed = false; }\n  log(s, `Round ${s.round} begins.", "  for (const u of s.units) { u.moved = false; u.attacked = false; u.atk = 0; u.mv = 0; u.armUsed = false; u.freeAtk = false; }\n  s.deaths = [[0, 0, 0], [0, 0, 0]];\n  log(s, `Round ${s.round} begins."],
  // group EH: a guard that stops the next hit; moves to the same cell of a lane beside mine (barge)
  ['  if (isArmoured(target) && !target.armUsed) {', '  if (target.kwShield) { target.kwShield = 0; log(s, `${unitName(target)}: its guard stops the hit.`); return { killed: false, excess: 0, t: target }; }\n  if (isArmoured(target) && !target.armUsed) {'],
  ['  if (lane !== u.lane && (free || !cardOf(u).outrider)) return out;', '  if (lane !== u.lane && cardOf(u).barge && !cardOf(u).outrider) { if (!free && Math.abs(lane - u.lane) === 1 && o === u.o && (u.mv || 0) < maxMoves(u) && canPay(s, u.lane, moveCost(u)) && fitsCells(s, u.owner, lane, offsetsOf(u, o), u.r, u.c)) out[u.r + \',\' + u.c] = { r: u.r, c: u.c, lane, d: moveCost(u), path: [[u.r, u.c], [u.r, u.c]] }; return out; }\n  if (lane !== u.lane && (free || !cardOf(u).outrider)) return out;'],
  ['    for (const lane of cardOf(u).outrider ? LANES : [u.lane])', '    for (const lane of (cardOf(u).outrider || cardOf(u).barge) ? LANES : [u.lane])'],
];
if (opts.draws != null) PATCH.push(['DRAW_PER_ROUND = 1', 'DRAW_PER_ROUND = ' + opts.draws]);
for (const [a, b] of PATCH) { if (!src.includes(a)) throw new Error('a hook no longer fits the game rules: ' + a.trim().slice(0, 70)); src = src.replace(a, b); }

const harness = `
;globalThis.__setRandom = f => { Math.random = f; };
;const FX = new Map();          // card key -> its effects
let FXDEPTH = 0;
const enemyOf = (s, u) => s.units.filter(t => t.owner !== u.owner && t.lane === u.lane);
const kwAlliesOf = (s, u) => s.units.filter(t => t.owner === u.owner && t.lane === u.lane && t.id !== u.id);
const kwTouches = (a, b) => cellsOf(a).some(([r, c]) => cellsOf(b).some(([R, C]) => Math.abs(r - R) <= 1 && Math.abs(c - C) <= 1));
const myFront = p => (p === 0 ? 0 : ROWS - 1);
function facingOf(s, u) {
  const cols = new Set(cellsOf(u).map(([, c]) => c)), f = myFront(1 - u.owner);
  const e = enemyOf(s, u).filter(t => cellsOf(t).some(([, c]) => cols.has(c)));
  e.sort((a, b) => Math.min(...cellsOf(a).map(([r]) => Math.abs(r - f))) - Math.min(...cellsOf(b).map(([r]) => Math.abs(r - f))));
  return e.slice(0, 1);
}
const back1 = o => (o === 0 ? 1 : -1);
function behindOf(s, owner, lane, cells, not) {
  const want = new Set(cells.map(([r, c]) => (r + back1(owner)) + ',' + c));
  return s.units.filter(t => t.owner === owner && t.lane === lane && t.id !== not && cellsOf(t).some(([r, c]) => want.has(r + ',' + c)));
}
function kwTargets(s, u, to, x) {
  if (to === 'me') return [u];
  if (to === 'target') return x && x.t && byId(s, x.t.id) ? [x.t] : [];
  if (to === 'behind') return behindOf(s, u.owner, u.lane, cellsOf(u), u.id);
  if (to === 'behind_target') return x && x.cells ? behindOf(s, x.t.owner, x.t.lane, x.cells, x.t.id) : [];
  if (to === 'facing') return facingOf(s, u);
  if (to === 'reach') return enemyOf(s, u).filter(t => reaches(u, t));
  if (to === 'adjacent') return kwAlliesOf(s, u).filter(t => kwTouches(u, t));
  if (to === 'beside') return kwAlliesOf(s, u).filter(t => cellsOf(t).some(([r, c]) => cellsOf(u).some(([R, C]) => r === R && Math.abs(c - C) === 1)));
  if (to === 'lane') return kwAlliesOf(s, u);
  return [];
}
function amount(s, u, n, x) {
  if (n === 'str') return strengthOf(u);
  if (n === 'def') return defenceOf(u);
  if (n === 'beside') return kwTargets(s, u, 'beside').length;
  if (n === 'excess') return x && x.n > 0 ? x.n : 0;
  if (n === 'deaths') return (s.deaths || [[0, 0, 0], [0, 0, 0]])[u.owner][u.lane];
  return n;
}
function runFx(s, u, e, x) {
  if (e.if === 'attacked' && !u.attacked) return;
  if (e.if === 'front' && !cellsOf(u).some(([r]) => r === myFront(u.owner))) return;
  if (e.if === 'back' && cellsOf(u).some(([r]) => r === myFront(u.owner))) return;
  const n = amount(s, u, e.n, x) * (e.x || 1), p = u.owner;
  if (__ehFx(s, u, e, x, n)) return;   // group EH
  if (e.do === 'free') { u.freeAtk = true; return; }
  if (e.do === 'discard') { const h = s.players[p].hand; if (h.length) { let i = 0; h.forEach((k, j) => { if (CARDS[k].cost < CARDS[h[i]].cost) i = j; }); s.players[p].discard.push(h.splice(i, 1)[0]); } return; }
  if (e.do === 'copy') { const src = e.to === 'target' ? x && x.t : u; if (!src) return; const k = 'nokw_' + src.card; if (!CARDS[k]) { CARDS[k] = { ...cardOf(src), name: k, kwcard: 0, kwt: 0 }; CARD_MAP.set(k, CARDS[k]); } if (s.players[p].hand.length < HAND_LIMIT) s.players[p].hand.push(k); return; }
  if (e.do === 'supply') { s.pool[p][u.lane] = Math.min(LANE_SUPPLY_MAX, s.pool[p][u.lane] + n); return; }
  if (e.do === 'carry') { s.players[p].reserve = Math.min(MAX_CARRY, s.players[p].reserve + n); __on(s, 'carry', p); return; }
  if (e.do === 'draw') { __cardDraw(s, p, n); return; }   // group EH: a draw made by a card
  if (e.do === 'copy_behind') {
    const k = 'nokw_' + u.card, r = u.r + back1(p);
    if (!CARDS[k]) { CARDS[k] = { ...cardOf(u), name: k, kwcard: 0, kwt: 0 }; CARD_MAP.set(k, CARDS[k]); }
    if (fitsCells(s, p, u.lane, offsetsOf(u, u.o), r, u.c)) s.units.push({ id: s.nid++, card: k, owner: p, lane: u.lane, r, c: u.c, o: u.o, dmg: 0, born: s.round });
    return;
  }
  if (e.do === 'token' && e.each) {
    const k = 'tok_1';
    if (!CARDS[k]) { CARDS[k] = { name: 'token', fac: 'test', sup: 0, cost: 0, str: 1, def: 1, size: 1, token: true }; CARD_MAP.set(k, CARDS[k]); }
    for (const [r, c] of (x && x.cells) || []) if (!s.units.some(t => t.owner === p && t.lane === u.lane && cellsOf(t).some(([R, C]) => R === r && C === c)))
      s.units.push({ id: s.nid++, card: k, owner: p, lane: u.lane, r, c, o: u.o, dmg: 0, born: s.round });
    return;
  }
  if (e.do === 'token') {
    const k = 'tok_' + JSON.stringify(cardOf(u).size);
    if (!CARDS[k]) { CARDS[k] = { name: 'token', fac: 'test', sup: 0, cost: 0, str: 1, def: 1, size: cardOf(u).size, token: true }; CARD_MAP.set(k, CARDS[k]); }
    if (fitsCells(s, p, u.lane, offsetsOf(u, u.o), u.r, u.c)) s.units.push({ id: s.nid++, card: k, owner: p, lane: u.lane, r: u.r, c: u.c, o: u.o, dmg: 0, born: s.round });
    return;
  }
  for (const t of kwTargets(s, u, e.to, x)) {
    if (!byId(s, t.id) && e.do !== 'token') continue;
    if (e.do === 'stat') { if (e.stat === 'str') t.ps = (t.ps || 0) + n; else t.pd = (t.pd || 0) + n; }
    else if (e.do === 'damage') hitUnit(s, n, t, 'effect', u.id);
    else if (e.do === 'heal') __heal(s, t, e.n === 'all' ? Infinity : n);
    else if (e.do === 'push') __push(s, t, n);
    else if (e.do === 'back') { fire(s, t, 'returned'); s.units = s.units.filter(x => x.id !== t.id); s.players[t.owner].hand.push(t.card); }
    else if (e.do === 'refresh') { t.attacked = false; t.moved = false; t.atk = 0; t.mv = 0; }
    else if (e.do === 'reattack') { t.attacked = false; t.atk = 0; }
    else if (e.do === 'eat') { const g = strengthOf(t), d = defenceOf(t); kill(s, t, 'eaten'); u.ps = (u.ps || 0) + g; if (e.both) u.pd = (u.pd || 0) + d; }
  }
}
// heals a unit; "healed" happens when it had damage to lose
function __heal(s, t, n) { if (!(t.dmg > 0)) return; t.dmg = Math.max(0, t.dmg - n); fire(s, t, 'healed'); }
// pushes an enemy one row away from its front; if the cell is taken or outside its camp, it takes n damage
function __push(s, t, n) {
  const r = t.r + back1(t.owner);
  if (fitsCells(s, t.owner, t.lane, offsetsOf(t, t.o), r, t.c, t.id)) t.r = r; else hitUnit(s, n, t, 'push');
}
function fire(s, u, when, x) {
  const list = FX.get(u.card);
  if (!list) return;
  if (cardOf(u).kwcard && list.some(e => e.when === when && e.kw)) s.fires = (s.fires || 0) + 1;
  for (const e of list) if (e.when === when) runFx(s, u, e, x);
}
function __on(s, ev, a, b, c) {
  if (FXDEPTH > 6) return;
  FXDEPTH++;
  try {
    if (ev === 'dies') {
      s.deaths = s.deaths || [[0, 0, 0], [0, 0, 0]];
      s.deaths[a.owner][a.lane]++;
      fire(s, a, 'dies', { cells: cellsOf(a) });
      for (const u of kwAlliesOf(s, a)) fire(s, u, 'ally_dies');
      for (const u of kwAlliesOf(s, a)) fire(s, u, 'front_dies', { cells: cellsOf(a) });   // group EH
    } else if (ev === 'kills') { if (a && byId(s, a.id)) fire(s, a, 'kills', { t: b, n: c, cells: cellsOf(b) }); }
    else if (ev === 'hit') { const src = b != null && byId(s, b); if (byId(s, a.id)) fire(s, a, 'hit', src ? { t: src } : null); if (src && src.owner !== a.owner) fire(s, src, 'struck', { t: a }); }
    else if (ev === 'placed' || ev === 'attacks' || ev === 'moves') { if (a && byId(s, a.id)) { if (ev === 'attacks') a.freeAtk = false; fire(s, a, ev); if (ev === 'placed') for (const u of kwAlliesOf(s, a)) fire(s, u, 'ally_placed'); } }
    else if (ev === 'base') { for (const u of s.units.filter(x => x.lane === a)) { if (u.owner === b) fire(s, u, 'base_mine'); else if (u.owner === c) fire(s, u, 'base_lost'); } }
    else if (ev === 'pass') { for (const u of s.units.filter(x => x.owner === a)) fire(s, u, 'pass'); }
    else if (ev === 'carry') { for (const u of s.units.filter(x => x.owner === a)) fire(s, u, 'carry'); }
    else if (ev === 'round_end') { (s.hands = s.hands || []).push([s.round, s.players[0].hand.length, s.players[1].hand.length]); for (const u of s.units.slice()) if (byId(s, u.id)) fire(s, u, 'round_end'); __handGrow(s); __ehBlockCount(s); }
  } finally { FXDEPTH--; }
}
// cards in hand with a "hand_round_end" stat effect grow at round end: the card becomes a copy with the stat added
function __handGrow(s) {
  for (const P of s.players) P.hand = P.hand.map(k => {
    const list = FX.get(k), e = list && list.find(f => f.when === 'hand_round_end');
    if (!e) return k;
    const g = k.replace(/~\d+$/, '') + '~' + ((+(k.match(/~(\d+)$/) || [0, 0])[1]) + e.n);
    if (!CARDS[g]) { const b = CARDS[k], up = e.stat === 'str' ? { str: b.str + e.n } : { def: b.def + e.n }; CARDS[g] = { ...b, ...up, name: g }; CARD_MAP.set(g, CARDS[g]); FX.set(g, list); }
    if (CARDS[k].kwcard) s.fires = (s.fires || 0) + 1;
    return g;
  });
}
// spells (cards with spell: true): cost, target ("ally", "enemy" or "none") and effects on the target
function __spellActs(s, p, k, hi, out) {
  const card = CARDS[k];
  for (const lane of LANES) {
    if (!canPay(s, lane, card.cost)) continue;
    if (card.target === 'none') { out.push({ t: 'spell', hi, lane }); continue; }
    for (const t of s.units) if (t.lane === lane && !cardOf(t).token && (card.target === 'ally') === (t.owner === p)) out.push({ t: 'spell', hi, lane, tid: t.id });
  }
}
ACTIONS.spell = (s, p, a) => {
  const k = s.players[p].hand.splice(a.hi, 1)[0], card = CARDS[k], t = a.tid != null ? byId(s, a.tid) : null;
  pay(s, a.lane, card.cost);
  s.players[p].discard.push(k);
  log(s, deckName(s, p) + ' casts ' + card.name + '.');
  for (const e of card.fx) {
    if (e.do === 'draw') { __cardDraw(s, p, e.n);   // group EH: a draw made by a card
      for (const u of s.units.filter(x => x.owner === p)) fire(s, u, 'drawn'); continue; }
    if (!t || !byId(s, t.id)) continue;
    if (e.do === 'damage') hitUnit(s, e.n, t, card.name);
    else if (e.do === 'stat') { if (e.stat === 'str') t.ps = (t.ps || 0) + e.n; else t.pd = (t.pd || 0) + e.n; }
    else if (e.do === 'heal') __heal(s, t, e.n === 'all' ? Infinity : e.n);
    else if (e.do === 'kill') kill(s, t, card.name);
    else if (e.do === 'back') { fire(s, t, 'returned'); s.units = s.units.filter(x => x.id !== t.id); s.players[t.owner].hand.push(t.card); }
    else if (e.do === 'adjacent_stat') for (const u of kwAlliesOf(s, t).filter(u => kwTouches(u, t))) { u.ps = (u.ps || 0) + e.n; u.pd = (u.pd || 0) + e.n; }
  }
  if (t && t.owner === p && byId(s, t.id)) fire(s, t, 'spell_target');
  for (const u of s.units.filter(x => x.owner === p && x.lane === a.lane)) fire(s, u, 'cast');
};
// where a keyword's unit may be placed: "front" (a cell in my front row), "behind_ally" (an ally of mine behind me)
function __placeOk(s, p, card, lane, r, c, o) {
  if (__ehBlocked(s, p, card, lane, r, c, o)) return false;   // group EH
  if (!card.place) return true;
  const cells = cellsAt(card.size, r, c, o);
  if (card.place === 'front') return cells.some(([R]) => R === myFront(p));
  if (card.place === 'behind_ally') return behindOf(s, p, lane, cells, -1).length > 0;
  return true;
}
// group EH: effects of the keywords of Ascendants, Collision, Thieves and Rotborn
//   do: shield (a guard that stops the next hit on me), collide (the enemy is pushed one row back; if a unit of his
//   stands there, both take n damage), step_in (when "front_dies": if the dead ally stood right in front of me, I move
//   into its cell), remains (a 0|1 with no keywords and no supply in each of my cells), eat1 (the cheapest ally adjacent
//   to me dies; I gain its strength and defence); flags: theft (draws made by my cards take the enemy's dearest card
//   from his hand instead), block (while I'm in my front row, the enemy can't place units in the front cell facing me),
//   barge (my move can go to the same cell of a lane beside mine)
const __kwFire = (s, u) => { if (cardOf(u).kwcard) s.fires = (s.fires || 0) + 1; };
function __ehFx(s, u, e, x, n) {
  const p = u.owner;
  if (e.do === 'shield') { u.kwShield = 1; return true; }
  if (e.do === 'remains') {
    const k = 'tok_01';
    if (!CARDS[k]) { CARDS[k] = { name: 'remains', fac: 'test', sup: 0, cost: 0, str: 0, def: 1, size: 1, token: true }; CARD_MAP.set(k, CARDS[k]); }
    for (const [r, c] of (x && x.cells) || []) if (!s.units.some(t => t.owner === p && t.lane === u.lane && cellsOf(t).some(([R, C]) => R === r && C === c)))
      s.units.push({ id: s.nid++, card: k, owner: p, lane: u.lane, r, c, o: 0, dmg: 0, born: s.round });
    return true;
  }
  if (e.do === 'step_in') {
    const fwd = -back1(p), dead = new Set(((x && x.cells) || []).map(([r, c]) => r + ',' + c)), mine = cellsOf(u);
    if (!mine.some(([r, c]) => dead.has((r + fwd) + ',' + c))) return true;
    const to = mine.map(([r, c]) => [r + fwd, c]);
    if (to.some(([r]) => r < 0 || r >= ROWS)) return true;
    if (s.units.some(t => t.id !== u.id && t.owner === p && t.lane === u.lane && cellsOf(t).some(([R, C]) => to.some(([r, c]) => r === R && c === C)))) return true;
    u.r += fwd;
    __kwFire(s, u);
    return true;
  }
  if (e.do === 'collide') {
    const t = x && x.t;
    if (!t || !byId(s, t.id)) return true;
    const r2 = t.r + back1(t.owner), to = cellsOf(t).map(([r, c]) => [r + back1(t.owner), c]);
    if (to.some(([r]) => r < 0 || r >= ROWS)) return true;
    const hit = s.units.filter(v => v.id !== t.id && v.owner === t.owner && v.lane === t.lane && cellsOf(v).some(([R, C]) => to.some(([r, c]) => r === R && c === C)));
    if (!hit.length) { if (fitsCells(s, t.owner, t.lane, offsetsOf(t, t.o), r2, t.c, t.id)) { t.r = r2; applyAuras(s); } return true; }
    for (const v of [t, ...hit]) if (byId(s, v.id)) hitUnit(s, n, v, 'collision');
    return true;
  }
  if (e.do === 'eat1') {
    const a = kwAlliesOf(s, u).filter(t => kwTouches(u, t)).sort((a, b) => (cardOf(a).cost || 0) - (cardOf(b).cost || 0) || (strengthOf(b) + defenceOf(b)) - (strengthOf(a) + defenceOf(a)))[0];
    if (!a) return true;
    const g = strengthOf(a), d = defenceOf(a);
    kill(s, a, 'eaten');
    u.ps = (u.ps || 0) + g; u.pd = (u.pd || 0) + d;
    return true;
  }
  return false;
}
function __cardDraw(s, p, n) {
  for (let i = 0; i < n; i++) {
    const thief = s.units.find(u => u.owner === p && cardOf(u).theft), his = s.players[1 - p].hand, mine = s.players[p].hand;
    if (thief && his.length && mine.length < HAND_LIMIT) {
      let j = 0; his.forEach((k, m) => { if (CARDS[k].cost > CARDS[his[j]].cost) j = m; });
      mine.push(his.splice(j, 1)[0]);
      __kwFire(s, thief);
    } else drawCards(s, p, 1);
  }
}
function __ehBlocked(s, p, card, lane, r, c, o) {
  const f = myFront(p), ef = myFront(1 - p), cells = cellsAt(card.size, r, c, o) || [];
  return cells.some(([R, C]) => R === f && s.units.some(u => u.owner !== p && u.lane === lane && cardOf(u).block && cellsOf(u).some(([r2, c2]) => r2 === ef && c2 === C)));
}
// a blocker in its front row facing an empty enemy front cell at round end counts as going off once
function __ehBlockCount(s) {
  for (const u of s.units) if (cardOf(u).block && cardOf(u).kwcard) {
    const f = myFront(u.owner), ef = myFront(1 - u.owner);
    for (const [r, c] of cellsOf(u)) if (r === f && !s.units.some(t => t.owner !== u.owner && t.lane === u.lane && cellsOf(t).some(([R, C]) => R === ef && C === c))) __kwFire(s, u);
  }
}
KW_RULES.push(['kwt', 'the tested keyword', KW_ALWAYS]);
globalThis.__api = { __setRandom: globalThis.__setRandom, CARDS, CARD_MAP, DECKS, FX, newGame, aiMulligan, chooseIfelseAction, applyAction, BENCH_VALUES, endRedraws };
`;
const api = evalCode(src + harness);
const { CARDS, CARD_MAP, DECKS, FX, newGame, aiMulligan, chooseIfelseAction, applyAction, BENCH_VALUES, endRedraws } = api;
let seed = 12345;
api.__setRandom(() => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; });
const B = [3, 5, 7, 8, 10, 12, 14, 16, 18, 20];               // summary/09: stat points by supply
const SHAPES = { m: [1, 0, 0], r: [1, 3, 1], l2: [2, 1, 0], q: [4, 3, 0], l3: [3, 2, 0] };
const SIZE_MINUS = { 1: 0, 2: 1, 3: 2, 4: 3 };
function plain(kind, c, tag = '', minus = 0, fx = null, extra = {}) {
  const [size, sm, ranged] = SHAPES[kind], t = Math.max(1, B[c - 1] - sm - minus), k = `p_${kind}${c}${tag}`;
  const str = extra.tough ? Math.max(1, Math.floor(t / 3)) : Math.floor(t / 2);     // tough: a third strength, the rest defence
  CARDS[k] = { name: k, fac: 'test', sup: c, cost: c, str, def: t - str, size, ranged, ...extra };
  CARD_MAP.set(k, CARDS[k]);
  if (fx) FX.set(k, fx);
  return k;
}
// the deck: plain middle of the baseline (moment_counts.js)
const PARTS = [['m', [1, 2], 3], ['m', [3, 4, 5, 6], 2], ['r', [3, 4, 5, 6], 2], ['l2', [3, 4, 5, 6], 2], ['q', [4, 5, 6], 2], ['l3', [5, 6], 1]];
const range = a => a;
function deck(name, make) {
  const list = [];
  for (const [kind, costs, n] of PARTS) for (const c of range(costs)) list.push([make(kind, c), n]);
  DECKS[name] = { name, fac: 'test', list };
  return name;
}
function play(d0, d1, games, depth) {
  const cfg = { ...BENCH_VALUES, depth };
  cfg.kw_kwt = (cfg.uStr + cfg.uDef) / 2;      // the keyword is worth to the player the stat points its unit paid for it
  let w = [0, 0], draws = 0, fires = 0;
  const hands = [], handN = [];
  for (let g = 0; g < games; g++) {
    const [a, b] = g % 2 ? [d1, d0] : [d0, d1];
    const s = newGame(a, b);
    s.noFx = true;
    for (const p of [0, 1]) aiMulligan(s, p);
    endRedraws(s);
    for (let i = 0; i < 3000 && s.winner === null && s.round <= 30; i++) applyAction(s, chooseIfelseAction(s, cfg));
    if (s.winner === 0 || s.winner === 1) w[(s.winner === 0) === (g % 2 === 0) ? 0 : 1]++; else draws++;
    fires += s.fires || 0;
    for (const [r, a, b] of s.hands || []) { const i = Math.min(r, 9) - 1; hands[i] = (hands[i] || 0) + a + b; handN[i] = (handN[i] || 0) + 2; }
  }
  return { first: w[0], second: w[1], draws, fires, hands, handN };
}
function verdict(name, r) {
  const games = r.games, rate = (r.second + r.draws / 2) / games;
  const v = rate > 0.6 ? 'TOO STRONG' : rate < 0.4 ? 'TOO WEAK' : 'PASS';
  LOG(`${name}: wins ${(rate * 100).toFixed(0)}% of ${games} games (${r.second} won, ${r.first} lost, ${r.draws} neither), goes off ${(r.fires / games).toFixed(1)} times a game ${v}`);
  return v;
}
const budgetOf = v => +((v.match(/budget:\s*([\d.]+)/) || [])[1] || 0);
const flags = fx => Object.assign({}, ...fx.filter(e => !e.when));
const acts = fx => fx.filter(e => e.when);
function testCard(key) {
  const t = TESTCARDS[key], k = 'tc_' + key;
  if (!t) throw new Error('no test card ' + key);
  if (!CARDS[k]) {
    CARDS[k] = t.spell ? { name: t.name, fac: 'test', cost: t.cost, spell: true, target: t.target, fx: t.fx }
      : { name: t.name, fac: 'test', sup: t.cost, cost: t.cost, str: t.str, def: t.def, size: t.size || 1, ...(t.flags || {}) };
    CARD_MAP.set(k, CARDS[k]);
    if (!t.spell && t.fx) FX.set(k, t.fx);
  }
  return k;
}
const flagsOf = (x, k) => ({ fixed: x.fixed ? 1 : 0, ranged: x.ranged || SHAPES[k][2], guard: x.guard ? 1 : 0, armor: x.armor ? 1 : 0, brace: x.brace ? 1 : 0, tough: x.tough ? 1 : 0,
  barge: x.barge ? 1 : 0, theft: x.theft ? 1 : 0, block: x.block ? 1 : 0 });   // group EH: barge, theft, block
// a keyword's test: the plain deck plus its test cards ("add"), and on the units of its costs ("costs", 2 to 6 if not
// given) what both decks' units carry ("also": effects and flags); the keyword deck's units carry the keyword too, pay
// its budget in stats, and are placed by its rule ("place")
// stat points a unit of cost c gives up for a budget (in supply) on a cost-4 unit: cheap units pay less, big ones more
const pointsFor = (budget, c) => budget * 2 * c / 4;
// a keyword's test: the plain deck plus its test cards ("add"), and on the units of its costs ("costs", 2 to 6 if not
// given) what both decks' units carry ("also"); the keyword deck's units carry the keyword too, give up pointsFor() in
// stats (copies split between the two nearest whole numbers), and are placed by its rule ("place"). Both decks hold
// the same cards: only the keyword and its price differ.
function keywordDecks(x) {
  const t = x.test || {}, costs = t.costs || [2, 3, 4, 5, 6], also = t.also || [];
  const alsoFx = acts(also), alsoFl = flags(also), tag = JSON.stringify(t).length + '_' + x.name;
  const d0 = deck('plain ' + x.name, (k, c) => costs.includes(c) ? plain(k, c, '_also' + tag, 0, alsoFx.length ? alsoFx : null, flagsOf(alsoFl, k)) : plain(k, c));
  const kwfx = [...alsoFx, ...x.fx.map(e => ({ ...e, kw: 1 }))], list = [];
  for (const [kind, cs, n] of PARTS) for (const c of cs) {
    if (!costs.includes(c)) { list.push([plain(kind, c), n]); continue; }
    const pts = pointsFor(x.budget, c), lo = Math.floor(pts), high = Math.round(n * (pts - lo));
    for (const [m, copies] of [[lo, n - high], [lo + 1, high]]) if (copies > 0)
      list.push([plain(kind, c, '_' + tag + '_' + m, m, kwfx, { ...flagsOf({ ...alsoFl, ...x }, kind), kwcard: 1, kwt: m, place: t.place }), copies]);
  }
  const d1 = 'with ' + x.name + x.budget;
  DECKS[d1] = { name: d1, fac: 'test', list };
  for (const d of [d0, d1]) for (const [key, n] of t.add || []) DECKS[d].list.push([testCard(key), n]);
  return [d0, d1];
}
function runOne(mode, x, games, depth, part) {
  seed = 12345 + 7919 * part;
  let d0, d1;
  if (mode === 'keyword') [d0, d1] = keywordDecks(x);
  else {
    d0 = deck('plain ' + x.name, (k, c) => plain(k, c));
    const k = 'card_' + x.name;
    CARDS[k] = { name: x.name, fac: 'test', sup: x.cost, cost: x.cost, str: x.str, def: x.def, size: x.size, ranged: x.ranged ? 1 : 0, fixed: x.fixed ? 1 : 0, guard: x.guard ? 1 : 0, armor: x.armor ? 1 : 0, brace: x.brace ? 1 : 0 };
    CARD_MAP.set(k, CARDS[k]); FX.set(k, x.fx || []);
    d1 = deck('with ' + x.name, (kind, c) => plain(kind, c));
    const kind = { 1: x.ranged ? 'r' : 'm', 2: 'l2', 3: 'l3', 4: 'q' }[x.size], swap = plain(kind, x.cost);
    const list = DECKS[d1].list.map(e => e.slice()), i = list.findIndex(e => e[0] === swap);
    if (i >= 0) list[i][1] = Math.max(0, list[i][1] - 3);
    list.push([k, 3]);
    DECKS[d1].list = list.filter(e => e[1] > 0);
  }
  return play(d0, d1, games, depth);
}
// Playing a keyword: blocks of BLOCK games are played PAR at a time (runBlock(x, part) -> counts, each block its own
// seed) until GAMES. A try stops early once it is sure to be outside 40% to 60% (the win rate two standard errors away
// from that range). The price is found by halving between the budgets left (0.5 apart, 0.5 to 4; 0 never passes).
const BLOCK = 20, GAMES = 200;
async function playTry(x, runBlock, par) {
  const r = { first: 0, second: 0, draws: 0, fires: 0, games: 0 };
  for (let b = 0; r.games < GAMES; b += par) {
    const got = await Promise.all(Array.from({ length: par }, (_, i) => runBlock(x, b + i)));
    for (const a of got) { for (const f of ['first', 'second', 'draws', 'fires']) r[f] += a[f]; r.games += BLOCK; }
    const p = (r.second + r.draws / 2) / r.games, se = Math.sqrt(Math.max(p * (1 - p), 0.01) / r.games);
    if (r.games >= 40 && (p + 2 * se < 0.4 || p - 2 * se > 0.6)) break;
  }
  return r;
}
async function priceKeyword(x, runBlock, par, onResult) {
  const one = async b => { const y = { ...x, budget: b }, r = await playTry(y, runBlock, par); const v = verdict(`${x.name} at budget ${b}`, r); onResult && onResult(y, r, v); return v; };
  let v = await one(x.budget);
  if (v === 'PASS') return x.budget;
  let lo = v === 'TOO STRONG' ? x.budget + 0.5 : 0.5, hi = v === 'TOO STRONG' ? 4 : x.budget - 0.5, weakAt = v === 'TOO WEAK' ? x.budget : null, strongAt = v === 'TOO STRONG' ? x.budget : null;
  while (lo <= hi) {
    const b = Math.round(lo + hi) / 2;
    v = await one(b);
    if (v === 'PASS') return b;
    if (v === 'TOO STRONG') { strongAt = b; lo = b + 0.5; } else { weakAt = b; hi = b - 0.5; }
  }
  LOG(`${x.name}: no budget passes` + (weakAt === 0.5 ? ' (too weak at 0.5: worth less than one stat point on a cost-4 unit)' : ` (too strong at ${strongAt}, too weak at ${weakAt})`));
  return null;
}

return { runOne, playTry, priceKeyword, verdict, budgetOf, flags, acts, play, deck, plain, BLOCK, GAMES };
}
if (typeof module !== 'undefined') module.exports = { makeKwCore };
