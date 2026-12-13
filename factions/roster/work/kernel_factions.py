"""Step 6 of the roster (factions/steps-1-9-making-the-roster.md says it in plain words; the numbers are here): the factions, from the old ideas and the real factions.
1. Signatures: per real faction, the usable concepts on SIG_CARDS+ of its cards at SIG_LIFT+ times its game's share,
   each with its number of cards out of 100. Never a trigger or a condition; a drawback only for a faction that spends
   its own side (SPENDS, Claude's reading: sacrifice or discard is one of its signatures).
2. Kernel: the KERNEL of its signatures that real cards or decks link with each other most (pairs linked 1.2 times
   chance or more), each concept of STYLE counting as one more link, the most cards above what the game's share would
   give breaking a tie. The kernel is the faction's start; its other signatures are placed like every other concept.
3. The old ideas (old_ideas.py): each full old idea Kaptain kept is a faction from its core of KERNEL (old_ideas.FULL).
4. Which stay (roster): every old-idea faction; then the real factions with KERNEL signatures or more; of two real
   factions that share half or more of the shorter signature list (Claude's reading), the one whose kernel has more cards
   above normal, out of 100 of its cards, stays; a real faction whose kernel shares half or more with an old-idea core
   goes. The rest are added up to KEEP, the least covered first: covered = the most of its kernel concepts one old-idea
   faction holds once the old-idea factions are grown (ties: more cards above normal). Every faction must keep MIN_SIZE
   or more concepts once grown.
5. Placing the other concepts (place): ROUNDS rounds; in each, every usable concept that is not a trigger or a condition,
   in alphabetical order, goes to the faction it fits best that does not have it yet. Fit: the share of the faction's
   current concepts (its kernel and what it took so far) linked with it, the kernel counting KERNEL_COUNTS times; a link:
   real cards link them 1.2 times chance or more, or real decks of one game hold both 1.2 times chance or more. It goes
   only to a faction whose kernel has CUT+ concepts linked with it and where its fit is MIN_FIT or more. A faction has
   no cap; a concept is in at most ROUNDS factions, its cores counted; never in a faction whose NEVER list
   (old_ideas.NEVER) names it. A faction never takes a concept that would make it share more than SHARE_MAX of the smaller one's concepts
   with a faction that has it; the concept then goes to its next best faction. A concept no faction has is listed with
   its reason.
   What a faction is about: its kernel and the concepts placed in it. Each part of an old idea goes whole to the faction it
   fits best by its heart, or by hand (old_ideas.parts).
Then: what of it acts on enemy units (concepts under hurts_enemy in the concept tree; none is flagged), its decks and
design markers (the decks whose cards with what it is about make up DECK_SHARE times their game's average share or
more) and its list (concept_list.Library -> lists/<letter>.tsv: every other concept with its score). Partners are chosen in
step 7 (combo_rate.py).
Names, what each does and their people are Claude's (NAMED, WORLD). Every tie is broken by the concept key in
alphabetical order.
python3 factions/roster/work/kernel_factions.py (from the repo, about a minute; needs links.sqlite) -> kernel_factions.md
(one sheet per faction), kernel_factions.tsv (the numbers; read by make_faction.py and the map) and lists/."""
import collections, csv, glob, itertools, json, math, os, re, string, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, HERE)
SIG_CARDS, SIG_LIFT, KERNEL, FULL = 5, 1.5, 6, 8  # KERNEL: Kaptain; the rest Claude's
MIN_DECKS, DECK_SHARE, DECK_LINK, KEEP, KERNEL_COUNTS, SHARE_MAX = 3, 2, 1.2, 16, 3, 0.3  # KEEP, KERNEL_COUNTS, SHARE_MAX: Kaptain; the rest Claude's
MIN_SIZE = 12  # Claude's
ROUNDS, CUT, MIN_FIT = 3, 2, 0.5  # Kaptain
SPENDS, SPENT = {'sacrifice', 'discard'}, {'sacrifice', 'discard', 'friendly_fire', 'self_destruct'}  # Claude's
EXCLUDED = {('sts1', 'Watcher')}  # real factions that make no faction (Kaptain)
WORLD = ('Veyl, a world of drowned continents, floating islands and storm-rivers, where the peoples fight over the three '
         'Wells that still give water')  # Claude's
