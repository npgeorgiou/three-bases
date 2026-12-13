#!/usr/bin/env python3
"""Step 8.6: the cards of each faction's signature keywords, one faction per file in keyword_cards/<letter>.py.
Run with a faction letter (or none for every faction that has a file): writes keyword_cards.tsv (every faction, for
scripts) and ../keyword_cards-<letter>.md (for Kaptain); then the checks, per faction.
Each card: keyword, name, cost, size, text, its extra effect as WHEN | WHAT | ON WHOM (empty when the card is only the
keyword), the point (the decision a player makes), src (a library card the idea comes from, else 'own'), rule (NEW RULE note),
value (value.py: "gives: body 2 + kill 2 ; pays: cost 2"), stats ("strength|defence", from the budget of summary/09),
fx (its own text's effects for real games, kwtest.js MENU, as JSON; "[]" when the card is only the keyword).
Checks: 12+ cards per keyword, costs 1 to 6 all present, the keyword is in the text, no card text names its own keyword's
product ("the unit my keyword puts"), no two cards with the same WHEN+WHAT+ON WHOM, no WHEN+WHAT on more than 3 cards;
what a card gives is 1 to 2 times what it pays (value.py); no effect at round start; a Place effect uses the unit itself
(its strength, defence or keyword, or "I"), else it is a spell; no picking units by a keyword (tribal); no effect that
writes out another keyword or one the game lacks (MISSING); no rare condition (RARE_IF)."""
import collections, csv, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import value

C1, C2, C3, C4 = '1 cell', 'line of 2', 'line of 3', '2x2'
here = os.path.dirname(os.path.abspath(__file__))
KWS = list(csv.DictReader(open(os.path.join(here, '..', 'keywords.tsv')), delimiter='\t'))
RULES = {r['keyword']: r['rule'] for r in KWS}
NAMES = {r['letter']: r['name'] for r in csv.DictReader(open(os.path.join(here, 'kernel_factions.tsv')), delimiter='\t')}
ALL = '|'.join(RULES)
letters = sys.argv[1:] or sorted(f[0] for f in (os.listdir(os.path.join(here, 'keyword_cards')) if os.path.isdir(os.path.join(here, 'keyword_cards')) else []) if f.endswith('.py'))
D = []


EVENTS = {'an ally dies': r'\ball(y|ies)\b[^.,]*\bd(ie[sd]?|eath)|\bdeath\b', 'I die': r'\bI (die|would die)\b', 'hit': r'hit and surviv', 'draw': r'\bdraws?\b|\bdrawn?\b',
          'carry-over': r'carry-over', 'base': r'base becomes', 'move': r'\bmoves?\b', 'back to hand': r'back to your hand', 'spell': r'spells? targets'}


def events(t):
    return {e for e, rx in EVENTS.items() if re.search(rx, t, re.I)}


# effects that are a keyword the roster or the game lacks: a card that needs one shows a keyword is missing (Kaptain decides)
MISSING = [(r'must attack (me|it|only)', 'makes enemies attack it first: no keyword for that yet, Kaptain decides one'),
           (r'(beyond|rest of)[^.]*(defence|strike|damage)[^.]*behind', 'damage carried into the unit behind: use the keyword for it')]


def load(L):
    rows = []

    def add(kw, cards):
        for r in cards:
            r = list(r) + [''] * (13 - len(r))
            rows.append((L, kw) + tuple(r[:13]))
    exec(open(os.path.join(here, 'keyword_cards', f'{L}.py')).read(), {'add': add, 'C1': C1, 'C2': C2, 'C3': C3, 'C4': C4})
    return rows


