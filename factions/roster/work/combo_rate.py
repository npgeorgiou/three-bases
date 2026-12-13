"""Step 7: every two factions' combo rated, and each faction's 5 partners -> ../combos.tsv. For two factions, only what one
does and the other doesn't counts: each concept p of one and q of the other (not in both).
  card links (combo_numbers.py, seen in 2+ games): 1 when one card sets off or feeds the other, 0.5 when it only makes a
    card stronger at 3+ times chance, else 0.25;
  deck links: 0.5 for each p, q that real decks play together (kernel_factions.in_decks, DECK_LINK) and no card links;
  score = (card links + deck links) per 100 possible p, q, so a faction with many concepts gains nothing from their number.
Rating: of the pairs with a link, the top third STRONG, the middle OK, the rest WEAK; NONE: no link (Claude's).
Partners (Kaptain: 5 per faction): exactly 5 each, the set of 30 pairs with the highest total score (greedy from the best
pair, then swaps that raise the total while every faction keeps 5). The library is the best proxy, not proof: this game
makes combos no other game has, and those show up only in play (the test column).
how_it_plays: the three strongest card links, in the library's words; how each combo plays on the board is walked through
in step 8 (each faction's game plan).
python3 factions/roster/work/combo_rate.py"""
import csv, collections, itertools, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import combo_numbers, kernel_factions as kf
PARTNERS = 5
rows = combo_numbers.rows()
fac = {r['letter']: r for r in csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t')}
about = {f: set(x['kernel'].split(',')) | {c for c in x['added'].split(',') if c} for f, x in fac.items()}
def sc(r): x = r['cards_x_chance']; return float(x) if x[0] != 'r' else float(x[4:])
def how(rs):
    top = sorted(rs, key=lambda r: (-sc(r), r['p_concept'], r['q_concept']))[:3]
    return ' | '.join(f"{r['p_concept']} -> {r['q_concept']}: "
                      + r['text'].split(': ', 1)[-1].replace('{A}', r['p_concept']).replace('{B}', r['q_concept'])
                      + f", {r['cards_x_chance']} times chance, {r['games']} games" for r in top)
by = collections.defaultdict(list)
for r in rows: by[r['pair']].append(r)
out = {}
for a, b in itertools.combinations(sorted(fac), 2):
    A, B = about[a] - about[b], about[b] - about[a]
    rs = [r for r in by.get(a + b, []) if int(r['games']) >= 2]  # a link seen in one game alone may be chance
    cards = sum(1 if r['text'].split(':')[0] != 'stronger' else (0.5 if sc(r) >= 3 else 0.25) for r in rs)
    carded = {frozenset((p, q)) for p in A for q in B if kf.linked(p, q)}
    decks = 0.5 * sum(1 for p in A for q in B if frozenset((p, q)) not in carded and kf.in_decks.get(frozenset((p, q)), 0) >= kf.DECK_LINK)
    score = round(100 * (cards + decks) / max(1, len(A) * len(B)), 1)
    out[a + b] = dict(names=fac[a]['name'] + ' + ' + fac[b]['name'], score=score, cards=round(cards, 1), decks=decks, how=how(rs))
linked = sorted((p for p in out if out[p]['score'] > 0), key=lambda p: (-out[p]['score'], p))
for i, p in enumerate(linked): out[p]['rating'] = 'STRONG' if i < len(linked) / 3 else 'OK' if i < 2 * len(linked) / 3 else 'WEAK'
for p in out: out[p].setdefault('rating', 'NONE')
# exactly PARTNERS partners each: greedy, then degree-keeping swaps (a-c, b-d -> a-b, c-d) while the total rises
edges, deg = set(), collections.Counter()
for p in sorted(out, key=lambda p: (-out[p]['score'], p)):
    if deg[p[0]] < PARTNERS and deg[p[1]] < PARTNERS: edges.add(p); deg[p[0]] += 1; deg[p[1]] += 1
key = lambda x, y: x + y if x < y else y + x
def fill():  # two factions short of partners (or one short by 2): an x-y pair out, s-x and t-y in, or s-t in
    short = sorted(f for f in fac if deg[f] < PARTNERS)
    tries = [(s, t) for s, t in itertools.combinations(short, 2)] + [(s, s) for s in short if deg[s] <= PARTNERS - 2]
    for s, t in tries:
        if s != t and key(s, t) not in edges: edges.add(key(s, t)); deg[s] += 1; deg[t] += 1; return True
        for e in sorted(edges, key=lambda e: (out[e]['score'], e)):
            for x, y in (e, e[::-1]):
                if {s, t} & {x, y} or key(s, x) in edges or key(t, y) in edges: continue
                edges.remove(e); edges.update({key(s, x), key(t, y)}); deg[s] += 1; deg[t] += 1; return True
    return False
while fill(): pass
better = True
while better:
    better = False
    for e1, e2 in itertools.combinations(sorted(edges), 2):
        if set(e1) & set(e2): continue
        for (a, c), (b, d) in (((e1[0], e1[1]), (e2[0], e2[1])), ((e1[0], e1[1]), (e2[1], e2[0]))):
            n1, n2 = key(a, b), key(c, d)
            if n1 in edges or n2 in edges: continue
            if out[n1]['score'] + out[n2]['score'] > out[e1]['score'] + out[e2]['score'] + 1e-9:
                edges -= {e1, e2}; edges |= {n1, n2}; better = True; break
        if better: break
assert all(sum(f in e for e in edges) == PARTNERS for f in fac), 'every faction has exactly 5 partners'
with open(os.path.join(HERE, '..', 'combos.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tfactions\tpartner\trating\tscore\tcard_links\tdeck_links\thow_it_plays\ttest\n')
    for p in sorted(out):
        o = out[p]
        w.write('\t'.join(map(str, (p, o['names'], 'yes' if p in edges else 'no', o['rating'], o['score'], o['cards'], o['decks'], o['how']))) + '\t\n')
for f in sorted(fac):
    mine = sorted((e for e in edges if f in e), key=lambda e: -out[e]['score'])
    print(fac[f]['name'], '|', ', '.join(f"{fac[e.replace(f, '', 1)]['name']} {out[e]['rating']}" for e in mine))