NAMED = {  # per faction: (name, what it does, its people in Veyl, the real-world model, never shown); Claude's. An old
    # idea keeps its name and its own "Idea:" line (what it does is left empty here); the people give each of its
    # mechanisms, and of the parts it takes, a reason, and add none.
    ('old idea', 'Blitz'): ('Blitz', '',
        'The Wind Riders: horse clans of the long plains who strike in waves; a squadron charges, strikes and wheels back '
        'behind the next (Fall Back), rides in and strikes the same day (Quick), grows bolder with every blow of the day '
        '(Momentum), rides on through a broken foe (Rampage) and pays its next charge with the loot (Spoils)', 'the Mongol horse squadrons'),
    ('old idea', 'Arcanists'): ('Arcanists', '',
        'The Lantern College: scholars of the drowned towers who write their army in ink. Their apprentices sharpen every '
        'spell read nearby (Spell Power), their wardens grow sturdier with each reading (Attunement), their lecterns make '
        'the next spell cheaper (Focus), a spell read on the heels of another rings louder (Chain) and short verses copy '
        'the next page into the hand (Cantrips). Their towers ring like bells, so every reading is heard twice, and '
        'they copy a spell as easily as a page (Echoes)', 'the scholars of the House of Wisdom in Baghdad'),
    ('old idea', 'Wardens'): ('Wardens', '',
        'The Lockmasters: keepers of the river-locks who decide who passes. They chain a boat at the gate (Bind), strip '
        'its banners (Silence), sink it without a trace (Exile), send it back upstream (Bounce), charge a toll on every '
        'move past their gate (Toll) and question every captain they chain (Interrogate)', 'the Venetian Council of Ten'),
    ('old idea', 'Menders'): ('Menders', '',
        'The Salt Sisters: healers of the tidal flats who will not let their own fall. They tend the front from the dunes '
        'behind (Back-line healers), heal past the wound into new skin (Overheal), drink the strength of what their blades '
        'cut (Lifebond), turn every healing into burning salt on the foe (Mending triggers), stand once more when struck '
        'down (Last Stand), are fed by the pilgrims who come for healing (Pilgrims) and read a great healing as a blessing '
        '(Blessing)', 'the Knights Hospitaller'),
    ('old idea', 'Legion'): ('Legion', '',
        'The Shield Commons: a citizen levy where every household sends a spear. Recruits fill the ranks (Recruit), a full '
        'rank locks shields (Full Row), a deep file braces its front man (Deep Column), every comrade makes the next '
        'braver (Muster), the drums lift a whole line at once (Rally), a full camp is fed by the quartermaster '
        '(Quartermaster) and the roll call is read over a full camp (Roll Call). Every recruit swears an oath to a shield '
        'brother: what one gains the other gains, they share each wound, and the survivor carries the fallen one\'s '
        'strength (Bonds)', 'the Roman citizen legions'),
    ('old idea', 'Bastion'): ('Bastion', '',
        'The Pass Guard: fortress folk who wall the passes to a Well. They drive stakes in the front line (Palisades), '
        'shelter behind them (Screen), pin whoever comes through the gate (Hold), push back with the shield wall itself '
        '(Brace), thicken any wall that holds untouched (Unbroken), are fed by the garrison of each wall (Garrison) and '
        'fortify by drill (Fortify). Their banners stand on the second wall, so the pass stays theirs while the front '
        'wall takes the blows, and they collect a toll for every pass they hold (Dot Brokers)', 'the garrisons of the Great Wall of China'),
    ('old idea', 'Ascendants'): ('Ascendants', '',
        'The Nursery Houses: a people who raise their champions in the sheltered back courts (Nurture), where each '
        'teacher lifts the pupil before them (Mentors). Every fight leaves a scar that makes them stronger (Veteran), at '
        'full height a second name wakes (Ascend), the fallen pass their strength to the next (Inheritance), the back '
        'courts keep the granaries (Granary) and every new name is a lesson (Lesson)', 'the Spartan schools of the agoge'),
    ('old idea', 'Monoliths'): ('Monoliths', '',
        'The Standing Folk: living stone that never moves once it is set (All Immobile). Each stone strikes down its '
        'whole line of sight (Column Reach), holds every foe in its valley still (Lock), grows stronger joined to other '
        'stones (Foundations) and chooses its ground only by where the next stone is raised (Placement as movement); '
        'their quarries feed them (Quarry) and their carvings tell them more where stones stand together (Inscription)',
        'the megalith builders of Carnac'),
    ('old idea', 'Collision'): ('Collision', '',
        'The Ram Crews: siege engineers who fight by shoving. They push in any direction (Shove), smash foes into each '
        'other (Collision) and on into the next (Knock-on), roll rams straight down the lane (Rams), chain their own '
        'engines down (Anchored), strip the wrecks they make (Scavenge) and plan the next push from a good one (Push '
        'draw). Their engines roll on river barges, so they shift their crews to the valley where the fight is and '
        'shove enemy camps into the valley they gave up (Wanderers)', 'the Assyrian siege engineers'),
    ('old idea', 'Thieves'): ('Thieves', '',
        'The Night Market: a guild of spies and pickpockets. They read your hand (Foresight), lift your cards and play '
        'them (Theft), slip into your camp (Infiltrate), leave cursed gifts behind your lines (Burdens) and sell the loot '
        '(Fence)', 'the shinobi of Iga'),
    ('old idea', 'Treasury'): ('Treasury', '',
        'The Counting House: merchant princes who fight with what they saved. Their vaults hold more (Vault), their '
        'guards grow fat on coin left unspent (Hoard), they pay more for the better blade (Surplus), earn interest '
        '(Interest) and then hire giants (Big buys)', 'the Medici bankers of Florence'),
    ('old idea', 'Rotborn'): ('Rotborn', '',
        'The Mire Brood: fungus folk of the drowned forests. Their dead become mounds that still hold the ground '
        '(Remains), new sprouts grow from them (Sprout), their spores spread through the camp (Spreading) and sour the '
        "enemy's soil (Blight); they feed on the mounds to grow (Feeding), their roots draw water from every mound "
        '(Mycelium) and rot gives them knowledge (Decompose)', 'the bog peoples of Iron Age Denmark'),
    ('runeterra', 'Shurima'): ('Wakers',
        'summons units, searches its deck for the card it needs, transforms and upgrades its cards, hides its units and hits several enemies at once',
        'The Sand Wakers: desert folk who wake what the dunes buried. They call sleepers out of the sand, dig up the '
        'one relic they need, wake their warriors into greater forms and hide them under the sand. They build engines '
        'from buried parts and arm their warriors with relics that pass to whoever wins them (Forge)',
        'the kingdom of Kush'),
    ('runeterra', 'Freljord'): ('Frostborn',
        'plays big expensive cards, freezes enemy units so they deal no damage, heals its units every round and grows its supply',
        'The Frostborn: clans of the ice shelves who wait out the storm in their halls, freeze whatever comes at them, '
        'mend in the cold and then march out with giants', 'the Sami reindeer herders'),
    ('gwent', 'Monster'): ('Devourers',
        'sacrifices its own units, multiplies the strength of the rest, banishes enemies and brings the dead back',
        'The Ember Cult: fire-worshippers who feed their own to the furnace for power', 'the sacrifice priests of Tenochtitlan'),
    ('runeterra', 'Targon'): ('Wellkeepers',
        'shields and heals its units, makes them tougher, picks its cards and silences enemy units',
        'The Wellkeepers of Ysh: hill priests who guard the high springs, shield the pilgrims and mend the wounded', 'the Delphic priesthood'),
}
D = json.load(open(os.path.join(HERE, 'deck_scores.json'), encoding='utf-8'))
plain, decks, UNIT = dict(D['plain']), D['decks'], set(D['unit'])
tree, facet = {}, {}
for line in open(os.path.join(ROOT, 'library/concept_tree.txt'), encoding='utf-8'):
    if line.startswith('#') or '|' not in line: continue
    p = [x.strip() for x in line.split('|')]
    tree[p[0]] = [q for q in p[3].split(',') if q]; facet[p[0]] = p[2]; plain.setdefault(p[0], p[1])
