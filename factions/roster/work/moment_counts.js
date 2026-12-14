#!/usr/bin/env node
/* Step 8.3, the baseline: how often each moment of the game happens in real play, in four sets played apart:
     plain   plain units of today's game: every cost 1-10, every shape (1 cell, line of 2, line of 3, 2x2) and Ranged,
             no text; stats are the budget of summary/09 (defence gets the odd point); four decks with different curves
     three   Tagma, Ashfang Horde and Exanimati, their 9 premade decks, on the game as it was on 3 November (0e626ac^)
     five    Siegeworks, Arcanists, Wanderers, Echoes, Monoliths, their 10 premade decks, on the game of 4 November (52399da^)
     seven   Horologers, Sunfeeders, Impi, Hospice Knights, Star Priests, Rootkin, The Long Guns, their 14 premade
             decks, on the game of 4 November (52399da^)
   Each set plays every pair of its decks (a deck against itself too) GAMES times; both sides are that version's own
   Benchmark at DEPTH. Every action is compared with the state before it, so the counts mean the same in every version.
     node factions/roster/work/moment_counts.js <set> [games per pair] [depth]   -> factions/roster/work/moments/<set>.tsv
     node factions/roster/work/moment_counts.js report                            -> factions/roster/work/moments/report.md */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm'), { execSync } = require('child_process');
const ROOT = path.join(__dirname, '..', '..', '..'), OUT = path.join(__dirname, 'moments');
const SETS = {
  plain: { commit: null, decks: 'plain', what: 'plain units of every cost and shape, today\'s game' },
  three: { commit: '0e626ac^', decks: /^p-[thx]/, what: 'Tagma, Ashfang Horde, Exanimati (game of 3 November)' },
  five: { commit: '52399da^', decks: /^p-[grwem]\d/, what: 'Siegeworks, Arcanists, Wanderers, Echoes, Monoliths (game of 4 November)' },
  seven: { commit: '52399da^', decks: /^p-[cdabsol]\d/, what: 'Horologers, Sunfeeders, Impi, Hospice Knights, Star Priests, Rootkin, The Long Guns (game of 4 November)' },
};
const ROUNDS = 8;

function engineOf(commit) {
  const read = n => commit ? execSync(`git show ${commit}:src/game/${n}`, { cwd: ROOT, maxBuffer: 1 << 26 }).toString()
    : fs.readFileSync(path.join(ROOT, 'src', 'game', n), 'utf8');
  const code = read('parts.txt').split('\n').map(s => s.trim()).filter(n => /^js\/(00-intro|cards\/|rules\/|ai\/)/.test(n)).map(read).join('');
  return commit ? todaysStart(code) : code;
}
/** An old version plays with today's start: today's carry-over, starting hand and draws per round. */
function todaysStart(code) {
  const now = fs.readFileSync(path.join(ROOT, 'src', 'game', 'js', 'rules', '00-header.js'), 'utf8');
  for (const k of ['START_CARRY', 'START_HAND', 'DRAW_PER_ROUND']) code = code.replace(new RegExp(k + ' = \\d+'), now.match(new RegExp(k + ' = \\d+'))[0]);
  return code;
}

