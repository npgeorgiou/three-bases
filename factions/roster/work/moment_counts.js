#!/usr/bin/env node
/* Step 8.3, the baseline: how often each moment happens in games of plain units (no text, one cell, one card per cost
   from 1 to 10, 3 copies each; stats: the budget of summary/09 split in half). Both sides are the Benchmark at depth 2
   (Claude's choice, for speed). Prints each moment per game (both players together) and per round 1-6.
     node factions/roster/work/moment_counts.js [games] > factions/roster/work/moment_counts.tsv   (40 games: 2 minutes) */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const SRC = path.join(__dirname, '..', '..', '..', 'src', 'game');
const engine = fs.readFileSync(path.join(SRC, 'parts.txt'), 'utf8').split('\n').map(s => s.trim())
  .filter(n => /^js\/(00-intro|cards\/|rules\/|ai\/)/.test(n))
  .map(n => fs.readFileSync(path.join(SRC, n), 'utf8')).join('');

const harness = `
;globalThis.__run = function (games) {
  let seed = 12345;
  Math.random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  const BUDGET = [3, 5, 7, 8, 10, 12, 14, 16, 18, 20], list = [];
  BUDGET.forEach((b, i) => {
    const k = 'plain' + (i + 1);
    CARDS[k] = { name: k, fac: 'plain', sup: i + 1, cost: i + 1, str: Math.floor(b / 2), def: Math.ceil(b / 2), size: 1 };
    CARD_MAP.set(k, CARDS[k]);
    list.push([k, 3]);
  });
  DECKS.plain = { name: 'Plain', fac: 'plain', list };
  const count = {}, rounds = [];
  const add = (m, r, n = 1) => { (count[m] = count[m] || {})[r] = (count[m][r] || 0) + n; };
  for (let g = 0; g < games; g++) {
    const s = newGame('plain', 'plain');
    s.noFx = true;
    for (const p of [0, 1]) aiMulligan(s, p);
    s.redrawDone = true;
    for (let i = 0; i < 3000 && s.winner === null && s.round <= 30; i++) {
      const a = chooseIfelseAction(s, { ...BENCH_VALUES, depth: 2 });
      const r = s.round, before = new Map(s.units.map(u => [u.id, { dmg: u.dmg, owner: u.owner }])), owner = s.owner.slice();
      applyAction(s, a);
      const now = new Map(s.units.map(u => [u.id, u]));
      const dead = [...before.keys()].filter(id => !now.has(id)).length;
      if (a.t === 'deploy') add('a unit is placed', r);
      if (a.t === 'move') add('a unit moves', r);
      if (a.t === 'attack') add('a unit attacks', r);
      if (a.t === 'pass') add('a player passes', r);
      if (dead) { add('a unit dies', r, dead); add('a unit kills', r, dead); }
      if (dead >= 2) add('2 or more units die in one action', r);
      for (const [id, b] of before) if (now.has(id) && now.get(id).dmg > b.dmg) add('a unit is hit and survives', r);
      s.owner.forEach((o, l) => { if (o !== owner[l]) add('a base changes owner', r); });
      if (s.round !== r || s.winner !== null) {
        if (a.t === 'pass') { add('round ends', r); add('supply carried over at round end (both players)', r, s.players[0].reserve + s.players[1].reserve); }
      }
    }
    rounds.push(s.round);
  }
  return { count, rounds };
};`;

const ctx = { console, performance: { now: () => 0 }, structuredClone };
vm.createContext(ctx);
vm.runInContext(engine + harness, ctx, { filename: 'engine.js' });
const games = +(process.argv[2] || 100), { count, rounds } = ctx.__run(games);
const reached = r => rounds.filter(n => n >= r).length;
console.log(`games ${games}, rounds per game ${(rounds.reduce((a, b) => a + b, 0) / games).toFixed(1)}`);
console.log(['moment', 'per game', 'per round', 'r1', 'r2', 'r3', 'r4', 'r5', 'r6'].join('\t'));
const all = rounds.reduce((a, b) => a + b, 0);
for (const [m, by] of Object.entries(count)) {
  const n = Object.values(by).reduce((a, b) => a + b, 0);
  console.log([m, (n / games).toFixed(1), (n / all).toFixed(2), ...[1, 2, 3, 4, 5, 6].map(r => (reached(r) ? (by[r] || 0) / reached(r) : 0).toFixed(1))].join('\t'));
}
