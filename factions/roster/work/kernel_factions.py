"""Step 6 of the roster (factions/START_DESIGN-1-roster.md, which has every rule): the factions, from the real factions.
1. Signatures: per real faction, the usable concepts on SIG_CARDS+ of its cards at SIG_LIFT+ times its game's share,
   each with its number of cards out of 100. Never a trigger or a condition; a drawback only for a faction that spends
   its own side (SPENDS, Claude's reading: sacrifice or discard is one of its signatures).
2. Kernel: the KERNEL of its signatures that real cards or decks link with each other most (pairs linked 1.2 times
   chance or more), each concept of STYLE counting as one more link, the most cards above what the game's share would
   give breaking a tie. The kernel is the faction's start; its other signatures are placed like every other concept.
3. Which stay: KERNEL signatures or more; of two that share half or more of the shorter signature list (Claude's
   reading), the one whose kernel has more cards above normal, out of 100 of its cards, stays. Then KEEP factions are
   chosen one at a time: the strongest first, then each time the one with the most cards above normal (against the
   strongest's) minus its biggest share of signatures and of kernel concepts with the ones already chosen.
4. Placing the other concepts (place): ROUNDS rounds; in each, every usable concept that is not a trigger or a condition,
   in alphabetical order, goes to the faction it fits best that does not have it yet. Fit: the share of the faction's
   current concepts (its kernel and what it took so far) linked with it, the kernel counting KERNEL_COUNTS times; a link:
   real cards link them 1.2 times chance or more, or real decks of one game hold both 1.2 times chance or more. It goes
   only to a faction whose kernel has CUT+ concepts linked with it and where its fit is MIN_FIT or more. A faction has no cap; a concept is in at most ROUNDS
   factions. A faction never takes a concept that would make it share more than SHARE_MAX of the smaller one's concepts
   with a faction that has it; the concept then goes to its next best faction. A concept no faction has is listed with
   its reason.
   What a faction is about: its kernel and the concepts placed in it.
Then: what of it acts on enemy units (concepts under hurts_enemy in the concept tree; none is flagged), its decks and
design markers (the decks whose cards with what it is about make up DECK_SHARE times their game's average share or
more), its list (concept_list.Library -> lists/<letter>.tsv), the check that real cards link two of its concepts, and
its partners (strong card links between what the two are about, plus 3 per kernel concept of one that the other's decks
hold DECK_LIFT times as often as their games).
Names, what each does and their people are Claude's (NAMED, WORLD). Every tie is broken by the concept key in
alphabetical order.
python3 factions/roster/work/kernel_factions.py (from the repo, about a minute; needs links.sqlite) -> kernel_factions.md
(one sheet per faction), kernel_factions.tsv (the numbers; read by make_faction.py and the map) and lists/."""
import collections, csv, glob, itertools, json, math, os, re, string, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, HERE)
SIG_CARDS, SIG_LIFT, KERNEL, FULL = 5, 1.5, 6, 8  # KERNEL: Kaptain; the rest Claude's
MIN_DECKS, DECK_SHARE, DECK_LIFT, DECK_LINK, KEEP, KERNEL_COUNTS, SHARE_MAX = 3, 2, 1.5, 1.2, 12, 3, 0.3  # KEEP, KERNEL_COUNTS, SHARE_MAX: Kaptain; the rest Claude's
ROUNDS, CUT, MIN_FIT = 3, 2, 0.5  # Kaptain
SPENDS, SPENT = {'sacrifice', 'discard'}, {'sacrifice', 'discard', 'friendly_fire', 'self_destruct'}  # Claude's
EXCLUDED = {('sts1', 'Watcher')}  # real factions that make no faction (Kaptain)
WORLD = ('Veyl, a world of drowned continents, floating islands and storm-rivers, where the peoples fight over the three '
         'Wells that still give water')  # Claude's