const harness = `
;globalThis.__run = function (which, games, depth, ROUNDS) {
  let seed = 12345;
  Math.random = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  let decks;
  if (which === 'plain') {
    const B = [3, 5, 7, 8, 10, 12, 14, 16, 18, 20];
    const make = (kind, c) => {
      const [size, minus, ranged] = { m: [1, 0, 0], r: [1, 3, 1], l2: [2, 1, 0], q: [4, 3, 0], l3: [3, 2, 0] }[kind];
      const t = B[c - 1] - minus, k = 'plain_' + kind + c;
      CARDS[k] = { name: k, fac: 'plain', sup: c, cost: c, str: Math.floor(t / 2), def: Math.ceil(t / 2), size, ranged };
      CARD_MAP.set(k, CARDS[k]);
      return k;
    };
    const range = (a, b) => Array.from({ length: b - a + 1 }, (_, i) => a + i);
    const deck = (name, parts) => {
      const list = [];
      for (const [kind, costs, n] of parts) for (const c of costs) list.push([make(kind, c), n]);
      DECKS[name] = { name, fac: 'plain', list };
      return name;
    };
    decks = [
      deck('plain small', [['m', range(1, 4), 3], ['r', range(2, 4), 3], ['l2', range(2, 4), 3], ['m', range(5, 6), 3], ['q', [4], 2]]),
      deck('plain middle', [['m', range(1, 2), 3], ['m', range(3, 6), 2], ['r', range(3, 6), 2], ['l2', range(3, 6), 2], ['q', range(4, 6), 2], ['l3', range(5, 6), 1]]),
      deck('plain big', [['m', range(1, 2), 3], ['m', range(3, 4), 2], ['r', range(4, 8), 1], ['l2', range(4, 8), 1], ['q', range(5, 10), 1], ['m', range(5, 10), 1], ['l3', range(6, 8), 1]]),
      deck('plain mixed', [['m', range(1, 10), 1], ['r', range(2, 10), 1], ['l2', range(2, 10), 1], ['q', range(4, 10), 1], ['l3', range(5, 7), 1]]),
    ];
  } else {
    const rx = new RegExp(which);
    decks = PREMADE.filter(d => rx.test(d.id)).map(d => { DECKS['m_' + d.id] = { name: d.name, fac: CARDS[Object.keys(d.cards)[0]].fac, list: Object.entries(d.cards) }; return 'm_' + d.id; });
  }
  const C = {}, R = {}, reached = new Array(ROUNDS + 2).fill(0), G = { failed: 0, games: 0, rounds: 0, wins: 0, noWinner: 0, bothLose: 0, cap: 0, actions: 0, picks: 0 };
  // a game's counts are kept apart and added only when it ends without an error (an old version can fail on a card)
  let gC, gR;
  const add = (m, r, n = 1) => { if (!n) return; gC[m] = gC[m] || {}; gC[m][r] = (gC[m][r] || 0) + n; };
  const state = (name, r, v) => { gR[name] = gR[name] || {}; const x = gR[name][r] = gR[name][r] || [0, 0]; x[0] += v; x[1]++; };
  const bag = arr => { const m = new Map(); for (const k of arr) m.set(k, (m.get(k) || 0) + 1); return m; };
  const look = s => ({
    units: new Map(s.units.map(u => [u.id, { owner: u.owner, lane: u.lane, r: u.r, c: u.c, o: u.o, dmg: u.dmg || 0, str: strengthOf(u), maxd: defenceOf(u) + (u.dmg || 0), card: u.card }])),
    hand: s.players.map(P => P.hand.slice()), disc: s.players.map(P => P.discard.slice()), draw: s.players.map(P => P.draw.length),
    pool: s.pool.map(x => x.slice()), owner: s.owner.slice(), round: s.round,
  });
  const pairs = [];
  for (let i = 0; i < decks.length; i++) for (let j = i; j < decks.length; j++) pairs.push([decks[i], decks[j]]);
  const cfg = { ...BENCH_VALUES, depth };
  for (let g = 0; g < games; g++) for (const [d0, d1] of pairs) {
    const s = newGame(d0, d1);
    s.noFx = true;
    for (const p of [0, 1]) aiMulligan(s, p);
    if (typeof endRedraws === 'function') endRedraws(s);
    else { s.redrawDone = true; for (const p of [s.starter, 1 - s.starter]) drawCards(s, p, DRAW_PER_ROUND); }   // an old version: round 1's draw
    gC = {}; gR = {};
    let i = 0, acts = 0, picks = 0;
    try { for (; i < 4000 && s.winner === null && s.round <= 30; i++) {
      const a = chooseIfelseAction(s, cfg), me = s.cur, r = Math.min(s.round, ROUNDS), b = look(s);
      if (a.t === 'pass' && s.passed !== null) {   // this pass ends the round: what the board holds at round end
        state('units on the board, each player', r, s.units.length / 2);
        state('front cells filled, each player (of 9; a cancelled dot counts)', r, [0, 1].reduce((n, p) => n + LANES.reduce((m, l) => m + dotState(s, l).filter(d => d === p || d === 'x').length, 0), 0) / 2);
        state('lanes with a unit, each player (of 3)', r, [0, 1].reduce((n, p) => n + LANES.filter(l => s.units.some(u => u.owner === p && u.lane === l)).length, 0) / 2);
        state('supply a lane gave at round start, each lane', r, [0, 1].reduce((n, p) => n + s.poolStart[p].reduce((x, y) => x + y, 0), 0) / 6);
        state('supply left unspent at round end, each player', r, [0, 1].reduce((n, p) => n + s.pool[p].reduce((x, y) => x + y, 0), 0) / 2);
        state('cards in hand at round end, each player', r, (s.players[0].hand.length + s.players[1].hand.length) / 2);
        state('cards left in the deck, each player', r, (s.players[0].draw.length + s.players[1].draw.length) / 2);
        state('bases held at round end (of 3, both players)', r, s.owner.filter(o => o !== null).length);
      }
      applyAction(s, a);
      const n = look(s), end = n.round !== b.round || s.winner !== null, at = end ? ' (at round end and the next round start)' : '';
      const mine = o => (o === me ? 'mine' : 'the enemy\\'s');
      if (/^(pick|gpick|kpick|place|done)$/.test(a.t)) picks++; else acts++;
      add({ deploy: 'a unit is placed from hand', move: 'a unit moves (its own move action)', attack: 'a unit attacks', tactic: 'a spell is cast',
            throw: 'a unit throws another unit', fmove: 'a unit is moved by a card (a chosen move)', pass: 'a player passes' }[a.t] || 'a choice inside a card (pick, place, done)', r);
      if (end && s.winner === null) add('a round ends', r);
      const placed = a.t === 'deploy' ? [...n.units.keys()].filter(id => !b.units.has(id))[0] : null;
      for (const [id, u] of n.units) if (!b.units.has(id) && id !== placed) add('a unit is put into play by a card, ' + mine(u.owner) + at, r);
      let dead = 0; const ret = [0, 0];
      const handBack = [0, 1].map(p => { const gain = bag(n.hand[p]), had = bag(b.hand[p]); return k => (gain.get(k) || 0) > (had.get(k) || 0); });
      const discNew = [0, 1].map(p => { const gain = bag(n.disc[p]), had = bag(b.disc[p]); return k => (gain.get(k) || 0) > (had.get(k) || 0); });
      for (const [id, u] of b.units) {
        if (n.units.has(id)) continue;
        if (handBack[u.owner](u.card)) ret[u.owner]++, add('a unit returns to hand, ' + mine(u.owner) + at, r);
        else if (discNew[u.owner](u.card)) { dead++; add('a unit dies, ' + mine(u.owner) + at, r); }
        else add('a unit leaves the board another way (banished, changed, tokens), ' + mine(u.owner) + at, r);
      }
      if (dead) add('units that die in one action, when any die', r, dead), add('actions in which a unit dies', r);
      if (dead >= 2) add('2 or more units die in one action' + at, r);
      if (dead >= 3) add('3 or more units die in one action' + at, r);
      for (const [id, u] of n.units) {
        const o = b.units.get(id);
        if (!o) continue;
        if (u.dmg > o.dmg) add('a unit is hit and survives, ' + mine(u.owner) + at, r);
        if (u.dmg < o.dmg) add('a unit is healed or gets lost defence back, ' + mine(u.owner) + at, r);
        if (u.str > o.str) add('a unit gains strength, ' + mine(u.owner) + at, r);
        if (u.str < o.str) add('a unit loses strength, ' + mine(u.owner) + at, r);
        if (u.maxd > o.maxd) add('a unit gains defence, ' + mine(u.owner) + at, r);
        if (u.maxd < o.maxd) add('a unit loses defence (not damage), ' + mine(u.owner) + at, r);
        if (u.owner !== o.owner) add('a unit changes side' + at, r);
        if (u.lane !== o.lane) add('a unit changes lane, ' + mine(o.owner) + at, r);
        if ((u.r !== o.r || u.c !== o.c || u.o !== o.o) && !(a.t === 'move' && a.id === id)) add('a unit is moved by a card or an effect, ' + mine(o.owner) + at, r);
      }
      for (const p of [0, 1]) {
        const drawn = b.draw[p] - n.draw[p] - (end && s.winner === null ? Math.min(DRAW_PER_ROUND, HAND_LIMIT - b.hand[p].length) : 0);
        if (drawn > 0) add('a card is drawn by a card, ' + mine(p) + at, r, drawn);
        const gained = n.hand[p].length - b.hand[p].length - (b.draw[p] - n.draw[p]) + (p === me && /deploy|tactic/.test(a.t) ? 1 : 0);
        const returned = ret[p];
        if (gained - returned > 0) add('a card is made and put in hand, ' + mine(p) + at, r, gained - returned);
        if (gained - returned < 0) add('a card leaves the hand without being played (discarded), ' + mine(p) + at, r, returned - gained);
        if (n.disc[p].length < b.disc[p].length) add('a card leaves the discard pile, ' + mine(p) + at, r, b.disc[p].length - n.disc[p].length);
        if (!end) for (const l of LANES) if (n.pool[p][l] > b.pool[p][l]) add('a lane gains supply from a card, ' + mine(p), r, n.pool[p][l] - b.pool[p][l]);
      }
      b.owner.forEach((o, l) => { if (o !== n.owner[l]) add('a base changes owner' + at, r); });
    } } catch (e) { G.failed++; continue; }
    G.games++; G.actions += acts; G.picks += picks;
    for (const m in gC) for (const r in gC[m]) { C[m] = C[m] || {}; C[m][r] = (C[m][r] || 0) + gC[m][r]; }
    for (const m in gR) for (const r in gR[m]) { R[m] = R[m] || {}; const x = R[m][r] = R[m][r] || [0, 0]; x[0] += gR[m][r][0]; x[1] += gR[m][r][1]; }
    if (i >= 4000 || s.round > 30) G.cap++;
    if (s.winner === 0 || s.winner === 1) G.wins++; else if (s.winner === 'lost') G.bothLose++; else G.noWinner++;
    G.rounds += Math.min(s.round, 30);
    for (let x = 1; x <= Math.min(s.round, ROUNDS); x++) reached[x]++;
    reached[ROUNDS] += Math.max(0, Math.min(s.round, 30) - ROUNDS);   // the last column counts every round from ROUNDS on
  }
  return { C, R, G, reached, decks: decks.map(d => DECKS[d].name), pairs: pairs.length };
};`;

