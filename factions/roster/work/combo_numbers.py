"""step 7 numbers: for every two partner factions, the strong card links between what each is about (not shared),
with each side's cards out of 100 where the faction's signatures give it, who sets off whom, the deck support, the top link text.
python3 factions/roster/work/combo_numbers.py -> combo_numbers.tsv (links whose two sides are signatures; read by combo_rate.py)"""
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
    sig = {c.split(':')[0]: int(c.split(':')[1]) for c in x['signatures'].split(',')}
    return sig, set(x['kernel'].split(',')), [c for c in x['added'].split(',') if c]
partners = {a: {p.split(':')[0]: int(p.split(':')[1]) for p in x['partners'].split(',')} for a, x in fac.items()}
CANDIDATES = {('A', 'K'), ('A', 'L'), ('D', 'E'), ('D', 'H'), ('D', 'K')}  # rated for the factions with too few partners (Claude's)
pairs = sorted({tuple(sorted((a, b))) for a in partners for b in partners[a]} | CANDIDATES)
with open(os.path.join(HERE, 'combo_numbers.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tstrength\tp_concept\tp_cards\tq_concept\tq_cards\tcards_x_chance\tgames\tlevel\tp_to_q\ttext\n')
    for a, b in pairs:
        sa, ka, aa = about(fac[a]); sb, kb, ab = about(fac[b])
        A, B = set(sa) | set(aa), set(sb) | set(ab)
        out = []
        for p in sorted(A - B):
            for q in sorted(B - A):
                key = (p, q) if p < q else (q, p)
                if key in links:
                    r = links[key]
                    mk = r['makes']
                    if mk and p > q: mk = ''  # the file gives the share for its first concept only
                    out.append((float(r['cards'] or 0), p, q, r, mk))
        for sc, p, q, r, mk in sorted(out, key=lambda t: (-t[0], t[1], t[2])):
            if p not in sa or q not in sb: continue  # a side with no card count (an added concept) is not rated
            pc = (str(sa[p]) + ('K' if p in ka else '')) if p in sa else 'added'
            qc = (str(sb[q]) + ('K' if q in kb else '')) if q in sb else 'added'
            w.write('\t'.join([a + b, str(partners[a].get(b) or partners[b].get(a) or ''), plain.get(p, p), pc, plain.get(q, q), qc, r['cards'] or ('rare' + r['rare']), r['games'], r['level'], mk, r['texts'].split(' | ')[0]]) + '\n')
