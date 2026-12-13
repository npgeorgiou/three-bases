#!/usr/bin/env node
/* Steps 8.3 and 8.6: real games that test a keyword or a test card. Loads today's game rules (src/game: cards, rules,
   computer player), adds a hook at each moment, and runs effects written as data (MENU below), so a keyword or a card
   is one line in a JSON file, with no game code.
     node factions/roster/work/kwtest.js keyword [names] [--games N] [--price]  each keyword in ../keywords.tsv (its
         "fx" column, its budget from its value line), or only the names given: a plain deck
         against the same deck where every unit of cost 2 or more has the keyword and gives up its budget in stats
         (budget in supply x 2 stat points, summary/09); prints the keyword deck's win rate
     --price: for a keyword that does not pass, finds by halving a budget (0.5 to 4, 0.5 apart) that passes.
     The keyword's test (keywords_make.py TEST, the "test" column): its test cards in both decks ("add", from
     kwtest_cards.json: old factions' cards copied as data and Claude's), what both decks' units of its costs carry
     ("also"; {"tough": 1} puts a third of a unit's stat points in strength, the rest in defence), which costs carry it ("costs") and where its units are placed ("place": front, behind_ally). The player
     counts a keyword as worth the stats its unit paid. Each result prints how often the keyword went off per game.
     node factions/roster/work/kwtest.js card <letter> [names] [--games N]     each card in keyword_cards.tsv of that
         faction (its "stats" and "fx", plus its keyword's fx): a plain deck with
         3 copies of the card against the same deck with 3 plain units of the card's cost and shape in their place
     node factions/roster/work/kwtest.js time [games] [depth]                  plain against plain: seconds per game
     node factions/roster/work/kwtest.js samples                               the tool's own test: a keyword that does
         nothing passes, one too strong and one too weak on purpose are caught (kwtest_samples.json)
   Games run on two processes at once. Defaults: 200 games for a keyword, 100 for a card, depth 1 (0.3 s a game).
   A result passes when the win rate is 40% to 60% (PASS); outside it says too strong or too weak. Both decks play
   both sides (who starts alternates). The player is the game's computer player (Benchmark search) at DEPTH, the same
   on both sides; it plays an effect out where its search reaches it, so a keyword that pays later is played less well.
   A keyword's fx (keywords_make.py): [{"when": "round_end", "do": "stat", "stat": "def", "n": 1, "to": "me"}], plus
   {"fixed": 1}, {"ranged": 1}, {"guard": 1} (enemies that can reach me must attack me) or {"armor": 1} (each hit on
   me deals 1 less damage) as a flag. A card's stats are "strength|defence" from the
   budget (summary/09); its fx are its own text's effects, its keyword's are added.
   MENU (each effect: when, do, to, n; optional "if"):
     when: placed, dies (me), ally_dies (an ally in my lane), hit (I'm hit and survive), struck (I hit an enemy and it
           survives), kills (I kill), attacks (I attack),
           moves (I move to another cell), returned (I go back to hand),
           drawn (a card of mine makes me draw), spell_target (my spell targets me), base_mine (my lane's base becomes mine), base_lost (becomes the enemy's),
           pass (I pass), carry (my carry-over gains), round_end
     do:   stat (+n to "stat": str or def), damage (n, or "str" for my strength), heal (n, or "all"), supply (my lane +n,
           up to 12), carry (+n, up to 5), draw (n), token (a 1|1 of my shape, no supply, where I was), back (to hand),
           refresh (move and attack again), reattack (attack again), free (my attack costs nothing until I attack, this
           round), copy (a copy of my card with no keywords to my hand), eat (the target dies, I gain its strength);
           token with "each": 1 puts a 1|1 in each of my cells
     to:   me, facing (the enemy facing me), reach (each enemy I can reach), adjacent (each ally adjacent to me),
           beside (each ally beside me in my row), lane (each ally in my lane), owner (me as a player: supply, carry, draw),
           target (the enemy I hit or killed), behind (the ally behind me), behind_target (the enemy behind the one I killed)
     n:    a number, "str" (my strength), "def" (my defence), "beside" (allies beside me in my row), "excess" (the rest
           of the hit that killed), or "deaths" (allies of mine that died in my lane this round)
     if:   attacked (I attacked this round), front (I'm in my front row)
   Effects the menu lacks (a spell aimed at a unit, a card in hand changing) cannot be tested here: say so, never fake it. */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const ROOT = path.join(__dirname, '..', '..', '..');
