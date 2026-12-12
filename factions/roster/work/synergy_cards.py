"""The real card pairs of each synergy in synergies.tsv: per synergy and game, the linked card pairs whose two halves
carry its two concepts, counted the way step 4 counts links (concept_tags.side_keys) -> synergy_cards.tsv (2 examples
per game, the most weighted links first; pairs walked the way concept_tags.pair_links walks them). Keywords (step 8) name these pairs as their sources. Needs links.sqlite."""
import collections, csv, os, sqlite3, sys
H = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(H, '../../../library/cards_db')
sys.path.insert(0, DB); os.chdir(DB)
import concept_tags, roster_links
c, games, x, con, pools, stats = roster_links.setup()
syn = list(csv.DictReader(open(os.path.join(H, 'synergies.tsv')), delimiter='\t'))
want = {tuple(sorted((r['a'], r['b']))) for r in syn}
keys = roster_links.concepts(con)
card = {i: (g, n) for i, g, n in c.execute('select id, game, name from card')}
found = collections.defaultdict(lambda: collections.defaultdict(list))
text, weight = {}, collections.Counter()
for a, b, w, kind, t in sqlite3.connect('links.sqlite').execute('select a, b, weight, p.kind, p.text from link l join phrase p on p.id = l.phrase where a != b'):
    k = (min(a, b), max(a, b))
    if w > weight[k] or k not in text: weight[k], text[k] = w, f'{kind}: {t}'
gameof = {i: g for g in games for i in pools[g]}
for (a, b), sides in sorted(concept_tags.link_pairs().items(), key=lambda t: -weight[t[0]]):
    g = gameof.get(a)
    if g is None or gameof.get(b) != g: continue
    for sa, sb in sides:
        ka = concept_tags.side_keys(a, sa, g, keys, con, (b, sb)); kb = concept_tags.side_keys(b, sb, g, keys, con, (a, sa))
        for p in want:
            for u, v, cu, cv, ku, kv in ((p[0], p[1], a, b, ka, kb), (p[1], p[0], b, a, kb, ka)):
                if u in ku and v in kv:
                    lst = found[p][g]; pair = (card[cu][1], card[cv][1], u, text[(a, b)])
                    if len(lst) < 2 and all(q[:2] != pair[:2] for q in lst): lst.append(pair)
with open(os.path.join(H, 'synergy_cards.tsv'), 'w') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['a', 'b', 'games', 'game', 'card_1', 'card_2', 'card_1_gives', 'link'])
    for p in sorted(want):
        for g, lst in sorted(found[p].items()):
            for c1, c2, u, t in lst: w.writerow([p[0], p[1], len(found[p]), g, c1, c2, u, t])