NAMED = {  # per real faction: (name, what it does, its people in Veyl, the real-world model, never shown); Claude's
    ('runeterra', 'Demacia'): ('Meets you head on',
        'toughens and shields its units, takes extra turns, and sends them at chosen enemies at once',
        'The Oathbound of the White Steps: duelling orders who never refuse a challenge', 'the knightly orders of Burgundy'),
    ('runeterra', 'Targon'): ('Shelters and mends',
        'shields and heals its units, makes them tougher, picks its cards and silences enemy units',
        'The Wellkeepers of Ysh: hill priests who guard the high springs, shield the pilgrims and mend the wounded', 'the Delphic priesthood'),
    ('runeterra', 'Shadow Isles'): ('Spends the dead',
        'kills its own units, summons and copies units, and wipes the board',
        'The Returning Tide: drowned sailors the sea sends back to the shore every dawn', 'the embalmers of ancient Egypt'),
    ('duelyst', 'Magmar Aspects'): ('Grows and changes shape',
        'makes its units bigger for good, keeps them from dying and has them act at once',
        'The Cinderkin: scaled folk of the smoking islands who shed their skin and rise larger', 'the Aztec eagle and jaguar warriors'),
    ('gwent', 'Skellige'): ('Bleeds to win',
        'hurts everything, its own units too, with many small hits, heals and brings the dead back',
        'The Salt Reavers: storm-river raiders who cut themselves before a fight and bind the wounds after', 'the Norse raiders'),
    ('sts1', 'Silent'): ('Poisons slowly',
        'draws and discards cards, and weakens and wears down your units',
        'The Reed Stalkers: marsh hunters who dip every blade and wait', 'the blowpipe hunters of Borneo'),
    ('faeria', 'Red'): ('Burns from afar',
        'damages your units from a distance, one or many at a time',
        'The Deep Bell: an old order inside the mountain that winds clockwork guns for years, then flattens the valley', 'World War I artillery'),
    ('gwent', 'Monster'): ('Devours',
        'sacrifices its own units, multiplies the strength of the rest, banishes enemies and brings the dead back',
        'The Ember Cult: fire-worshippers who feed their own to the furnace for power', 'the sacrifice priests of Tenochtitlan'),
    ('duelyst', 'Vetruvian Imperium'): ('Strikes at once',
        'summons units that act the turn they appear, gives them up freely, steals and moves units',
        'The Hive of Many Mouths: insect folk who hatch by the thousand from amber nests and cover the ground at once', 'the Zulu regiments'),
    ('gwent', 'Nilfgaard'): ('More than you can answer',
        'puts cards into play for free, creates and copies cards, repeats effects, silences yours and clogs your hand with junk',
        'The Echo Choir: masked singers whose songs come back doubled, again and again, until the hall is full and no other voice is heard', 'the chant guilds of the cathedral towns'),
    ('faeria', 'Green'): ('Holds the ground',
        'strengthens and toughens its units, roots them where they stand, shapes the board and improves its cards',
        'The Terrace Wardens: island farmers who raise living walls and plant their guards on them like crops', 'the hill-fort builders of Iron Age Britain'),
    ('runeterra', 'Ionia'): ('Sends you back',
        'returns units to hand, yours and its own, silences, copies and swaps places',
        'The Drift Clans: sky-raft nomads who ride the winds between floating islands and shove their foes off the edges', 'the Comanche horse raiders'),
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
            cands = sorted(((fit(c, i), -i) for i in range(n) if 'frozen' not in fac[i] and c not in have[i] and cut(c, i)), reverse=True)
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
grow_all = place
def linked(a, b): return a != b and frozenset((a, b)) in strong
def synergy(cs): return any(linked(a, b) for a in cs for b in cs)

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
    """the real factions that stay, in the order they stayed (steps 1-3)"""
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
    share = lambda a, b: len(set(a['sigs']) & set(b['sigs'])) / min(len(a['sigs']), len(b['sigs']))
    top, chosen = max(x['above'] for x in stay), [max(stay, key=lambda x: (x['above'], x['source']))]
    while len(chosen) < min(KEEP, len(stay)):  # the next is the one most different from the chosen, among the strong
        chosen.append(max((x for x in stay if x not in chosen), key=lambda x: (x['above'] / top
                          - max(share(x, c) + len(set(x['kernel']) & set(c['kernel'])) / KERNEL for c in chosen), x['source'])))
    for x in stay:
        if x not in chosen: dropped.append((x, None))
    stay = chosen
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
game_tot = {g: sum(v.values()) for g, v in D['game_counts'].items()}
def deck_lift(ns):
    """per concept: how many times as often the decks ns hold it as their game's cards (per game, then averaged)"""
    by_game = {}
    for n in ns: by_game.setdefault(decks[n]['game'], []).append(n)
    use = {g: v for g, v in by_game.items() if len(v) >= MIN_DECKS} or by_game
    tots = {g: sum(sum(decks[n]['counts'].values()) for n in v) for g, v in use.items()}
    out = {}
    for c in D['nodes']:
        if c in UNIT: continue
        rs = []
        for g, v in use.items():
            base = D['game_counts'][g].get(c, 0) / game_tot[g] if game_tot[g] else 0
            if tots[g] and base: rs.append(sum(decks[n]['counts'].get(c, 0) for n in v) / tots[g] / base)
        out[c] = sum(rs) / len(rs) if rs else 0
    return out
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
def sheet(title, does, theme, groups, enemy, markers, partner_names):
    """one faction's page for Kaptain: a header per part, every item a list, plain names. groups: (header, lines)"""
    page = [f'## {title}', '']
    if does: page += [f'{does[0].upper() + does[1:]}.', '']
    if theme: page += ['### Who they are', '', f'{theme}.', '']
    for header, lines in groups:
        page += [f'### {header}', ''] + ([f'- {t}' for t in lines] or ['- nothing']) + ['']
    page += ['### What of it acts on enemy units', ''] + ([f'- {name(c)}' for c in enemy] or ['- nothing: design must give it a way'])
    page += ['', '### Deck style: what its decks are like', ''] + ([f"- {D['markers'][k]}" for k in markers] or ['- nothing stands out'])
    if partner_names: page += ['', '### Partners', ''] + [f'- {n}' for n in partner_names]
    return page + ['']

def run():
    """step 6 for the roster: what each faction is about, its list, partners, the pages"""
    import concept_list
    lib = concept_list.Library()
    stay, dropped = real_factions()
    fac = list(stay)
    while True:
        for x, (bycards, bydecks, _) in zip(fac, grow_all(fac)):
            x['bycards'], x['bydecks'], x['about'] = bycards, bydecks, list(x['kernel']) + bycards + bydecks
        alone = [x for x in fac if not synergy(x['about'])]  # step 10
        if not alone: break
        for x in alone: print('no synergy:', x['source'])
        fac = [x for x in fac if x not in alone]
    os.makedirs(os.path.join(HERE, 'lists'), exist_ok=True)
    for old in glob.glob(os.path.join(HERE, 'lists', '*.tsv')): os.remove(old)
    for i, x in enumerate(fac):
        x['letter'] = string.ascii_uppercase[i]
        x['name'], x['does'], x['theme'], _ = NAMED.get(x['source'], (' / '.join(name(c) for c in x['kernel'][:2]), '', '', ''))
        ds = kernel_decks(x['about'])
        x['ndecks'], x['lift'], x['markers'] = len(ds), deck_lift(ds), markers_of(ds)
        x['enemy'] = [c for c in x['about'] if c in hurts]
        with open(os.path.join(HERE, 'lists', x['letter'] + '.tsv'), 'w', encoding='utf-8') as w:
            w.write('concept\tscore\tlevel\tgames\n')
            for k, (sc, lv, gm) in sorted(lib.scores(x['about']).items(), key=lambda t: (-t[1][0], t[0])): w.write(f'{k}\t{sc}\t{lv}\t{gm}\n')
    strengths = {}
    for i, a in enumerate(fac):
        for j, b in enumerate(fac):
            if j <= i: continue
            links = {frozenset((p, q)) for p in a['about'] for q in b['about'] if linked(p, q) and p not in b['about'] and q not in a['about']}
            sup = sum(a['lift'].get(c, 0) >= DECK_LIFT for c in b['kernel']) + sum(b['lift'].get(c, 0) >= DECK_LIFT for c in a['kernel'])
            strengths[(i, j)] = strengths[(j, i)] = len(links) + 3 * sup
    most = 5 if len(fac) < 15 else 7  # Kaptain: 5 partners among about 10 factions, 7+ among 20
    partners = {i: sorted((j for j in range(len(fac)) if j != i and strengths[(i, j)]),
                          key=lambda j: (-strengths[(i, j)], j))[:most] for i in range(len(fac))}
    with open(os.path.join(HERE, 'kernel_factions.tsv'), 'w', encoding='utf-8') as w:
        w.write('letter\tname\tsource\tdoes\ttheme\tkernel\tsignatures\tadded\tenemy\tdecks\tmarkers\tpartners\n')
        for i, x in enumerate(fac):
            w.write('\t'.join([x['letter'], x['name'], ': '.join(x['source']), x['does'], x['theme'], ','.join(x['kernel']),
                               ','.join(f'{c}:{x["sigs"][c]}' for c in x['kernel']), ','.join(x['bycards'] + x['bydecks']), ','.join(x['enemy']),
                               str(x['ndecks']), ','.join(f'{k}:{v}' for k, v in x['markers'].items()),
                               ','.join(f"{fac[j]['letter']}:{strengths[(i, j)]}" for j in partners[i])]) + '\n')
    page = ['# The factions', '', f'The world: {WORLD}.', '']
    for i, x in enumerate(fac):
        cards = lambda c: f"{name(c)}: {x['sigs'][c]} of 100 cards"
        page += sheet(x['name'], x['does'], x['theme'],
                      [('Kernel', [cards(c) for c in x['kernel']]),
                       ('Added by card links', [name(c) for c in x['bycards']]),
                       ('Added by decks', [name(c) for c in x['bydecks']])],
                      x['enemy'], x['markers'], [fac[j]['name'] for j in partners[i]])
    page += ['## Concepts no faction has', '']
    for why in sorted(set(HOMELESS.values())):
        page += [f'Because {why}:', ''] + [f'- {name(c)}' for c in sorted(HOMELESS) if HOMELESS[c] == why] + ['']
    open(os.path.join(HERE, 'kernel_factions.md'), 'w', encoding='utf-8').write('\n'.join(page) + '\n')
    for x, y in dropped: print('dropped:', x['source'], '(shares with %s)' % (y['source'],) if y else '(not chosen)')
    for i, x in enumerate(fac):
        print(x['letter'], x['source'], 'decks', x['ndecks'], 'K', x['kernel'], 'sigs+', [c for c in x['sigs'] if c not in x['kernel']],
              'cards', x['bycards'], 'decks', x['bydecks'], 'enemy', len(x['enemy']), 'P', [f"{fac[j]['letter']}{strengths[(i, j)]}" for j in partners[i]])


if __name__ == '__main__':
    run()