const read = n => fs.readFileSync(path.join(ROOT, 'src', 'game', n), 'utf8');
let src = read('parts.txt').split('\n').map(s => s.trim()).filter(n => /^js\/(00-intro|cards\/|rules\/|ai\/)/.test(n)).map(read).join('\n');
// each hook is a small text change to the loaded rules; a change that no longer applies stops the tool
const PATCH = [
  ['const printedStr = u => cardOf(u).str;', 'const printedStr = u => Math.max(0, cardOf(u).str + (u.bs || 0));'],
  ['const printedDef = u => cardOf(u).def;', 'const printedDef = u => cardOf(u).def + (u.bd || 0);'],
  ["  log(s, `${unitName(u)} (${deckName(s, u.owner)}) dies${why ? ' — ' + why : ''}.`);", "  log(s, `${unitName(u)} (${deckName(s, u.owner)}) dies${why ? ' — ' + why : ''}.`);\n  __on(s, 'dies', u);"],
  ["  if (dies) { kill(s, target, 'hit by ' + source, { silent: true }); return { killed: true, t: target }; }",
   "  if (dies) { kill(s, target, 'hit by ' + source, { silent: true }); __on(s, 'kills', byId(s, sourceId), target, str - def); return { killed: true, t: target }; }"],
  ['  const def = defenceOf(target), dies = str >= def;', '  if (cardOf(target).armor) { str -= 1; if (cardOf(target).kwcard) s.fires = (s.fires || 0) + 1; if (str <= 0) return null; }\n  const def = defenceOf(target), dies = str >= def;'],
  ['    const card = CARDS[k];\n', '    const card = CARDS[k];\n    if (card.spell) { __spellActs(s, p, k, hi, out); return; }\n'],
  ['if (fits(s, p, lane, card.size, r, c, o)) out.push(', 'if (fits(s, p, lane, card.size, r, c, o) && __placeOk(s, p, card, lane, r, c, o)) out.push('],
  ["  if (a.t === 'deploy') return CARDS[hand[a.hi]].cost;", "  if (a.t === 'deploy' || a.t === 'spell') return CARDS[hand[a.hi]].cost;"],
  ["  if (a.t === 'pass' || a.t === 'deploy') return false;", "  if (a.t === 'pass' || a.t === 'deploy' || a.t === 'spell') return false;"],
  ['const attackCost = u => unitSupply(u);', 'const attackCost = u => (u.freeAtk ? 0 : unitSupply(u));'],
  ['  return reaches(a, t);\n}', '  if (!reaches(a, t)) return false;\n  return !(!cardOf(t).guard && s.units.some(g => g.owner === t.owner && g.lane === t.lane && cardOf(g).guard && reaches(a, g)));\n}'],
  ["  target.dmg = (target.dmg || 0) + str;", "  target.dmg = (target.dmg || 0) + str;\n  __on(s, 'hit', target, sourceId);"],
  ["    s.units.push(u);", "    s.units.push(u);\n    __on(s, 'placed', u);"],
  ["    strike(s, u, t, unitName(u));", "    strike(s, u, t, unitName(u));\n    __on(s, 'attacks', byId(s, u.id));"],
  ["    Object.assign(u, { r: a.r, c: a.c, o, moved: true });", "    const moved = a.r !== u.r || a.c !== u.c;\n    Object.assign(u, { r: a.r, c: a.c, o, moved: true });\n    if (moved) __on(s, 'moves', u);"],
  ["    s.owner[lane] = o;", "    const was = s.owner[lane];\n    s.owner[lane] = o;\n    __on(s, 'base', lane, o, was);"],
  ["    log(s, deckName(s, p) + ' passes.');", "    log(s, deckName(s, p) + ' passes.');\n    __on(s, 'pass', p);"],
  ["  for (const [, n] of moved) P.reserve += n;", "  for (const [, n] of moved) P.reserve += n;\n  if (P.reserve > before) __on(s, 'carry', p);"],
  ["  log(s, `Both sides pass. Round ${s.round} ends.`);", "  log(s, `Both sides pass. Round ${s.round} ends.`);\n  __on(s, 'round_end');"],
  ["  for (const u of s.units) { u.moved = false; u.attacked = false; }", "  for (const u of s.units) { u.moved = false; u.attacked = false; u.freeAtk = false; }\n  s.deaths = [[0, 0, 0], [0, 0, 0]];"],
];
for (const [a, b] of PATCH) { if (!src.includes(a)) throw new Error('a hook no longer fits the game rules: ' + a.trim().slice(0, 70)); src = src.replace(a, b); }

