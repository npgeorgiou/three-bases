"""step 7: rates every two factions' combo on this board -> ../combos.tsv. Reads the links from combo_numbers.py.
Numbers (Claude's rule): from the strong card links between everything the two factions are about (kernel, signatures and added concepts):
  S = links that set off or feed (1 each) + links that only make a card stronger (0.5 if 3+ times chance, else 0.25);
  Only links seen in 2+ games count.
  B = links whose two sides are each on 10+ cards (an added concept has no card count yet, so it counts in S only).
  STRONG: S 10+ and B 3+.  OK: S 4+ and B 1+.  WEAK: less.  NONE: no link.  AGAINST: one's kernel harms the other's (read by hand).
The rating is the numbers only; how each combo plays on the board is walked through in step 8 (each faction's game plan).
how_it_plays: the three strongest links, in the library's words.
python3 factions/roster/work/combo_rate.py"""
import csv, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
import combo_numbers
rows = combo_numbers.rows()
fac = {r['letter']: r for r in csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t')}
def n(s): return int(s.rstrip('K')) if s != 'added' else 0
def sc(r): x = r['cards_x_chance']; return float(x) if x[0] != 'r' else float(x[4:])
LOWER = {}  # board downgrades (none: the board reasoning is done in step 8, on each faction's game plan)
def how(rs):
    top = sorted(rs, key=lambda r: -(sc(r) * max(1, min(n(r['p_cards']) or 10, n(r['q_cards']) or 10)) ** 0.5))[:3]
    return ' | '.join(f"{r['p_concept']} ({r['p_cards']}) -> {r['q_concept']} ({r['q_cards']}): "
                      + r['text'].split(': ', 1)[-1].replace('{A}', r['p_concept']).replace('{B}', r['q_concept'])
                      + f", {r['cards_x_chance']} times chance, {r['games']} games" for r in top)
by = collections.defaultdict(list)
for r in rows: by[r['pair']].append(r)
RANK = ['WEAK', 'OK', 'STRONG']
out = []
for pr in sorted(a + b for a in fac for b in fac if a < b):
    rs = [r for r in by.get(pr, []) if int(r['games']) >= 2]  # a link seen in one game alone may be chance
    S = sum(1 if r['text'].split(':')[0] != 'stronger' else (0.5 if sc(r) >= 3 else 0.25) for r in rs)
    known = [r for r in rs if n(r['p_cards']) and n(r['q_cards'])]
    B = sum(1 for r in known if min(n(r['p_cards']), n(r['q_cards'])) >= 10)
    rate = 'STRONG' if S >= 10 and B >= 3 else 'OK' if S >= 4 and B >= 1 else 'WEAK' if rs else 'NONE'
    if pr in LOWER and rate in ('STRONG', 'OK'): rate = RANK[RANK.index(rate) - 1]
    listed = fac[pr[0]]['partners'].count(pr[1] + ':') or fac[pr[1]]['partners'].count(pr[0] + ':')
    top = max(rs, key=lambda r: (sc(r) * max(1, min(n(r['p_cards']) or 10, n(r['q_cards']) or 10)) ** 0.5), default=None)
    topt = f"{top['p_concept']} ({top['p_cards']}) -> {top['q_concept']} ({top['q_cards']}), {top['cards_x_chance']} times chance, {top['games']} games" if top else ''
    out.append((pr, fac[pr[0]]['name'] + ' + ' + fac[pr[1]]['name'], 'partner' if listed else 'other', rate, round(S, 1), B, topt, how(rs)))
with open(os.path.join(HERE, '..', 'combos.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tfactions\tpartner\trating\tlinks\tbig_links\tstrongest_link\thow_it_plays\tlowered\ttest\n')
    for o in out: w.write('\t'.join(map(str, o)) + '\t' + LOWER.get(o[0], '') + '\t\n')
allc = collections.defaultdict(list)
for o in out:
    for f in o[0]: allc[f].append((o[3], o[0], o[2]))
for f in sorted(allc):
    good = [(p, t) for r_, p, t in sorted(allc[f]) if r_ in ('STRONG', 'OK')]
    print(f, fac[f]['name'], '| partners rated STRONG/OK:', sum(t == 'partner' for _, t in good), 'of', sum(t == 'partner' for _, _, t in allc[f]), '| all good pairs:', ' '.join(p + ('*' if t == 'partner' else '') for p, t in good))
