"""Which concepts real decks play with a faction's concepts that real cards do not link, and where they landed.
Per faction (its signatures and added concepts) and per usable concept that is not a trigger or a condition and not in the faction:
  deck_with = how many of the faction's concepts real decks hold with it (1.2 times chance or more, as step 6 counts),
  card_with = how many real cards link it with (1.2 times chance or more).
A pair is deck-only when deck_with is 4+ and card_with 1 or less (Claude's numbers).
python3 factions/roster/work/deck_gap.py (about 20 seconds)"""
import csv, json, os, sys, collections, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..', '..')
DECK_SHARE, MIN_DECKS = 2, 3
D = json.load(open(os.path.join(HERE, 'deck_scores.json'), encoding='utf-8')); decks = D['decks']
plain = {c: re.sub(r' \([^)]*\)', '', v) for c, v in D['plain'].items()}
usable = {r['concept'] for r in csv.DictReader(open(os.path.join(HERE, 'concepts.tsv'), encoding='utf-8'), delimiter='\t') if r['kind'] == 'usable'}
facet = {}
for line in open(os.path.join(ROOT, 'library/concept_tree.txt'), encoding='utf-8'):
    if line.startswith('#') or '|' not in line: continue
    p = [x.strip() for x in line.split('|')]; facet[p[0]] = p[2]
free = sorted(c for c in usable if facet.get(c) not in ('trigger', 'condition'))
card = {}
for r in csv.DictReader(open(os.path.join(ROOT, 'library/cards_db/roster/concept_links.tsv'), encoding='utf-8'), delimiter='\t'):
    if float(r['cards'] or 0) >= 1.2: card[frozenset((r['a'], r['b']))] = 1
import numpy as np
cs = sorted(usable); ix = {c: i for i, c in enumerate(cs)}
M = np.zeros((len(decks), len(cs)))
for n, d in enumerate(decks):
    tot = sum(d['counts'].values()) or 1
    for c, v in d['counts'].items():
        if c in ix: M[n, ix[c]] = v / tot
lifts, games, count = (np.zeros((len(cs), len(cs))) for _ in range(3))
for g in sorted({d['game'] for d in decks}):
    rows = [n for n, d in enumerate(decks) if d['game'] == g]
    avg = M[rows].mean(0); H = ((M[rows] >= DECK_SHARE * avg) & (avg > 0)).astype(float)
    p, both = H.mean(0), H.T @ H; chance = np.outer(p, p); here = chance > 0
    lifts[here] += both[here] / len(rows) / chance[here]; games[here] += 1; count += both
lift = lifts / np.maximum(games, 1)
def deck(a, b): i, j = ix[a], ix[b]; return count[i, j] >= MIN_DECKS and lift[i, j] >= 1.2
fac = list(csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t'))
about = {}
for f in fac: about[f['letter']] = {c.split(':')[0] for c in f['signatures'].split(',')} | {c for c in f['added'].split(',') if c}
inany = set().union(*about.values())
only = collections.defaultdict(list)  # concept -> factions it is deck-only for
for f in fac:
    L = f['letter']
    for c in free:
        if c in about[L]: continue
        dw = sum(deck(c, q) for q in about[L]); cw = sum(frozenset((c, q)) in card for q in about[L])
        if dw >= 4 and cw <= 1: only[c].append((dw, L))
print(f'{len(only)} concepts are deck-only for at least one faction ({sum(len(v) for v in only.values())} faction-concept pairs)')
out = [c for c in only if c not in inany]
print(f'{len(out)} of them are in no faction at all:')
for c in sorted(out, key=lambda c: -max(only[c])[0]):
    best = sorted(only[c], reverse=True)[:3]
    print('  ', plain.get(c, c), '->', ', '.join(next(x['name'] for x in fac if x['letter'] == L) + f' ({d} of its concepts)' for d, L in best))
print(f'{len(only) - len(out)} are in some faction already (not the one decks tie them to):')
print('  ', ', '.join(plain.get(c, c) for c in sorted(only) if c in inany))
none = [c for c in free if c not in inany]
print(f'concepts in no faction and not deck-only anywhere: {len([c for c in none if c not in only])} of {len(none)} free concepts in no faction')
