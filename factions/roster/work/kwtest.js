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
     node factions/roster/work/kwtest.js hands [--draws N] [--games N]        plain against plain: cards in hand at
         round end by round, with N cards drawn each round
     node factions/roster/work/kwtest.js samples                               the tool's own test: a keyword that does
         nothing passes, one too strong and one too weak on purpose are caught (kwtest_samples.json)
   Games run in blocks of 20 on two processes at once (the page kwtest.html uses every core of the computer it runs on).
   Defaults: 200 games, depth 1 (0.5 s a game); a try stops early once it is sure to be outside 40% to 60%.
   A result passes when the win rate is 40% to 60% (PASS); outside it says too strong or too weak. Both decks play
   both sides (who starts alternates). The player is the game's computer player (Benchmark search) at DEPTH, the same
   on both sides; it plays an effect out where its search reaches it, so a keyword that pays later is played less well.
   A keyword's fx (keywords_make.py): [{"when": "round_end", "do": "stat", "stat": "def", "n": 1, "to": "me"}], plus
   {"fixed": 1}, {"ranged": 1}, {"guard": 1} (enemies that can reach me must attack me), {"armor": 1} (each hit on
   me deals 1 less damage) or {"brace": 1} (my strikes use my defence instead of my strength) as a flag. A card's stats are "strength|defence" from the
   budget (summary/09); its fx are its own text's effects, its keyword's are added.
   MENU (each effect: when, do, to, n; optional "if"):
     when: placed, ally_placed (an ally is placed in my lane), dies (me), ally_dies (an ally in my lane), hit (I'm hit
           and survive; "target" is the unit that hit me), struck (I hit an enemy and it survives), kills (I kill),
           attacks (I attack), healed (I'm healed of damage), cast (a spell of mine is cast in my lane),
           hand_round_end (at round end while my card is in hand: "stat" only, the card in hand grows),
           moves (I move to another cell), returned (I go back to hand),
           drawn (a card of mine makes me draw), spell_target (my spell targets me), base_mine (my lane's base becomes mine), base_lost (becomes the enemy's),
           pass (I pass), carry (my carry-over gains), round_end
           group IL: drawn_lane (a card of mine cast in my lane makes me draw)
     do:   stat (+n to "stat": str or def), damage (n, or "str" for my strength), heal (n, or "all"), supply (my lane +n,
           up to 12), carry (+n, up to 5), draw (n), token (a 1|1 of my shape, no supply, where I was), back (to hand),
           refresh (move and attack again), reattack (attack again), free (my attack costs nothing until I attack, this
           round), copy (a copy of my card with no keywords to my hand; with "to": "target", of the target's card), eat (the
           target dies, I gain its strength; "both": 1, its defence too), copy_behind (a copy of my card with no
           keywords put in the cell behind me, if it fits), push (the target moves one row back in its camp; if that cell is taken
           or outside the camp, it takes n damage), discard (my cheapest card in hand to the discard pile);
           token with "each": 1 puts a 1|1 in each of my cells
           group IL: banish (the target leaves the board without dying: no death effects), root (the target can't move or
           attack while I live), grow_hand (each unit card in my hand of cost "min" or more gains n to "stat"), grow_top (the
           top card of my deck, if it is a unit card, gains n to "stat")
     to:   me, facing (the enemy facing me), reach (each enemy I can reach), adjacent (each ally adjacent to me),
           beside (each ally beside me in my row), lane (each ally in my lane), owner (me as a player: supply, carry, draw),
           target (the enemy I hit or killed), behind (the ally behind me), behind_target (the enemy behind the one I killed)
     n:    a number, "str" (my strength), "def" (my defence), "beside" (allies beside me in my row), "excess" (the rest
           of the hit that killed), or "deaths" (allies of mine that died in my lane this round),
           group IL: "enemy_deaths" (enemies that died in my lane this round)
     x:    a whole number that multiplies n ("n": "beside", "x": 2 is 2 for each ally beside me)
     if:   attacked (I attacked this round), front (I'm in my front row), back (I'm not in my front row),
           group IL: no_stronger (only a target with no more strength than mine)
   A spell's fx (kwtest_cards.json): draw, damage, stat, heal, kill, back, adjacent_stat; group IL: damage_lane (n damage to
   each enemy in the lane it is cast in, target "none").
   Effects the menu lacks (a spell aimed at a unit, a card in hand changing) cannot be tested here: say so, never fake it. */
