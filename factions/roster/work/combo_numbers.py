"""Step 7's numbers, read by combo_rate.py (writes no file). rows(): for every two factions, each strong card link between a
concept of one and a concept of the other that the other does not have (a strong link: real cards link them 1.2 times
chance or more, or rare 3+ with a level of 1+), with each side's cards out of 100 (kernel concepts) or 'added' (placed
concepts, no card count yet) or 'core' (an old idea's core, no card count yet), how many times chance, in how many games, and the most common link text."""
import csv, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
D = json.load(open(os.path.join(HERE, 'deck_scores.json')))
plain = {c: v.split(' (')[0] for c, v in D['plain'].items()}
fac = {r['letter']: r for r in csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t')}
links = {}
for r in csv.DictReader(open(os.path.join(ROOT, 'library', 'cards_db', 'roster', 'concept_links.tsv')), delimiter='\t'):
    cards, rare = float(r['cards'] or 0), float(r['rare'] or 0)
    if cards >= 1.2 or (rare >= 3 and float(r['level'] or 0) >= 1): links[(r['a'], r['b'])] = r
def about(x):
    # a real faction's kernel has its cards out of 100; an old idea's core has none yet: 'core'
    sig = {c.split(':')[0]: int(c.split(':')[1]) if ':' in c else 'core' for c in x['signatures'].split(',')}
    return sig, set(x['kernel'].split(',')), [c for c in x['added'].split(',') if c]
pairs = sorted((a, b) for a in fac for b in fac if a < b)
COLS = 'pair p_concept p_cards q_concept q_cards cards_x_chance games text'.split()
def rows():
    result = []
    for a, b in pairs:
        sa, ka, aa = about(fac[a]); sb, kb, ab = about(fac[b])
        A, B = set(sa) | set(aa), set(sb) | set(ab)
        out = []
        for p in sorted(A - B):
            for q in sorted(B - A):
                key = (p, q) if p < q else (q, p)
                if key in links:
                    r = links[key]
                    out.append((float(r['cards'] or 0), p, q, r))
        for sc, p, q, r in sorted(out, key=lambda t: (-t[0], t[1], t[2])):
            pc = str(sa[p]) if p in sa else 'added'
            qc = str(sb[q]) if q in sb else 'added'
            result.append(dict(zip(COLS, [a + b, plain.get(p, p), pc, plain.get(q, q), qc, r['cards'] or ('rare' + r['rare']), r['games'], r['texts'].split(' | ')[0]])))
    return result