def check(L, rows):
    bad = []
    by_kw = collections.defaultdict(list)
    for r in rows:
        _, kw, name, cost, size, text, when, what, whom, point, src, rule, val, stats, fx = r
        by_kw[kw].append(r)
        if kw not in text:
            bad.append(f'{name}: keyword {kw} not in its text')
        if re.search(rf'\b(my|the units? my) ({ALL})\b', text) and 'cards with' not in text:
            bad.append(f'{name}: names what its keyword makes')
        m = re.match(r'^(\d+)\|(\d+)$', stats or '')
        top = [3, 5, 7, 8, 10, 12, 14, 16, 18, 20][cost - 1] - {C1: 0, C2: 1, C3: 2, C4: 3}[size]
        if not m:
            bad.append(f'{name}: stats "{stats}" are not strength|defence')
        elif int(m.group(1)) + int(m.group(2)) >= top:
            bad.append(f'{name}: stats {stats} are the plain budget ({top}) or more: its keyword and text cost stats (summary/09)')
        try:
            json.loads(fx or '[]')
        except ValueError:
            bad.append(f'{name}: fx is not JSON')
        if not point:
            bad.append(f'{name}: no point')
        if re.search(r'of your choice|\bchoose\b', text) and re.search(r'^[^:]*\b(dies|die)\b[^:]*,|round end|When (I|an ally[^,]*) dies?,[^.]*(choice|choose)', text) and not text.split('.')[1:2][0:1] == ['Place']:
            bad.append(f'{name}: a choice where nobody acts')
        if re.search(r'\b(marked?|curse[ds]?|tagged?)\b|when it dies', text):
            bad.append(f'{name}: marks a unit')
        if re.search(r'\b(every|each|all)\b.*\b(combined|total)\b|\b(combined|total)\b.*\b(every|each|all)\b', text):
            bad.append(f'{name}: added-up stats on many units')
        if re.search(r'(in a|in the|in my|in that|in this) lane[^.]*\bcost|\bcost[^.]*\bin (a|the|my|that|this) lane', text, re.I):
            bad.append(f'{name}: a cost that depends on the lane')
        ev_k, ev_c = events(RULES[kw]), events(when + ' ' + text)
        if ev_k & ev_c and re.search(r'gain|give|supply|draw|cheaper|damage|heal|strength|defence|push', what):
            bad.append(f'{name}: pays again for what {kw} already pays for ({", ".join(sorted(ev_k & ev_c))})')
        if re.search(r'^when i die', RULES[kw].lower()) and re.search(rf'with {kw}[^.]*(gain|heal)|(gain|heal)[^.]*with {kw}', text):
            bad.append(f'{name}: keeps alive the units {kw} wants to die')
        bad += [f'{name}: value: {x}' for x in value.card(val)[1]]
        if re.search(r'round start|start of (a|the|each) round', text, re.I):
            bad.append(f'{name}: no effects at round start: they go at round end')
        for m in re.finditer(r'Place: ([^.]*)', text):
            if not re.search(r'\b(I|my|mine)\b', m.group(1)):
                bad.append(f'{name}: its Place effect uses nothing of the unit: a spell')
        if re.search(rf'\bwith ({ALL}|no keywords|no supply)\b', text):
            bad.append(f'{name}: picks units by a keyword or a rare state (tribal or too rare)')
        for rx, why in MISSING:
            if re.search(rx, text, re.I): bad.append(f'{name}: {why}')
        for other, rr in RULES.items():
            ws = re.findall(r"[a-z']+", rr.lower())
            if other != kw and any(' '.join(ws[i:i + 5]) in ' '.join(re.findall(r"[a-z']+", text.lower())) for i in range(len(ws) - 4)):
                bad.append(f'{name}: writes out the keyword {other}: use its name')
        if '1 damage' in text or 'flat' in text:
            bad.append(f'{name}: flat number')
    sig = [r['keyword'] for r in KWS if L in r['signature']]
    for kw in sig:
        if kw not in by_kw:
            bad.append(f'{kw}: no cards')
    for kw, rs in by_kw.items():
        if kw not in sig:
            bad.append(f'{kw}: not a signature keyword of {L}')
        if len(rs) < 12:
            bad.append(f'{kw}: only {len(rs)} cards')
        if {r[3] for r in rs} != {1, 2, 3, 4, 5, 6}:
            bad.append(f'{kw}: costs {sorted({r[3] for r in rs})}')
    w3, w2 = collections.defaultdict(list), collections.defaultdict(list)
    for r in rows:
        if r[6]:
            w3[(r[6], r[7], r[8])].append(r[2])
            w2[(r[6], r[7])].append(r[2])
    bad += [f'same WHEN+WHAT+ON WHOM {k}: {v}' for k, v in w3.items() if len(v) > 1]
    bad += [f'WHEN+WHAT on {len(v)} cards {k}: {v}' for k, v in w2.items() if len(v) > 3]
    return by_kw, sig, bad


def page(L, rows, by_kw, sig):
    out = [f'# {NAMES[L]}: cards for its keywords (step 8.6)',
           'Cost, shape, text and the point of each card. Strength and defence are set when the faction\'s cards are made, after each keyword gets its value (summary/09).',
           'Cards with a rule the game lacks, and the library cards the ideas come from, are listed at the end; the rest is Claude\'s own.', '']
    for kw in sig:
        out.append(f'## {kw}')
        out.append(RULES[kw])
        for r in sorted(by_kw[kw], key=lambda x: (x[3], x[2])):
            out.append(f'- {r[2]}, cost {r[3]}, {r[4]}: {r[5]} Point: {r[9]}')
        out.append('')
    out.append('## Rules the game lacks')
    out += [f'- {r[2]}: {r[11]}' for r in rows if r[11]]
    out.append('')
    out.append('## Ideas from library cards')
    out += [f'- {r[2]}: {r[10]}' for r in rows if r[10] not in ('', 'own')]
    open(os.path.join(here, '..', f'keyword_cards-{L}.md'), 'w').write('\n'.join(out) + '\n')


bad = []
for L in sorted(f[0] for f in (os.listdir(os.path.join(here, 'keyword_cards')) if os.path.isdir(os.path.join(here, 'keyword_cards')) else []) if f.endswith('.py')):
    rows = load(L)
    D.extend(rows)
    if L in letters:
        by_kw, sig, b = check(L, rows)
        page(L, rows, by_kw, sig)
        bad += [f'{L} {x}' for x in b]
        print(L, len(rows), 'cards')
names = [r[2] for r in D]
bad += [f'{n}: name twice' for n in set(names) if names.count(n) > 1]
with open(os.path.join(here, 'keyword_cards.tsv'), 'w') as f:
    f.write('faction\tkeyword\tname\tcost\tsize\ttext\twhen\twhat\ton_whom\tpoint\tsrc\tnew_rule\tvalue\tstats\tfx\n')
    for r in D:
        f.write('\t'.join(str(x) for x in r) + '\n')
print('\n'.join(bad) if bad else 'checks OK')
sys.exit(1 if bad else 0)
