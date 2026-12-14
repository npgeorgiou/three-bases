"""Step 8.5: checks ../keywords.tsv against the factions' synergies (synergies.tsv). Prints problems, or OK.
Checks: every faction has 2 or more signature keywords that are no other faction's signature; a keyword's signature
factions are exactly the factions with its synergy; every faction that carries it a little has one of its two concepts
while the other is among the TOP concepts of its list (keywords_make.py); its sources come from 2+ games; a rule that adds supply stops at 12; a rule the game lacks is marked NEW RULE; no words that break the
game's rules; no keyword of a forbidden kind (FORBID); every keyword says what it pays, what it gets, what three copies do over
three rounds and what the enemy loses. The game plans (plans.tsv, ../steps-7-9-partners-and-keywords.md 8.3): every faction is home of exactly 3
keywords; each does 2 or more of the jobs take, hold, remove; its 3 differ in moment and in jobs; one of its 3 is at a moment
no change of round or of control (MOMENTS_BANNED), at most one gives stats; its value line passes value.py (what it gives over a unit's life is 1 to 2 times its
budget). Run with "8.3" after step 8.3 (skips step 8.4's strength or defence for "+1 stat"); with no argument after 8.4."""
import csv, collections, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import value
STEP_83 = sys.argv[1:] == ['8.3']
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
    (r'equal to my supply|gains my supply|my supply as', 'a unit\'s supply is its cost, never the size of an effect: use strength, defence, a count, the lane\'s supply or carry-over'),
    (r'the first time|first time each|once per round|once a round', 'a keyword acts every time its moment happens: size it with a small fixed amount instead'),
    (r'doubles?\b', 'doubling: a keyword gives a fixed, small amount each time'),
    (r'^(when one of your spells targets me|when your carry-over gains)[^.]*(each ally|touching|beside)', 'two things must happen: when the moment needs another card of mine, the effect lands on the unit itself'),
    (r'gains? \+\d+ (strength|defence)', 'a growing keyword says "+1 stat"; step 8.4 sets strength or defence for each faction'),
    (r'less each time|cost \d+ less (for each|each)', 'a cost that falls by a lasting amount each time makes the card free in a few rounds (baseline: supply is left unspent almost every round)'),
    (r'(while|if) your carry-over is full', 'carry-over is full almost always from round 5 on (baseline): a condition that asks for nothing'),
    (r'touching', '"touching" is no game word: adjacent, I can reach, facing, beside me in my row'),
    (r'my first attack', 'a unit attacks once a round: no first-time words'),
    (r'\bwhen i move\b(?! to another cell)', 'turning in place is a move: say "when I move to another cell"'),
    (r'(in a|in the|in my|in that|in this) lane[^.]*\bcost|\bcost[^.]*\bin (a|the|my|that|this) lane', 'a cost is printed on the card: it never depends on the lane'),
    (r'round start|start of (a|the|each) round', 'no effects at round start: they go at round end'),
    (r'^when i.m placed, (?![^.]*\b(i|my|mine|me)\b[^.]*\b(strength|defence|supply|gain|strike|heal)\b)(?![^.]*\bi (gain|strike|heal|move|go|take)\b)', 'a placed effect that uses nothing of the unit (its strength, defence, supply, or itself) is a spell'),
    (r'(lose|loses) (my|its) last shield', 'losing the last shield is dying: say "when I die"'),
    (r'(a|put) 1\|1 [a-z]+[^.]*(base|round)', 'a 1|1 put on the board by a base change or the round changes nothing'),
]
# Kaptain's cases: each rule must be caught by FORBID
CASES = ["When I die, each of my cells gets a Husk: 0 strength, defence equal to my strength, no supply.",
         "Place: you may kill an ally touching me. Each enemy in my column takes damage equal to that ally's defence.",
         "At round end, if I'm in the back row, discard your cheapest card and draw 1.",
         "When the enemy passes and holds no Junk, he gets a Junk card: it can't be played and leaves his hand at the end of the next round.",
         "At round end, the first time I have died, I come back to my cells if they are empty.",
         "When I lose my last shield, each ally touching me gains a shield.",
         "When one of your spells targets me, each ally touching me gains +1 defence.",
         "When your carry-over gains supply, each ally touching me heals all damage.",
         "While I'm in your hand, I cost 1 less each time your carry-over gains supply.",
         "While your carry-over is full, I cost 2 less.",
         "In a lane where an ally of yours died this round, I cost 2 less, never below 1.",
         "In a lane where your allies died this round, I cost 1 less for each of them.",
         "When I kill an enemy, each enemy touching it takes damage equal to my supply.",
         "The first time I go back to your hand, my strength doubles.",
         "At round start, after supply is given, I die.",
         "When I'm placed, the enemy facing me loses all its keywords and text.",
         "The first time each round my lane's base becomes yours, a 1|1 Hatchling that gives no supply is put in a free cell of my camp."]