usable = {r['concept'] for r in csv.DictReader(open(os.path.join(HERE, 'concepts.tsv'), encoding='utf-8'), delimiter='\t') if r['kind'] == 'usable'}
def under(x):
    out, grew = {x}, True
    while grew:
        grew = False
        for k, ps in tree.items():
            if k not in out and any(p in out for p in ps): out.add(k); grew = True
    return out
drawbacks, hurts = under('drawback'), under('hurts_enemy')
# the play styles Kaptain wants kept: drawing, creating, copying and searching cards, spells, repeats, stealing, silencing, disrupting
STYLE = ({'draw', 'generate_cards', 'copy', 'tutor', 'spell_power', 'repeat_trigger', 'steal', 'silence'} | under('disruption')) & usable
strong, together = {}, {}
for r in csv.DictReader(open(os.path.join(ROOT, 'library/cards_db/roster/concept_links.tsv'), encoding='utf-8'), delimiter='\t'):
    cards, rare, level = float(r['cards'] or 0), float(r['rare'] or 0), float(r['level'] or 0)
    if cards >= 1.2 or (rare >= 3 and level >= 1): strong[frozenset((r['a'], r['b']))] = r['texts']
    together[frozenset((r['a'], r['b']))] = cards
def deck_together():
    """how many times chance real decks hold both concepts, in each game alone, then averaged. A deck holds a concept
    when its share of cards with it is DECK_SHARE times its game's average or more; a pair counts from MIN_DECKS decks"""
    import numpy as np
    cs = sorted(usable); ix = {c: i for i, c in enumerate(cs)}
    M = np.zeros((len(decks), len(cs)))
    for n, d in enumerate(decks):
        tot = sum(d['counts'].values()) or 1
        for c, v in d['counts'].items():
            if c in ix: M[n, ix[c]] = v / tot
    lifts, games, count = (np.zeros((len(cs), len(cs))) for _ in range(3))
    for g in sorted({d['game'] for d in decks}):
        rows = [n for n, d in enumerate(decks) if d['game'] == g]
        avg = M[rows].mean(0); H = ((M[rows] >= DECK_SHARE * avg) & (avg > 0)).astype(float)
        p, both = H.mean(0), H.T @ H
        chance = np.outer(p, p); here = chance > 0
        lifts[here] += both[here] / len(rows) / chance[here]; games[here] += 1; count += both
    lift = lifts / np.maximum(games, 1)
    return {frozenset((cs[i], cs[j])): float(lift[i, j]) for i in range(len(cs)) for j in range(i + 1, len(cs)) if count[i, j] >= MIN_DECKS}
