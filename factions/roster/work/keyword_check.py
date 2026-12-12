"""Step 8.4: checks ../keywords.tsv against the factions' synergies (synergies.tsv). Prints problems, or OK.
Checks: every faction has 2 or more keywords of its own; a shared keyword is on 2+ factions, an own one on exactly 1; each
keyword's synergy is a synergy of every faction that carries it (so it uses only their concepts); its sources come
from 2+ games; a rule that adds supply stops at 12; a rule the game lacks is marked NEW RULE; no words that break the
game's rules."""
import csv, collections, os, re
H = os.path.dirname(os.path.abspath(__file__))
syn = collections.defaultdict(set)
for r in csv.DictReader(open(os.path.join(H, 'synergies.tsv')), delimiter='\t'):
    syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
letters = {r['letter'] for r in csv.DictReader(open(os.path.join(H, 'kernel_factions.tsv')), delimiter='\t')}
BAD = ['move first', 'strikes first', 'placed at round end', 'player', 'random', 'another lane', 'nexus', 'hero']
NEW = {'from your discard pile': 'placing from the discard pile', 'another action': 'two actions in one turn',
       'must strike': 'a unit the enemy must strike first', 'junk': 'junk cards', 'becomes mine': 'where a taken unit goes'}
bad, own = [], collections.Counter()
for r in csv.DictReader(open(os.path.join(H, '..', 'keywords.tsv')), delimiter='\t'):
    k, car, rule = r['keyword'], r['carriers'], r['rule'].lower()
    pair = tuple(sorted(r['synergy'].split(' + ')))
    if set(car) != syn.get(pair, set()): bad.append(f'{k}: carried by {car}, but the synergy {pair} is in {"".join(sorted(syn.get(pair, ""))) or "no faction"}')
    if r['kind'] == 'own':
        if len(car) != 1: bad.append(f'{k}: own keyword on {car}')
        else: own[car] += 1
    elif len(car) < 2: bad.append(f'{k}: shared keyword on one faction only')
    if not set(r['a_lot']) <= set(car) or not r['a_lot']: bad.append(f'{k}: "a lot" factions {r["a_lot"]} not among {car}')
    games = {s.split(':')[0] for s in r['sources'].split(' | ') if s}
    if len(games) < 2: bad.append(f'{k}: sources from {len(games)} game(s)')
    if re.search(r'gains? \d+ supply|supply \+', rule) and 'up to 12' not in rule: bad.append(f'{k}: adds supply without "up to 12"')
    for w in BAD:
        if w in rule: bad.append(f'{k}: "{w}" breaks the game\'s rules')
    for w, what in NEW.items():
        if w in rule and not r['new_rule'].startswith('NEW RULE'): bad.append(f'{k}: needs NEW RULE ({what})')
for L in sorted(letters): (own[L] < 2) and bad.append(f'{L}: {own[L]} keyword(s) of its own, 2 or more wanted')
print('\n'.join(bad) if bad else 'OK')
