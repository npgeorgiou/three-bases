"""Step 7: every two factions' combo rated, and each faction's partners -> ../combos.tsv. Links from combo_numbers.py,
only those seen in 2+ games (Claude's rule):
  S = links that set off or feed a card (1 each) + links that only make a card stronger (0.5 if 3+ times chance, else 0.25);
  B = links whose two sides are each on 10+ cards out of 100 (a placed concept has no card count yet, so it counts in S only;
      an old idea's core concept counts as 10+, since the faction is built on it).
  STRONG: S 10+ and B 3+.  OK: S 4+ and B 1+.  WEAK: less.  NONE: no link.
Partners (Kaptain: 5 per faction): each faction's 5 best pairs, STRONG before OK before WEAK, then the higher S, then B;
only STRONG or OK pairs count as good. A pair is a partner when either faction picks it.
how_it_plays: the three strongest links, in the library's words; how each combo plays on the board is walked through in
step 8 (each faction's game plan).
python3 factions/roster/work/combo_rate.py"""
import csv, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
import combo_numbers
rows = combo_numbers.rows()
fac = {r['letter']: r for r in csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t')}
def n(s): return 10 if s == 'core' else 0 if s == 'added' else int(s.rstrip('K'))  # an old idea's core counts as 10+ cards (Claude's)
def sc(r): x = r['cards_x_chance']; return float(x) if x[0] != 'r' else float(x[4:])
def how(rs):
    top = sorted(rs, key=lambda r: -(sc(r) * max(1, min(n(r['p_cards']) or 10, n(r['q_cards']) or 10)) ** 0.5))[:3]
    return ' | '.join(f"{r['p_concept']} ({r['p_cards']}) -> {r['q_concept']} ({r['q_cards']}): "
                      + r['text'].split(': ', 1)[-1].replace('{A}', r['p_concept']).replace('{B}', r['q_concept'])
                      + f", {r['cards_x_chance']} times chance, {r['games']} games" for r in top)
by = collections.defaultdict(list)
for r in rows: by[r['pair']].append(r)
RANK = ['NONE', 'WEAK', 'OK', 'STRONG']
out = []
for pr in sorted(a + b for a in fac for b in fac if a < b):
    rs = [r for r in by.get(pr, []) if int(r['games']) >= 2]  # a link seen in one game alone may be chance
    S = sum(1 if r['text'].split(':')[0] != 'stronger' else (0.5 if sc(r) >= 3 else 0.25) for r in rs)
    known = [r for r in rs if n(r['p_cards']) and n(r['q_cards'])]
    B = sum(1 for r in known if min(n(r['p_cards']), n(r['q_cards'])) >= 10)
    rate = 'STRONG' if S >= 10 and B >= 3 else 'OK' if S >= 4 and B >= 1 else 'WEAK' if rs else 'NONE'
    top = max(rs, key=lambda r: (sc(r) * max(1, min(n(r['p_cards']) or 10, n(r['q_cards']) or 10)) ** 0.5), default=None)
    topt = f"{top['p_concept']} ({top['p_cards']}) -> {top['q_concept']} ({top['q_cards']}), {top['cards_x_chance']} times chance, {top['games']} games" if top else ''
    out.append((pr, fac[pr[0]]['name'] + ' + ' + fac[pr[1]]['name'], None, rate, round(S, 1), B, topt, how(rs)))
best = {}
for f in fac:
    mine = sorted((o for o in out if f in o[0]), key=lambda o: (-RANK.index(o[3]) if o[3] in RANK else 1, -o[4], -o[5], o[0]))
    best[f] = [o[0] for o in mine[:5]]
picked = {p for v in best.values() for p in v}
with open(os.path.join(HERE, '..', 'combos.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tfactions\tpartner\trating\tlinks\tbig_links\tstrongest_link\thow_it_plays\ttest\n')
    for o in out: w.write('\t'.join(map(str, (o[0], o[1], 'yes' if o[0] in picked else 'no') + o[3:])) + '\t\n')
for f in sorted(best):
    good = [p for p in best[f] if next(o[3] for o in out if o[0] == p) in ('STRONG', 'OK')]
    print(fac[f]['name'], '| partners:', ', '.join(fac[p.replace(f, '', 1)]['name'] for p in best[f]), '|', len(good), 'of 5 STRONG or OK')