in_decks = deck_together()
def score(times):
    return min(1.0, math.log2(times) / math.log2(FULL)) if times > 1 else 0.0
WHEN = {c for c in usable if facet.get(c) in ('trigger', 'condition')}
def over_half(a, b):
    return len(a & b) > SHARE_MAX * min(len(a), len(b))
HOMELESS = {}  # concept -> why no faction has it (written by place)
def link(a, b):
    """real cards link them 1.2 times chance or more (1), or real decks of one game hold both 1.2 times chance or more (2), or both (3)"""
    k = frozenset((a, b))
    return (together.get(k, 0) >= 1.2) + 2 * (in_decks.get(k, 0) >= DECK_LINK)
def place(fac):
    """step 6.4: ROUNDS rounds; in each, every concept (alphabetical) goes to the faction it fits best that does not have it
    yet. Fit: the share of the faction's current concepts linked with it, its kernel counting KERNEL_COUNTS times (ties by
    the score). Cut: linked with CUT+ of the faction's kernel, and a fit of MIN_FIT or more. A faction with 'frozen' takes nothing. A faction never takes a
    concept that would make it share more than SHARE_MAX of the smaller one's concepts with a faction that has it; the
    concept then goes to its next best faction. -> per faction (added mostly by card links, added mostly by decks, concept -> fit)."""
    n = len(fac)
    have = [list(x['kernel']) + list(x.get('frozen', [])) for x in fac]
    fits = [{} for _ in fac]
    pool = sorted(usable - WHEN)
    def fit(c, i):
        w = [KERNEL_COUNTS if k < KERNEL else 1 for k in range(len(have[i]))]
        return (sum(wk * (link(c, q) > 0) for wk, q in zip(w, have[i])) / sum(w)
                + sum(wk * max(score(together.get(frozenset((c, q)), 0)), score(in_decks.get(frozenset((c, q)), 0))) for wk, q in zip(w, have[i])) / sum(w) / 1000)
    def cut(c, i): return sum(link(c, q) > 0 for q in fac[i]['kernel']) >= CUT
    def shares_ok(c, i):
        mine = set(have[i]) | {c}
        return not any(c in have[j] and over_half(mine, set(have[j])) for j in range(n) if j != i)
    for rnd in range(ROUNDS):
        for c in pool:
            if sum(c in h for h in have) >= ROUNDS: continue  # a concept is in at most ROUNDS factions, cores counted
            cands = sorted(((fit(c, i), -i) for i in range(n) if 'frozen' not in fac[i] and c not in have[i] and c not in fac[i].get('never', ()) and cut(c, i)), reverse=True)
            ok = next(((f, -i) for f, i in cands if f >= MIN_FIT and shares_ok(c, -i)), None)
            if not ok: continue
            f, i = ok
            have[i].append(c); fits[i][c] = f
    HOMELESS.clear()
    for c in pool:
        if any(c in h for h in have): continue
        best = max(sum(link(c, q) > 0 for q in x['kernel']) for x in fac)
        half = any(fit(c, i) >= MIN_FIT for i in range(n) if cut(c, i))
        HOMELESS[c] = (f'it links with at most {best} of any faction\'s 6 kernel concepts' if best < CUT
                       else 'it links with under half of the concepts of every faction it could join' if not half
                       else 'every faction it fits shares too many concepts with another')
    out = []
    for i, x in enumerate(fac):
        added = [c for c in have[i] if c in fits[i]]
        cards = lambda c: sum(link(c, q) & 1 for q in have[i]) >= sum(link(c, q) >> 1 for q in have[i])
        out.append(([c for c in added if cards(c)], [c for c in added if not cards(c)], fits[i]))
    return out
