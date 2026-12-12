"""Step 8.5: checks ../keywords.tsv against the factions' synergies (synergies.tsv). Prints problems, or OK.
Checks: every faction has 2 or more signature keywords that are no other faction's signature; a keyword's signature
factions are exactly the factions with its synergy; every faction that carries it a little has one of its two concepts
while the other is among the TOP concepts of its list (keywords_make.py); its sources come from 2+ games; a rule that adds supply stops at 12; a rule the game lacks is marked NEW RULE; no words that break the
game's rules; no keyword of a forbidden kind (FORBID); every keyword says what it pays, what it gets, what three copies do over
three rounds and what the enemy loses. The game plans (plans.tsv, ../steps-1-9-making-all-12-factions.md 8.3): every faction is home of exactly 3
keywords; each does 2 or more of the jobs take, hold, remove; its 3 differ in moment and in jobs; one of its 3 is at a moment
only this game has (MOMENTS_OWN)."""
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
# kinds of keyword that are too strong or do nothing (mistakes-to-avoid.md, "The keywords"), each a pattern on the rule
FORBID = [
    (r'come(s)? back|back to (my|its|their) cells|from the discard pile|returns? to the grid', 'brings a dead unit back: only spells and single units do that'),
    (r'(when|if) i (die|would die|leave)[^.]*(strength|defence) equal to my', 'leaves behind a unit with the dead unit\'s stats: what is left must be far weaker'),
    (r'(kill|give up|destroy)s? an ally[^.]*\. (each|every|all) ', 'turns a used-up ally into damage on several enemies: more back than was paid'),
    (r'(each|every|all) (enem(y|ies)|units?)[^.]*equal to (that|the) ally', 'damage on several units from one used-up ally: more back than was paid'),
    (r'(round (start|end)|each round|every round)[^.]*\bdraw', 'draws every round: three copies empty the deck'),
    (r'(round (start|end)|each round|every round)[^.]*\bdiscard', 'discards every round: three copies empty the hand'),
    (r"can't be played|leaves (his|your|the enemy's) hand", 'a card for the enemy that can\'t be played only fills a place in his hand: a Junk card must cost him something when he holds or plays it'),
]
# Kaptain's cases: each rule must be caught by FORBID
CASES = ["When I die, each of my cells gets a Husk: 0 strength, defence equal to my strength, no supply.",
         "Place: you may kill an ally touching me. Each enemy in my column takes damage equal to that ally's defence.",
         "At round end, if I'm in the back row, discard your cheapest card and draw 1.",
         "When the enemy passes and holds no Junk, he gets a Junk card: it can't be played and leaves his hand at the end of the next round.",
         "At round end, the first time I have died, I come back to my cells if they are empty."]
for c in CASES: assert any(re.search(rx, c.lower()) for rx, _ in FORBID), 'FORBID misses: ' + c
BAD = ['move first', 'strikes first', 'placed at round end', 'player', 'random', 'another lane', 'nexus', 'hero']
NEW = {'from your discard pile': 'placing from the discard pile'}
MOMENTS_OWN = {'round start', 'round end', 'a base changes owner', 'a player passes'}
JOBS = {'take', 'hold', 'remove'}
bad, own = [], collections.Counter()
home = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(H, '..', 'keywords.tsv')), delimiter='\t'):
    k, sig, little, rule = r['keyword'], r['signature'], r['a_little'], r['rule'].lower()
    jobs = set(r['jobs'].split(','))
    if len(jobs & JOBS) < 2 or jobs - JOBS: bad.append(f'{k}: jobs "{r["jobs"]}", 2 or more of take, hold, remove wanted')
    for L in r['home']:
        home[L].append((k, r['moment'], frozenset(jobs)))
        if L not in sig: bad.append(f'{k}: home {L} does not carry it as signature')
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
    for rx, why in FORBID:
        if re.search(rx, rule): bad.append(f'{k}: {why}')
    for f in ('pays', 'gets', 'three_copies', 'enemy_loses'):
        if not r.get(f, '').strip(): bad.append(f'{k}: "{f}" is empty')
    for w in BAD:
        if w in rule: bad.append(f'{k}: "{w}" breaks the game\'s rules')
    for w, what in NEW.items():
        if w in rule and not r['new_rule'].startswith('NEW RULE'): bad.append(f'{k}: needs NEW RULE ({what})')
for L in sorted(letters):
    h = home[L]
    if len(h) != 3: bad.append(f'{L}: home of {len(h)} keywords, 3 wanted')
    if len({m for _, m, _ in h}) < len(h): bad.append(f'{L}: two of its keywords share a moment')
    if len({j for _, _, j in h}) < len(h): bad.append(f'{L}: two of its keywords do the same jobs')
    if not any(m in MOMENTS_OWN for _, m, _ in h): bad.append(f'{L}: none of its keywords is at a moment only this game has')
for L in sorted(letters): (own[L] < 2) and bad.append(f'{L}: {own[L]} signature keyword(s) no other faction has as signature, 2 or more wanted')
print('\n'.join(bad) if bad else 'OK')
