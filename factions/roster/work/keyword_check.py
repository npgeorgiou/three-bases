"""Step 8.4: checks ../keywords.tsv against the factions' synergies (synergies.tsv). Prints problems, or OK.
Checks: every faction has 2 or more signature keywords that are no other faction's signature; a keyword's signature
factions are exactly the factions with its synergy; every faction that carries it a little has one of its two concepts
while the other is among the TOP concepts of its list (keywords_make.py); its sources come from 2+ games; a rule that adds supply stops at 12; a rule the game lacks is marked NEW RULE; no words that break the
game's rules."""
import csv, collections, os, re
H = os.path.dirname(os.path.abspath(__file__))
syn = collections.defaultdict(set)
for r in csv.DictReader(open(os.path.join(H, 'synergies.tsv')), delimiter='\t'):
    syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
F = {r['letter']: set(r['kernel'].split(',')) | {x for x in r['added'].split(',') if x}
     for r in csv.DictReader(open(os.path.join(H, 'kernel_factions.tsv')), delimiter='\t')}
letters = set(F)
TOP = int(re.search(r'^TOP = (\d+)', open(os.path.join(H, 'keywords_make.py')).read(), re.M).group(1))
rank = {}
for L in F:
    rows = sorted((r for r in csv.DictReader(open(os.path.join(H, 'lists', f'{L}.tsv')), delimiter='\t') if int(r['games'] or 0) >= 2), key=lambda r: -float(r['score']))
    rank[L] = {r['concept']: i + 1 for i, r in enumerate(rows)}
BAD = ['move first', 'strikes first', 'placed at round end', 'player', 'random', 'another lane', 'nexus', 'hero']
NEW = {'from your discard pile': 'placing from the discard pile', 'another action': 'two actions in one turn',
       "can't strike my other": 'a unit the enemy must strike first', 'junk': 'junk cards', 'becomes mine': 'where a taken unit goes'}
bad, own = [], collections.Counter()
for r in csv.DictReader(open(os.path.join(H, '..', 'keywords.tsv')), delimiter='\t'):
    k, sig, little, rule = r['keyword'], r['signature'], r['a_little'], r['rule'].lower()
    pair = tuple(sorted(r['synergy'].split(' + ')))
    if set(sig) != syn.get(pair, set()) - set(r['not_for']): bad.append(f'{k}: signature of {sig}, but the synergy {pair} is in {"".join(sorted(syn.get(pair, ""))) or "no faction"}')
    if len(sig) == 1: own[sig] += 1
    for L in little:
        a, b = pair
        if L in sig: bad.append(f'{k}: {L} is both signature and a little')
        elif not ((a in F[L] and rank[L].get(b, 999) <= TOP) or (b in F[L] and rank[L].get(a, 999) <= TOP)): bad.append(f'{k}: {L} carries it a little but does not fit it')
    games = {s.split(':')[0] for s in r['sources'].split(' | ') if s}
    if len(games) < 2: bad.append(f'{k}: sources from {len(games)} game(s)')
    if re.search(r'gains? \d+ supply|supply \+', rule) and 'up to 12' not in rule: bad.append(f'{k}: adds supply without "up to 12"')
    for w in BAD:
        if w in rule: bad.append(f'{k}: "{w}" breaks the game\'s rules')
    for w, what in NEW.items():
        if w in rule and not r['new_rule'].startswith('NEW RULE'): bad.append(f'{k}: needs NEW RULE ({what})')
for L in sorted(letters): (own[L] < 2) and bad.append(f'{L}: {own[L]} signature keyword(s) no other faction has as signature, 2 or more wanted')
print('\n'.join(bad) if bad else 'OK')
