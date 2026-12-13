#!/usr/bin/env node
/* Step 8.3: writes factions/roster/kwtest.html, a page that prices the roster's keywords in real games on the computer
   it is opened on, with one worker per core (kwtest_core.js, the same games as `kwtest.js keyword --price`). It holds
   today's game rules, the keywords of ../keywords.tsv and the test cards of kwtest_cards.json, so it is made again after
   any of them changes: node factions/roster/work/kwtest_page.js. Its results download as a file in the format of
   keyword_prices.tsv. */
'use strict';
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..', '..');
const read = n => fs.readFileSync(path.join(ROOT, 'src', 'game', n), 'utf8');
const gameSrc = read('parts.txt').split('\n').map(s => s.trim()).filter(n => /^js\/(00-intro|cards\/|rules\/|ai\/)/.test(n)).map(read).join('\n');
const core = fs.readFileSync(path.join(__dirname, 'kwtest_core.js'), 'utf8');
const cards = JSON.parse(fs.readFileSync(path.join(__dirname, 'kwtest_cards.json'), 'utf8'));
const [h, ...rows] = fs.readFileSync(path.join(__dirname, '..', 'keywords.tsv'), 'utf8').trim().split('\n').map(l => l.split('\t'));
const kws = rows.map(r => Object.fromEntries(h.map((k, i) => [k, r[i] || '']))).map(r => {
  const fx = JSON.parse(r.fx);
  return { name: r.keyword, rule: r.rule.replace(/\\/g, ''), home: r.home, budget: +((r.value.match(/budget:\s*([\d.]+)/) || [])[1] || 0),
    fx: fx.filter(e => e.when), ...Object.assign({}, ...fx.filter(e => !e.when)), test: r.test ? JSON.parse(r.test) : {} };
});
const data = JSON.stringify({ src: gameSrc, core, cards, kws }).replace(/<\//g, '<\\/');
const page = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Three Bases: keyword prices</title>
<style>
body { font: 14px system-ui, sans-serif; margin: 24px; color: #222; background: #fafaf7; }
h1 { font-size: 20px; margin: 0 0 4px; } p { margin: 4px 0 12px; color: #555; }
.bar { display: flex; gap: 10px; align-items: center; margin: 12px 0; flex-wrap: wrap; }
button { font: inherit; padding: 6px 14px; border-radius: 6px; border: 1px solid #888; background: #fff; cursor: pointer; }
button.go { background: #2d6a4f; color: #fff; border-color: #2d6a4f; } button:disabled { opacity: .5; cursor: default; }
table { border-collapse: collapse; width: 100%; background: #fff; } th, td { border-bottom: 1px solid #e3e3dc; padding: 6px 8px; text-align: left; vertical-align: top; }
th { background: #f0efe8; } td.res { font-family: ui-monospace, monospace; font-size: 12px; white-space: pre-wrap; }
.pass { color: #2d6a4f; font-weight: 600; } .fail { color: #b23a3a; font-weight: 600; } .run { color: #996c00; }
</style></head><body>
<h1>Keyword prices</h1>
<p>Each keyword plays a deck against the same deck without it, many games, on every core of this computer. It passes when it wins 40% to 60%. The price is the stats a cost-4 unit gives up for it; cheaper units give up less, bigger ones more.</p>
<div class="bar"><button id="all">Tick all</button><button id="none">Tick none</button>
<label>Cores <input id="cores" type="number" min="1" max="64" style="width:56px"></label>
<button id="go" class="go">Price the ticked keywords</button><button id="stop" disabled>Stop</button>
<button id="dl">Download results</button><span id="status"></span></div>
<table><thead><tr><th></th><th>Keyword</th><th>What it does</th><th>Faction</th><th>Start price</th><th>Result</th></tr></thead><tbody id="rows"></tbody></table>
<script id="data" type="application/json">${data}</script>
<script>
'use strict';
const D = JSON.parse(document.getElementById('data').textContent);
const $ = id => document.getElementById(id);
const lines = [], results = [];
let stop = false;
const coreFn = new Function(D.core + '\\nreturn makeKwCore;')();
const main = coreFn(D.src, D.cards, code => { (0, eval)(code); return globalThis.__api; }, { log: s => lines.push(s) });
// workers: each loads the core and the game, then plays one block of games per message
const workerCode = D.core + \`
let C = null;
onmessage = e => {
  const m = e.data;
  if (m.init) { C = makeKwCore(m.src, m.cards, code => { (0, eval)(code); return globalThis.__api; }, { log: () => {} }); return; }
  const r = C.runOne('keyword', m.x, C.BLOCK, 1, m.part);
  postMessage({ id: m.id, r: { first: r.first, second: r.second, draws: r.draws, fires: r.fires } });
};\`;
const url = URL.createObjectURL(new Blob([workerCode], { type: 'text/javascript' }));
let workers = [], free = [], queue = [], waiting = new Map(), nid = 0;
function startWorkers(n) {
  workers.forEach(w => w.terminate());
  workers = Array.from({ length: n }, () => { const w = new Worker(url); w.postMessage({ init: 1, src: D.src, cards: D.cards }); w.onmessage = e => { const { id, r } = e.data; free.push(w); waiting.get(id)(r); waiting.delete(id); next(); }; return w; });
  free = workers.slice();
}
function next() { while (free.length && queue.length) { const w = free.pop(), job = queue.shift(); w.postMessage(job); } }
const cache = (() => { try { return JSON.parse(localStorage.getItem('kwprices') || '{}'); } catch (e) { return {}; } })();
function runBlock(x, part) {
  if (stop) return Promise.reject(new Error('stopped'));
  const key = JSON.stringify([x, part, D.cards]).length + ':' + JSON.stringify([x, part]);
  if (cache[key]) return Promise.resolve(cache[key]);
  return new Promise(ok => { const id = nid++; waiting.set(id, r => { cache[key] = r; try { localStorage.setItem('kwprices', JSON.stringify(cache)); } catch (e) {} ok(r); }); queue.push({ id, x, part }); next(); });
}
const rowsEl = $('rows');
for (const k of D.kws) {
  const tr = document.createElement('tr');
  tr.innerHTML = '<td><input type="checkbox" checked></td><td><b></b></td><td></td><td></td><td></td><td class="res"></td>';
  tr.children[1].firstChild.textContent = k.name; tr.children[2].textContent = k.rule; tr.children[3].textContent = k.home; tr.children[4].textContent = k.budget;
  k.tr = tr; rowsEl.appendChild(tr);
}
$('cores').value = navigator.hardwareConcurrency || 4;
$('all').onclick = () => D.kws.forEach(k => k.tr.querySelector('input').checked = true);
$('none').onclick = () => D.kws.forEach(k => k.tr.querySelector('input').checked = false);
$('stop').onclick = () => { stop = true; queue.length = 0; $('status').textContent = 'stopping...'; };
$('go').onclick = async () => {
  stop = false; $('go').disabled = true; $('stop').disabled = false;
  const n = Math.max(1, +$('cores').value || 1), t0 = Date.now(), run = new Date().toISOString().slice(0, 16);
  startWorkers(n);
  for (const k of D.kws.filter(k => k.tr.querySelector('input').checked)) {
    if (stop) break;
    const res = k.tr.children[5]; res.className = 'res run'; res.textContent = 'playing...';
    lines.length = 0;
    try {
      const { tr, rule, home, ...x } = k;
      const price = await main.priceKeyword(x, runBlock, n, (y, r, v) => results.push([run, k.name, y.budget, r.games, ((r.second + r.draws / 2) / r.games).toFixed(3), (r.fires / r.games).toFixed(1), v]));
      res.className = 'res ' + (price === null ? 'fail' : 'pass');
      res.textContent = (price === null ? 'FAILS' : 'PASSES at ' + price) + '\\n' + lines.join('\\n');
    } catch (e) { res.className = 'res'; res.textContent = stop ? 'stopped' : 'error: ' + e.message; }
    $('status').textContent = ((Date.now() - t0) / 60000).toFixed(1) + ' minutes';
  }
  workers.forEach(w => w.terminate()); workers = [];
  $('go').disabled = false; $('stop').disabled = true; $('status').textContent += ' — done';
};
$('dl').onclick = () => {
  const text = 'run\\tkeyword\\tbudget\\tgames\\twin_rate\\tgoes_off_a_game\\tverdict\\n' + results.map(r => r.join('\\t')).join('\\n') + '\\n';
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'text/tab-separated-values' })); a.download = 'keyword_prices.tsv'; a.click();
};
</script></body></html>
`;
fs.writeFileSync(path.join(__dirname, '..', 'kwtest.html'), page);
console.log('wrote factions/roster/kwtest.html, ' + (page.length / 1e6).toFixed(1) + ' MB, ' + kws.length + ' keywords');