for c in CASES: assert any(re.search(rx, c.lower()) for rx, _ in FORBID), 'FORBID misses: ' + c
BAD = ['move first', 'strikes first', 'placed at round end', 'player', 'random', 'another lane', 'nexus', 'hero']
NEW = {'from your discard pile': 'placing from the discard pile'}
MOMENTS_BANNED = {'round end', 'round start', 'carry-over is gained', 'carry-over is spent', 'a base changes owner', 'a player passes'}
# moments that must each be the moment of at least one keyword, so the keywords are not mostly hits
MOMENTS_WANTED = {'a spell of mine targets my unit', 'a card is drawn'}
# a keyword that deals damage or strikes: at most HITS of all, at most 2 of a faction's 3
HIT = re.compile(r'takes? (\d+ )?damage|deals? (\d+ )?damage|strikes?\b|\battack (in|this)')
assert HIT.search('the unit that hit me takes 2 damage.'), 'a number between the verb and damage is still a hit'
HITS = 10
STATS = re.compile(r'\+\d+ stat')
ROUNDWORDS = re.compile(r'round (end|start)|carry-over|\bpass|base becomes')
# moments that come about once every few rounds in one lane (baseline): their effect must be worth a cost-2 card
RARE = {'a base changes owner', 'a unit returns to hand', 'a spell of mine targets my unit', 'carry-over is spent'}
SMALL = re.compile(r'\+1 stat|gains 1 supply|\b1 supply\b')
assert SMALL.search("when my lane's base becomes yours, my lane gains 1 supply, up to 12.")
JOBS = {'take', 'hold', 'remove'}
bad, own = [], collections.Counter()
KW_NAMES = [r['keyword'] for r in csv.DictReader(open(os.path.join(H, '..', 'keywords.tsv')), delimiter='\t')]
home = collections.defaultdict(list)
rules = {}
sigof = {}
for r in csv.DictReader(open(os.path.join(H, '..', 'keywords.tsv')), delimiter='\t'):
    k, sig, little, rule = r['keyword'], r['signature'], r['a_little'], r['rule'].lower()
    rules[k] = rule
    sigof[k] = sig
    jobs = set(r['jobs'].split(','))
    if r['moment'] in MOMENTS_BANNED or ROUNDWORDS.search(rule): bad.append(f'{k}: acts at a change of round or of control ({r["moment"]})')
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
    if ' stat' in rule and not STEP_83:
        got = {x.split()[0]: x.split()[1] for x in r.get('stat', '').split(', ') if x}
        for L in sig + little:
            if got.get(L) not in ('strength', 'defence'): bad.append(f'{k}: "+1 stat" has no strength or defence set for {L}')
    if r['moment'] in RARE and SMALL.search(rule) and 'for each' not in rule: bad.append(f'{k}: a fixed +1 at a moment that comes about once every few rounds: worth a cost-2 card at least')
    names = [x for x in KW_NAMES if x != r['keyword']]
    if any(re.search(rf'\bwith {re.escape(x.lower())}\b', rule) for x in names + [r['keyword']]): bad.append(f'{k}: picks units by a keyword (tribal)')
    try:
        fx = json.loads(r.get('fx') or 'null')
        if not isinstance(fx, list) or not fx: bad.append(f'{k}: no effects for real games (fx): add them, or a menu entry in kwtest.js')
    except ValueError:
        bad.append(f'{k}: fx is not JSON')
    _, vb = value.keyword(r.get('value', ''), r['moment'])
    bad += [f'{k}: value: {x}' for x in vb]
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
    if sum(1 for k, _, _ in h if STATS.search(rules[k])) > 1: bad.append(f'{L}: more than one of its keywords gives stats')
hits = [(k, L) for L, h in home.items() for k, m, j in h if HIT.search(rules[k])]
if len(hits) > HITS: bad.append(f'{len(hits)} keywords deal damage or strike, at most {HITS}: ' + ', '.join(k for k, _ in hits))
for L, n in collections.Counter(L for _, L in hits).items(): (n > 2) and bad.append(f'{L}: {n} of its keywords deal damage or strike, at most 2')
for L in sorted(letters):
    n = [k for k, sg in sigof.items() if L in sg and HIT.search(rules[k])]
    if len(n) > 2: bad.append(f'{L}: carries {len(n)} hitting keywords as signature ({", ".join(n)}), at most 2')
for m in sorted(MOMENTS_WANTED - {m for h in home.values() for _, m, _ in h}): bad.append(f'no keyword at the moment "{m}"')
for L in sorted(letters): (own[L] < 2) and bad.append(f'{L}: {own[L]} signature keyword(s) no other faction has as signature, 2 or more wanted')
print('\n'.join(bad) if bad else 'OK')