const harness = `
;const FX = new Map();          // card key -> its effects
let FXDEPTH = 0;
const enemyOf = (s, u) => s.units.filter(t => t.owner !== u.owner && t.lane === u.lane);
const alliesOf = (s, u) => s.units.filter(t => t.owner === u.owner && t.lane === u.lane && t.id !== u.id);
const touches = (a, b) => cellsOf(a).some(([r, c]) => cellsOf(b).some(([R, C]) => Math.abs(r - R) <= 1 && Math.abs(c - C) <= 1));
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
function targets(s, u, to, x) {
  if (to === 'me') return [u];
  if (to === 'target') return x && x.t && byId(s, x.t.id) ? [x.t] : [];
  if (to === 'behind') return behindOf(s, u.owner, u.lane, cellsOf(u), u.id);
  if (to === 'behind_target') return x && x.cells ? behindOf(s, x.t.owner, x.t.lane, x.cells, x.t.id) : [];
  if (to === 'facing') return facingOf(s, u);
  if (to === 'reach') return enemyOf(s, u).filter(t => reaches(u, t));
  if (to === 'adjacent') return alliesOf(s, u).filter(t => touches(u, t));
  if (to === 'beside') return alliesOf(s, u).filter(t => cellsOf(t).some(([r, c]) => cellsOf(u).some(([R, C]) => r === R && Math.abs(c - C) === 1)));
  if (to === 'lane') return alliesOf(s, u);
  return [];
}
function amount(s, u, n, x) {
  if (n === 'str') return strengthOf(u);
  if (n === 'def') return defenceOf(u);
  if (n === 'beside') return targets(s, u, 'beside').length;
  if (n === 'excess') return x && x.n > 0 ? x.n : 0;
  if (n === 'deaths') return (s.deaths || [[0, 0, 0], [0, 0, 0]])[u.owner][u.lane];
  return n;
}
function runFx(s, u, e, x) {
  if (e.if === 'attacked' && !u.attacked) return;
  if (e.if === 'front' && !cellsOf(u).some(([r]) => r === myFront(u.owner))) return;
  const n = amount(s, u, e.n, x), p = u.owner;
  if (e.do === 'free') { u.freeAtk = true; return; }
  if (e.do === 'copy') { const k = 'nokw_' + u.card; if (!CARDS[k]) { CARDS[k] = { ...cardOf(u), name: k }; CARD_MAP.set(k, CARDS[k]); } if (s.players[p].hand.length < HAND_LIMIT) s.players[p].hand.push(k); return; }
  if (e.do === 'supply') { s.pool[p][u.lane] = Math.min(LANE_SUPPLY_MAX, s.pool[p][u.lane] + n); return; }
  if (e.do === 'carry') { s.players[p].reserve = Math.min(MAX_CARRY, s.players[p].reserve + n); __on(s, 'carry', p); return; }
  if (e.do === 'draw') { drawCards(s, p, n); return; }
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
  for (const t of targets(s, u, e.to, x)) {
    if (!byId(s, t.id) && e.do !== 'token') continue;
    if (e.do === 'stat') { if (e.stat === 'str') t.bs = (t.bs || 0) + n; else t.bd = (t.bd || 0) + n; }
    else if (e.do === 'damage') hitUnit(s, n, t, 'effect', u.id);
    else if (e.do === 'heal') t.dmg = e.n === 'all' ? 0 : Math.max(0, (t.dmg || 0) - n);
    else if (e.do === 'back') { fire(s, t, 'returned'); s.units = s.units.filter(x => x.id !== t.id); s.players[t.owner].hand.push(t.card); }
    else if (e.do === 'refresh') { t.attacked = false; t.moved = false; }
    else if (e.do === 'reattack') t.attacked = false;
    else if (e.do === 'eat') { const g = strengthOf(t); kill(s, t, 'eaten'); u.bs = (u.bs || 0) + g; }
  }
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
      for (const u of alliesOf(s, a)) fire(s, u, 'ally_dies');
    } else if (ev === 'kills') { if (a && byId(s, a.id)) fire(s, a, 'kills', { t: b, n: c, cells: cellsOf(b) }); }
    else if (ev === 'hit') { if (byId(s, a.id)) fire(s, a, 'hit'); const src = b != null && byId(s, b); if (src && src.owner !== a.owner) fire(s, src, 'struck', { t: a }); }
    else if (ev === 'placed' || ev === 'attacks' || ev === 'moves') { if (a && byId(s, a.id)) { if (ev === 'attacks') a.freeAtk = false; fire(s, a, ev); } }
    else if (ev === 'base') { for (const u of s.units.filter(x => x.lane === a)) { if (u.owner === b) fire(s, u, 'base_mine'); else if (u.owner === c) fire(s, u, 'base_lost'); } }
    else if (ev === 'pass') { for (const u of s.units.filter(x => x.owner === a)) fire(s, u, 'pass'); }
    else if (ev === 'carry') { for (const u of s.units.filter(x => x.owner === a)) fire(s, u, 'carry'); }
    else if (ev === 'round_end') { for (const u of s.units.slice()) if (byId(s, u.id)) fire(s, u, 'round_end'); }
  } finally { FXDEPTH--; }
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
    if (e.do === 'draw') { drawCards(s, p, e.n); for (const u of s.units.filter(x => x.owner === p)) fire(s, u, 'drawn'); continue; }
    if (!t || !byId(s, t.id)) continue;
    if (e.do === 'damage') hitUnit(s, e.n, t, card.name);
    else if (e.do === 'stat') { if (e.stat === 'str') t.bs = (t.bs || 0) + e.n; else t.bd = (t.bd || 0) + e.n; }
    else if (e.do === 'heal') t.dmg = e.n === 'all' ? 0 : Math.max(0, (t.dmg || 0) - e.n);
    else if (e.do === 'kill') kill(s, t, card.name);
    else if (e.do === 'back') { fire(s, t, 'returned'); s.units = s.units.filter(x => x.id !== t.id); s.players[t.owner].hand.push(t.card); }
    else if (e.do === 'adjacent_stat') for (const u of alliesOf(s, t).filter(u => touches(u, t))) { u.bs = (u.bs || 0) + e.n; u.bd = (u.bd || 0) + e.n; }
  }
  if (t && t.owner === p && byId(s, t.id)) fire(s, t, 'spell_target');
};
// where a keyword's unit may be placed: "front" (a cell in my front row), "behind_ally" (an ally of mine behind me)
function __placeOk(s, p, card, lane, r, c, o) {
  if (!card.place) return true;
  const cells = cellsAt(card.size, r, c, o);
  if (card.place === 'front') return cells.some(([R]) => R === myFront(p));
  if (card.place === 'behind_ally') return behindOf(s, p, lane, cells, -1).length > 0;
  return true;
}
KW_RULES.push(['kwt', 'the tested keyword', KW_ALWAYS]);
globalThis.__api = { CARDS, CARD_MAP, DECKS, FX, newGame, aiMulligan, chooseIfelseAction, applyAction, BENCH_VALUES };
`;
const ctx = { console, Math: Object.create(Math) };
vm.createContext(ctx);
vm.runInContext(src + harness, ctx);
const { CARDS, CARD_MAP, DECKS, FX, newGame, aiMulligan, chooseIfelseAction, applyAction, BENCH_VALUES } = ctx.__api;