'use strict';
const fs = require('fs'), path = require('path'), vm = require('vm');
const { makeKwCore } = require('./kwtest_core.js');
const ROOT = path.join(__dirname, '..', '..', '..');
const read = n => fs.readFileSync(path.join(ROOT, 'src', 'game', n), 'utf8');
const gameSrc = () => read('parts.txt').split('\n').map(s => s.trim()).filter(n => /^js\/(00-intro|cards\/|rules\/|ai\/)/.test(n)).map(read).join('\n');
const TESTCARDS = JSON.parse(fs.readFileSync(path.join(__dirname, 'kwtest_cards.json'), 'utf8'));
const argv = process.argv.slice(2), mode = argv[0];
const opt = (k, d) => { const i = argv.indexOf(k); return i < 0 ? d : +argv[i + 1]; };
const words = argv.slice(1).filter((w, i, a) => !w.startsWith('--') && !/^--(games|depth|draws)$/.test(a[i - 1] || ''));
const core = makeKwCore(gameSrc(), TESTCARDS, code => { const ctx = { console, Math: Object.create(Math) }; vm.createContext(ctx); vm.runInContext(code, ctx); return ctx.__api; }, { draws: argv.includes('--draws') ? opt('--draws', 2) : null });
const { flags, acts, budgetOf } = core;
const TSV = f => { const [h, ...rows] = fs.readFileSync(path.join(__dirname, f), 'utf8').trim().split('\n').map(l => l.split('\t')); return rows.map(r => Object.fromEntries(h.map((k, i) => [k, r[i] || '']))); };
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
// results kept in kwtest_cache.json by everything that was tested (the test, the cards, this tool and the game rules)
const CACHE_FILE = path.join(__dirname, 'kwtest_cache.json');
const cache = fs.existsSync(CACHE_FILE) ? JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8')) : {};
const TOOL = fs.readFileSync(path.join(__dirname, 'kwtest_core.js'), 'utf8') + gameSrc();
const depth = opt('--depth', 1);
function runBlock(m, x, part) {
  const key = require('crypto').createHash('md5').update(JSON.stringify([m, x, part, depth, TESTCARDS]) + TOOL).digest('hex');
  if (cache[key]) return Promise.resolve(cache[key]);
  return new Promise((ok, no) => require('child_process').execFile(process.execPath, [__filename, '__part', m, JSON.stringify(x), String(depth), String(part)],
    { maxBuffer: 1 << 24 }, (e, out) => { if (e) return no(e); cache[key] = JSON.parse(out); fs.writeFileSync(CACHE_FILE, JSON.stringify(cache)); ok(cache[key]); }));
}
// every result in keyword_prices.tsv (one line per try), for scripts to compare runs
const PRICES = path.join(__dirname, 'keyword_prices.tsv');
const record = (run, x, r, v) => { if (!fs.existsSync(PRICES)) fs.writeFileSync(PRICES, 'run\tkeyword\tbudget\tgames\twin_rate\tgoes_off_a_game\tverdict\n');
  fs.appendFileSync(PRICES, [run, x.name, x.budget, r.games, ((r.second + r.draws / 2) / r.games).toFixed(3), (r.fires / r.games).toFixed(1), v].join('\t') + '\n'); };
const t0 = Date.now();
if (mode === '__part') {
  const [, m, x, d, part] = argv;
  const r = core.runOne(m, JSON.parse(x), core.BLOCK, +d, +part);
  console.log(JSON.stringify({ first: r.first, second: r.second, draws: r.draws, fires: r.fires, hands: r.hands, handN: r.handN }));
} else if (mode === 'hands') {
  // plain against plain: cards in hand at round end, by round (rounds 9 and later together); --draws N per round
  const d = core.deck('plain', (k, c) => core.plain(k, c)), games = opt('--games', 20), r = core.play(d, d, games, depth);
  console.log(`draws per round ${argv.includes('--draws') ? opt('--draws', 2) : 2}, ${games} games: cards in hand at round end, rounds 1 to 9+: ` + r.hands.map((h, i) => (h / r.handN[i]).toFixed(1)).join(' / '));
} else if (mode === 'keyword' || mode === 'card' || mode === 'samples') {
  (async () => {
    const bad = [], run = argv.includes('--run') ? argv[argv.indexOf('--run') + 1] : new Date().toISOString().slice(0, 16);
    const list = mode === 'samples' ? JSON.parse(fs.readFileSync(path.join(__dirname, 'kwtest_samples.json'), 'utf8'))
      : mode === 'keyword' ? keywordsFrom(words.filter(w => w !== run)) : cardsFrom(words[0], words.slice(1));
    const m = mode === 'card' ? 'card' : 'keyword', rb = (x, part) => runBlock(m, x, part);
    for (const x of list) {
      let v;
      if (m === 'keyword' && argv.includes('--price')) v = (await core.priceKeyword(x, rb, 2, (y, r, vv) => record(run, y, r, vv))) === null ? 'FAIL' : 'PASS';
      else { const r = await core.playTry(x, rb, 2); v = core.verdict(x.name + (m === 'keyword' ? ` (budget ${x.budget})` : ''), r); if (mode === 'keyword') record(run, x, r, v); }
      if (mode === 'samples') { if (v !== x.expect) bad.push(`${x.name} (expected ${x.expect})`); }
      else if (v !== 'PASS') bad.push(x.name);
    }
    console.log(`${((Date.now() - t0) / 1000).toFixed(0)} s; ${bad.length ? 'not passed: ' + bad.join(', ') : 'all PASS'}`);
    process.exit(bad.length ? 1 : 0);
  })();
} else console.log(fs.readFileSync(__filename, 'utf8').split('*/')[0]);