function run(set, games, depth) {
  const S = SETS[set], ctx = { console, performance: { now: () => 0 }, structuredClone };
  vm.createContext(ctx);
  vm.runInContext(engineOf(S.commit) + harness, ctx, { filename: set + '.js' });
  const t = Date.now(), { C, R, G, reached, decks, pairs } = ctx.__run(S.decks === 'plain' ? 'plain' : S.decks.source, games, depth, ROUNDS);
  const head = ['moment', 'per game', 'per round', ...Array.from({ length: ROUNDS }, (_, i) => 'r' + (i + 1) + (i + 1 === ROUNDS ? '+' : ''))];
  const L = [`# set\t${set}\t${S.what}`, `# decks\t${decks.join(', ')}`,
    `# games\t${G.games} (${pairs} deck pairs x ${games}; ${G.failed} stopped by an error of that version and left out), Benchmark depth ${depth}, ${((Date.now() - t) / 1000).toFixed(0)} s`,
    `# ends\t${G.wins} won, ${G.bothLose} both lose, ${G.noWinner} no winner, ${G.cap} stopped at round 30 or 4000 actions; rounds per game ${(G.rounds / G.games).toFixed(1)}; actions per game ${(G.actions / G.games).toFixed(1)}, choices inside cards per game ${(G.picks / G.games).toFixed(1)}`,
    `# games reaching round 1 to ${ROUNDS - 1}, then rounds played from ${ROUNDS} on\t${reached.slice(1, ROUNDS + 1).join(' ')}`,
    `# per game and per round: both players together; r1-r${ROUNDS - 1}: per game that reached that round; r${ROUNDS}+: per round played from round ${ROUNDS} on`,
    head.join('\t')];
  for (const m of Object.keys(C).sort()) {
    const tot = Object.values(C[m]).reduce((a, b) => a + b, 0);
    L.push([m, (tot / G.games).toFixed(2), (tot / G.rounds).toFixed(2), ...Array.from({ length: ROUNDS }, (_, i) => ((C[m][i + 1] || 0) / (reached[i + 1] || 1)).toFixed(2))].join('\t'));
  }
  L.push('# the board at round end (an average over the games that reached that round)', ['state', '', '', ...head.slice(3)].join('\t'));
  for (const m of Object.keys(R)) L.push([m, '', '', ...Array.from({ length: ROUNDS }, (_, i) => { const x = R[m][i + 1]; return x ? (x[0] / x[1]).toFixed(1) : ''; })].join('\t'));
  fs.mkdirSync(OUT, { recursive: true });
  fs.writeFileSync(path.join(OUT, set + '.tsv'), L.join('\n') + '\n');
  console.log(set, G.games, 'games', ((Date.now() - t) / 1000).toFixed(0) + ' s');
}

