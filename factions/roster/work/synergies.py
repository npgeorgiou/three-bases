"""Each roster faction's synergies: strong links between two of its own concepts seen in 2+ games -> synergies.tsv."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
LINKS = os.path.join(H, '../../../library/cards_db/roster/concept_links.tsv')
fac = list(csv.DictReader(open(os.path.join(H, 'kernel_factions.tsv')), delimiter='\t'))
links = {}
for r in csv.DictReader(open(LINKS), delimiter='\t'):
    cards = float(r['cards'] or 0); rare = float(r['rare'] or 0); lvl = float(r['level'] or 0); g = int(r['games'] or 0)
    if g >= 2 and (cards >= 1.2 or (rare >= 3 and lvl >= 1)) and r['a'] != r['b']:
        links[tuple(sorted((r['a'], r['b'])))] = (cards, g, lvl, r['texts'].split(' | ')[0])
out = csv.writer(open(os.path.join(H, 'synergies.tsv'), 'w'), delimiter='\t')
out.writerow(['letter', 'a', 'b', 'cards', 'games', 'level', 'in_kernel', 'text'])
for f in fac:
    ker = f['kernel'].split(','); allc = ker + [c for c in f['added'].split(',') if c]
    rows = []
    for i, a in enumerate(allc):
        for b in allc[i + 1:]:
            k = tuple(sorted((a, b)))
            if k in links:
                c, g, l, t = links[k]
                rows.append((-(a in ker) - (b in ker), -g, -c, k[0], k[1], c, g, l, t, (a in ker) + (b in ker)))
    for r in sorted(rows):
        out.writerow([f['letter'], r[3], r[4], r[5], r[6], r[7], r[9], r[8]])