def linked(a, b): return a != b and frozenset((a, b)) in strong

def signatures(f):
    """a real faction's signature concepts -> cards above what its game's share would give"""
    n, game_n = f['cards'], D['game_cards'][f['game']]
    out = {}
    for c, v in f['counts'].items():
        share = D['game_counts'][f['game']].get(c, 0) / game_n
        if c in usable and facet.get(c) not in ('trigger', 'condition') and v >= SIG_CARDS and v / n >= SIG_LIFT * share:
            out[c] = v - share * n
    if not SPENDS & set(out): return {c: v for c, v in out.items() if c not in drawbacks}
    return {c: v for c, v in out.items() if c not in drawbacks or c in SPENT}

def real_factions():
    """the real factions with KERNEL signatures or more, each with its kernel; of two twins the stronger (steps 1, 2, 4)"""
    all_ = []
    for f in D['factions']:
        if (f['game'], f['faction']) in EXCLUDED: continue
        above = signatures(f)
        if len(above) < KERNEL: continue
        tied = lambda k: sum(linked(p, q) or in_decks.get(frozenset((p, q)), 0) >= DECK_LINK for p, q in itertools.combinations(k, 2))
        kernel = list(max(itertools.combinations(sorted(above), KERNEL), key=lambda k: (tied(k) + sum(c in STYLE for c in k), sum(above[c] for c in k), k)))
        kernel.sort(key=lambda c: (-above[c], c))
        rest = sorted((c for c in above if c not in kernel), key=lambda c: (-above[c], c))
        all_.append({'source': (f['game'], f['faction']), 'kernel': kernel,
                     'sigs': {c: round(100 * f['counts'][c] / f['cards']) for c in kernel + rest},
                     'above': 100 * sum(above[c] for c in kernel) / f['cards']})
    stay, dropped = [], []
    for x in sorted(all_, key=lambda x: (-x['above'], x['source'])):
        twin = next((y for y in stay if 2 * len(set(x['sigs']) & set(y['sigs'])) >= min(len(x['sigs']), len(y['sigs']))), None)
        if twin: dropped.append((x, twin))
        else: stay.append(x)
    return stay, dropped

def kernel_decks(k):
    """the decks whose cards with the concepts k make up DECK_SHARE times the share its game's decks average or more"""
    k, share = set(k), {}
    for n, d in enumerate(decks):
        tot = sum(d['counts'].values())
        share[n] = sum(v for c, v in d['counts'].items() if c in k) / tot if tot else 0
    avg = collections.defaultdict(list)
    for n, d in enumerate(decks): avg[d['game']].append(share[n])
    avg = {g: sum(v) / len(v) for g, v in avg.items()}
    return [n for n, d in enumerate(decks) if avg[d['game']] and share[n] >= DECK_SHARE * avg[d['game']]]