function report() {
  const rows = {}, info = {};
  for (const set of Object.keys(SETS)) {
    const f = path.join(OUT, set + '.tsv');
    if (!fs.existsSync(f)) continue;
    const L = fs.readFileSync(f, 'utf8').trim().split('\n');
    info[set] = L.filter(l => l.startsWith('# ') && l.includes('\t')).map(l => l.slice(2).replace('\t', ': ').replace('\t', ' — '));
    let part = 'moment';
    for (const l of L) {
      if (l.startsWith('# the board')) part = 'state';
      if (l.startsWith('#') || l.startsWith('moment\t') || l.startsWith('state\t')) continue;
      const c = l.split('\t');
      ((rows[part] = rows[part] || {})[c[0]] = rows[part][c[0]] || {})[set] = part === 'moment' ? c[1] : c.slice(3).join(' / ');
    }
  }
  const sets = Object.keys(info);
  const out = ['# How often each moment happens in play: the four sets',
    'Made by `node factions/roster/work/moment_counts.js report` from the four files in this folder. For the chat that makes the',
    'keywords (step 8.3): a keyword is made only at a moment that happens often in these games, or that the faction\'s own',
    'cards make happen often. Each set\'s file has the same counts per round (r1 to r8+).', ''];
  for (const s of sets) out.push(`## ${s}`, ...info[s].map(x => '- ' + x), '');
  out.push('## Each moment, per game (both players together)', '', '| moment | ' + sets.join(' | ') + ' |', '|---|' + sets.map(() => '---|').join(''));
  for (const m of Object.keys(rows.moment).sort()) out.push(`| ${m} | ` + sets.map(s => rows.moment[m][s] || '0').join(' | ') + ' |');
  out.push('', '## The board at round end, rounds 1 to 8+', '', '| state | ' + sets.join(' | ') + ' |', '|---|' + sets.map(() => '---|').join(''));
  for (const m of Object.keys(rows.state || {})) out.push(`| ${m} | ` + sets.map(s => rows.state[m][s] || '').join(' | ') + ' |');
  fs.writeFileSync(path.join(OUT, 'report.md'), out.join('\n') + '\n');
}

const [set, games, depth] = process.argv.slice(2);
if (set === 'report') report();
else if (SETS[set]) run(set, +(games || 3), +(depth || 3));
else console.log('sets: ' + Object.keys(SETS).join(', ') + ', report');