let seed = 12345;
ctx.Math.random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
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
  for (let g = 0; g < games; g++) {
    const [a, b] = g % 2 ? [d1, d0] : [d0, d1];
    const s = newGame(a, b);
    s.noFx = true;
    for (const p of [0, 1]) aiMulligan(s, p);
    s.redrawDone = true;
    for (let i = 0; i < 3000 && s.winner === null && s.round <= 30; i++) applyAction(s, chooseIfelseAction(s, cfg));
    if (s.winner === 0 || s.winner === 1) w[(s.winner === 0) === (g % 2 === 0) ? 0 : 1]++; else draws++;
    fires += s.fires || 0;
  }
  return { first: w[0], second: w[1], draws, fires };
}
function verdict(name, r) {
  const games = r.games, rate = (r.second + r.draws / 2) / games;
  const v = rate > 0.6 ? 'TOO STRONG' : rate < 0.4 ? 'TOO WEAK' : 'PASS';
  console.log(`${name}: wins ${(rate * 100).toFixed(0)}% of ${games} games (${r.second} won, ${r.first} lost, ${r.draws} neither), goes off ${(r.fires / games).toFixed(1)} times a game ${v}`);
  return v;
}
const TSV = f => { const [h, ...rows] = fs.readFileSync(path.join(__dirname, f), 'utf8').trim().split('\n').map(l => l.split('\t')); return rows.map(r => Object.fromEntries(h.map((k, i) => [k, r[i] || '']))); };
const budgetOf = v => +((v.match(/budget:\s*([\d.]+)/) || [])[1] || 0);
const flags = fx => Object.assign({}, ...fx.filter(e => !e.when));
const acts = fx => fx.filter(e => e.when);
function keywordsFrom(names) {
  return TSV('../keywords.tsv').filter(r => !names.length || names.includes(r.keyword)).map(r => {
    if (!r.fx) throw new Error(`${r.keyword}: no fx in keywords_make.py`);
    const fx = JSON.parse(r.fx);
    return { name: r.keyword, budget: budgetOf(r.value), fx: acts(fx), ...flags(fx), test: r.test ? JSON.parse(r.test) : {} };
  });
}
function cardsFrom(L, names) {
  const kwfx = Object.fromEntries(TSV('../keywords.tsv').map(r => [r.keyword, r.fx ? JSON.parse(r.fx) : []]));
  return TSV('keyword_cards.tsv').filter(r => r.faction === L && (!names.length || names.includes(r.name))).map(r => {
    if (!r.fx || !r.stats) throw new Error(`${r.name}: no stats or fx`);
    const fx = [...(kwfx[r.keyword] || []), ...JSON.parse(r.fx)], [str, def] = r.stats.split('|').map(Number);
    return { name: r.name, cost: +r.cost, size: { '1 cell': 1, 'line of 2': 2, 'line of 3': 3, '2x2': 4 }[r.size], str, def, fx: acts(fx), ...flags(fx) };
  });
}
// the cards that set keywords off (old factions' cards copied as data, and Claude's): kwtest_cards.json
const TESTCARDS = JSON.parse(fs.readFileSync(path.join(__dirname, 'kwtest_cards.json'), 'utf8'));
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
const flagsOf = (x, k) => ({ fixed: x.fixed ? 1 : 0, ranged: x.ranged || SHAPES[k][2], guard: x.guard ? 1 : 0, armor: x.armor ? 1 : 0, tough: x.tough ? 1 : 0 });
// a keyword's test: the plain deck plus its test cards ("add"), and on the units of its costs ("costs", 2 to 6 if not
// given) what both decks' units carry ("also": effects and flags); the keyword deck's units carry the keyword too, pay
// its budget in stats, and are placed by its rule ("place")
function keywordDecks(x) {
  const t = x.test || {}, costs = t.costs || [2, 3, 4, 5, 6], also = t.also || [], minus = Math.round(x.budget * 2);
  const alsoFx = acts(also), alsoFl = flags(also), tag = JSON.stringify(t).length + '_' + x.name;
  const d0 = deck('plain ' + x.name, (k, c) => costs.includes(c) ? plain(k, c, '_also' + tag, 0, alsoFx.length ? alsoFx : null, flagsOf(alsoFl, k)) : plain(k, c));
  const kwfx = [...alsoFx, ...x.fx.map(e => ({ ...e, kw: 1 }))];
  const d1 = deck('with ' + x.name + x.budget, (k, c) => costs.includes(c) ? plain(k, c, '_' + tag + x.budget, minus, kwfx, { ...flagsOf({ ...alsoFl, ...x }, k), kwcard: 1, kwt: minus, place: t.place }) : plain(k, c));
  for (const d of [d0, d1]) for (const [key, n] of t.add || []) DECKS[d].list.push([testCard(key), n]);
  return [d0, d1];
}
function runOne(mode, x, games, depth) {
  let d0, d1;
  if (mode === 'keyword') [d0, d1] = keywordDecks(x);
  else {
    d0 = deck('plain ' + x.name, (k, c) => plain(k, c));
    const k = 'card_' + x.name;
    CARDS[k] = { name: x.name, fac: 'test', sup: x.cost, cost: x.cost, str: x.str, def: x.def, size: x.size, ranged: x.ranged ? 1 : 0, fixed: x.fixed ? 1 : 0, guard: x.guard ? 1 : 0, armor: x.armor ? 1 : 0 };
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
// two processes, each half of a block of 40 games with its own seed; a child prints its counts as JSON. Blocks are played
// until GAMES, or stop early from 80 games on when the win rate is under 25% or over 75% (a plain result).
// Results are kept in kwtest_cache.json by everything that was tested, and played again only when that changes.
const CACHE_FILE = path.join(__dirname, 'kwtest_cache.json');
const cache = fs.existsSync(CACHE_FILE) ? JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8')) : {};
const BLOCK = 40;
async function both(mode, x, games, depth) {
  const key = require('crypto').createHash('md5').update(JSON.stringify([mode, x, games, depth, TESTCARDS, fs.readFileSync(__filename, 'utf8'), src])).digest('hex');
  if (cache[key]) return cache[key];
  const r = { first: 0, second: 0, draws: 0, fires: 0, games: 0 };
  for (let b = 0; r.games < games; b++) {
    const run = part => new Promise((ok, no) => require('child_process').execFile(process.execPath,
      [__filename, '__part', mode, JSON.stringify(x), String(BLOCK / 2), String(depth), String(2 * b + part)], { maxBuffer: 1 << 24 }, (e, out) => e ? no(e) : ok(JSON.parse(out))));
    for (const a of await Promise.all([run(0), run(1)])) { for (const f of ['first', 'second', 'draws', 'fires']) r[f] += a[f]; r.games += BLOCK / 2; }
    const rate = (r.second + r.draws / 2) / r.games;
    if (r.games >= 80 && (rate < 0.25 || rate > 0.75)) break;
  }
  cache[key] = r;
  fs.writeFileSync(CACHE_FILE, JSON.stringify(cache));
  return r;
}
const argv = process.argv.slice(2), mode = argv[0];
const opt = (k, d) => { const i = argv.indexOf(k); return i < 0 ? d : +argv[i + 1]; };
const words = argv.slice(1).filter((w, i, a) => !w.startsWith('--') && !(a[i - 1] || '').startsWith('--games') && !(a[i - 1] || '').startsWith('--depth'));
const t0 = Date.now();
if (mode === '__part') {
  const [, m, x, g, d, part] = argv;
  seed = 12345 + 7919 * +part;
  console.log(JSON.stringify(runOne(m, JSON.parse(x), +g, +d)));
} else if (mode === 'time') {
  const games = +argv[1] || 10, depth = +argv[2] || 1;
  const d = deck('plain', (k, c) => plain(k, c));
  const r = play(d, d, games, depth);
  console.log(`${games} games at depth ${depth}: ${((Date.now() - t0) / 1000 / games).toFixed(2)} s per game (${r.first}-${r.second}, ${r.draws} neither)`);
} else if (mode === 'keyword' || mode === 'card' || mode === 'samples') {
  (async () => {
    const depth = opt('--depth', 1), bad = [];
    const list = mode === 'samples' ? JSON.parse(fs.readFileSync(path.join(__dirname, 'kwtest_samples.json'), 'utf8'))
      : mode === 'keyword' ? keywordsFrom(words) : cardsFrom(words[0], words.slice(1));
    const m = mode === 'card' ? 'card' : 'keyword', games = opt('--games', m === 'card' ? 80 : 200);
    for (const x of list) {
      let v = verdict(x.name + (m === 'keyword' ? ` (budget ${x.budget})` : ''), await both(m, x, games, depth));
      if (v !== 'PASS' && m === 'keyword' && argv.includes('--price')) {
        // halving between the budgets left (0.5 apart, 0.5 to 4; a budget of 0 never passes)
        let lo = v === 'TOO STRONG' ? x.budget + 0.5 : 0.5, hi = v === 'TOO STRONG' ? 4 : x.budget - 0.5, weakAt = v === 'TOO WEAK' ? x.budget : null, strongAt = v === 'TOO STRONG' ? x.budget : null;
        while (lo <= hi && v !== 'PASS') {
          const b = Math.round((lo + hi)) / 2;
          v = verdict(`  ${x.name} at budget ${b}`, await both(m, { ...x, budget: b }, games, depth));
          if (v === 'TOO STRONG') { strongAt = b; lo = b + 0.5; } else if (v === 'TOO WEAK') { weakAt = b; hi = b - 0.5; }
          else console.log(`  ${x.name}: a budget of ${b} fits (value line: budget: ${b})`);
        }
        if (v !== 'PASS') console.log(`  ${x.name}: no budget passes` + (weakAt === 0.5 ? ' (too weak at 0.5: worth less than one stat point)' : ` (too strong at ${strongAt}, too weak at ${weakAt})`));
      }
      if (mode === 'samples') { if (v !== x.expect) bad.push(`${x.name} (expected ${x.expect})`); }
      else if (v !== 'PASS') bad.push(x.name);
    }
    console.log(`${((Date.now() - t0) / 1000).toFixed(0)} s; ${bad.length ? 'not passed: ' + bad.join(', ') : 'all PASS' + (argv.includes('--price') ? ' (at the budgets printed: write them in the value lines)' : '')}`);
    process.exit(bad.length ? 1 : 0);
  })();
} else console.log(fs.readFileSync(__filename, 'utf8').split('*/')[0]);