def markers_of(ds):
    """design markers: what the decks ds are like against all decks of their games (step 3), times as much"""
    gs, out = {decks[n]['game'] for n in ds}, {}
    for key in D['markers']:
        here = [decks[n]['marks'][key] for n in ds if key in decks[n]['marks']]
        every = [d['marks'][key] for d in decks if d['game'] in gs and key in d['marks']]
        if len(here) >= 5 and sum(every) and (sum(here) / len(here)) / (sum(every) / len(every)) >= D['mark_fit']:
            out[key] = round((sum(here) / len(here)) / (sum(every) / len(every)), 1)
    return out
name = lambda c: re.sub(r' \([^)]*\)', '', plain.get(c, c))  # plain name, nothing in brackets
def sheet(title, does, theme, groups, enemy, markers):
    """one faction's page for Kaptain: a header per part, every item a list, plain names. groups: (header, lines)"""
    page = [f'## {title}', '']
    if does: page += [f'{does[0].upper() + does[1:]}.', '']
    if theme: page += ['### Who they are', '', f'{theme}.', '']
    for header, lines in groups:
        page += [f'### {header}', ''] + ([f'- {t}' for t in lines] or ['- nothing']) + ['']
    page += ['### What of it acts on enemy units', ''] + ([f'- {name(c)}' for c in enemy] or ['- nothing: design must give it a way'])
    page += ['', '### Deck style: what its decks are like', ''] + ([f"- {D['markers'][k]}" for k in markers] or ['- nothing stands out'])
    return page + ['']

def roster():
    """step 4: the old-idea factions, then the real factions least covered by them, up to KEEP -> factions, dropped"""
    import old_ideas
    old = [{'source': ('old idea', i), 'kernel': h + a, 'sigs': {}, 'above': 0, 'old': i} for i, (h, a) in old_ideas.FULL.items()]
    for x, (bycards, bydecks, _) in zip(old, place(old)): x['grown'] = list(x['kernel']) + bycards + bydecks
    reals, dropped = real_factions()
    twin = lambda r: next((o for o in old if 2 * len(set(r['kernel']) & set(o['kernel'])) >= KERNEL), None)
    cover = lambda r: max(len(set(r['kernel']) & set(o['grown'])) for o in old)
    cands = []
    for r in reals:
        if twin(r): dropped.append((r, twin(r)))
        else: cands.append(r)
    cands.sort(key=lambda r: (cover(r), -r['above'], r['source']))
    chosen = old + cands[:KEEP - len(old)]
    for x in chosen: x['never'] = old_ideas.NEVER.get(x.get('old') or NAMED.get(x['source'], ('',))[0], {})
    dropped += [(r, None) for r in cands[KEEP - len(old):]]
    many = {c: n for c, n in collections.Counter(c for x in chosen for c in x['kernel']).items() if n > ROUNDS}
    if many: print('WARNING: in more than', ROUNDS, 'cores:', many)
    return chosen, dropped

def run():
    """step 6 for the roster: what each faction is about, its list, the pages"""
    import concept_list
    lib = concept_list.Library()
    import old_ideas
    fac, dropped = roster()
    for x, (bycards, bydecks, _) in zip(fac, place(fac)):
        x['bycards'], x['bydecks'], x['about'] = bycards, bydecks, list(x['kernel']) + bycards + bydecks
    small = [x['source'] for x in fac if len(x['about']) < MIN_SIZE]
    if small: print('WARNING: under', MIN_SIZE, 'concepts:', small)
    os.makedirs(os.path.join(HERE, 'lists'), exist_ok=True)
    for old in glob.glob(os.path.join(HERE, 'lists', '*.tsv')): os.remove(old)
    for i, x in enumerate(fac):
        x['letter'] = string.ascii_uppercase[i]
        x['name'], x['does'], x['theme'], _ = NAMED.get(x['source'], (' / '.join(name(c) for c in x['kernel'][:2]), '', '', ''))
        if x.get('old') and not x['does']: x['does'] = old_ideas.idea_line(x['old'])
        x['measure'] = old_ideas.measure(x['about'])
        ds = kernel_decks(x['about'])
        x['ndecks'], x['markers'] = len(ds), markers_of(ds)
        x['enemy'] = [c for c in x['about'] if c in hurts]
        with open(os.path.join(HERE, 'lists', x['letter'] + '.tsv'), 'w', encoding='utf-8') as w:
            w.write('concept\tscore\tlevel\tgames\n')
            for k, (sc, lv, gm) in sorted(lib.scores(x['about']).items(), key=lambda t: (-t[1][0], t[0])): w.write(f'{k}\t{sc}\t{lv}\t{gm}\n')
    taken = old_ideas.parts(fac)
    for x in fac: x['parts'] = [p for p, (y, _) in taken.items() if y is x]
    for x in fac:  # the people give every mechanism of its old idea, and every part it takes, a reason
        miss = [m[1] for m in old_ideas.MECHS if m[0] == x.get('old') and f'({m[1]})' not in x['theme']] + [p for p in x['parts'] if f'({p})' not in x['theme']]
        if miss: print('WARNING:', x['name'], 'has no reason in its people for', miss)
    with open(os.path.join(HERE, 'kernel_factions.tsv'), 'w', encoding='utf-8') as w:
        w.write('letter\tname\tsource\tdoes\ttheme\tkernel\tsignatures\tadded\tenemy\tdecks\tmarkers\tparts\tpairs_cards\tpairs_decks\treal_decks\n')
        for i, x in enumerate(fac):
            w.write('\t'.join([x['letter'], x['name'], ': '.join(x['source']), x['does'], x['theme'], ','.join(x['kernel']),
                               ','.join(f'{c}:{x["sigs"][c]}' if c in x['sigs'] else c for c in x['kernel']), ','.join(x['bycards'] + x['bydecks']), ','.join(x['enemy']),
                               str(x['ndecks']), ','.join(f'{k}:{v}' for k, v in x['markers'].items()), ','.join(x['parts']),
                               f"{x['measure']['cards']:.2f}", f"{x['measure']['decks']:.2f}", str(x['measure']['real_decks'])]) + '\n')
    page = ['# The factions', '', f'The world: {WORLD}.', '']
    for i, x in enumerate(fac):
        cards = lambda c: f"{name(c)}: {x['sigs'][c]} of 100 cards" if c in x['sigs'] else name(c)
        mech = lambda i: [f'{m[1]}: {m[2]}' + ('. NEW RULE' if m[4] else '') for m in old_ideas.MECHS if m[0] == i]
        page += sheet(x['name'], x['does'], x['theme'],
                      [('Made from', [f"the old idea {x['old']}" if x.get('old') else f"the real faction {x['source'][1]} ({x['source'][0]})"])]
                      + ([('Mechanisms of the old idea', mech(x['old']))] if x.get('old') else [])
                      + [(f'Mechanisms of the old idea {p}, taken whole', mech(p)) for p in x['parts']] +
                      [('Kernel', [cards(c) for c in x['kernel']]),
                       ('Placed, linked mostly by real cards', [name(c) for c in x['bycards']]),
                       ('Placed, linked mostly by real decks', [name(c) for c in x['bydecks']]),
                       ('Never, its idea has no reason for it', [f'{name(c)}: {why}' for c, why in x['never'].items()])],
                      x['enemy'], x['markers'])
    page += ['## Concepts no faction has', '']
    for why in sorted(set(HOMELESS.values())):
        page += [f'Because {why}:', ''] + [f'- {name(c)}' for c in sorted(HOMELESS) if HOMELESS[c] == why] + ['']
    open(os.path.join(HERE, 'kernel_factions.md'), 'w', encoding='utf-8').write('\n'.join(page) + '\n')
    for x, y in dropped: print('dropped:', x['source'], '(shares with %s)' % (y['source'],) if y else '(not chosen)')
    for p, (y, why) in taken.items(): print('part', p, '->', y['name'] if y else None, '|', why)
    for i, x in enumerate(fac):
        print(x['letter'], x['source'], 'decks', x['ndecks'], 'K', x['kernel'], 'sigs+', [c for c in x['sigs'] if c not in x['kernel']],
              'cards', x['bycards'], 'decks', x['bydecks'], 'enemy', len(x['enemy']))


if __name__ == '__main__':
    run()
