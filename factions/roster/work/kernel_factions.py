"""Step 6 of the roster (factions/START_DESIGN-1-roster.md, which has every rule): the factions, from the real factions.
1. Signatures: per real faction, the usable concepts on SIG_CARDS+ of its cards at SIG_LIFT+ times its game's share,
   each with its number of cards out of 100. Never a trigger or a condition; a drawback only for a faction that spends
   its own side (SPENDS, Claude's reading: sacrifice or discard is one of its signatures).
2. Kernel: its up to KERNEL signatures with the most cards above what the game's share would give.
3. Which stay: KERNEL signatures or more; of two that share half or more of the shorter signature list (Claude's
   reading), the one whose kernel has more cards above normal, out of 100 of its cards, stays. Then KEEP factions are
   chosen one at a time: the strongest first, then each time the one with the most cards above normal (against the
   strongest's) minus its biggest share of signatures and of kernel concepts with the ones already chosen.
4. Added concepts: ADD of them, one at a time, card links and real decks taking turns (cards first). Each is the one
   linked with the most of what the faction has by then, its kernel counting KERNEL_COUNTS times (a link: real cards link them 1.2 times chance or more, or real
   decks of one game hold both 1.2 times chance or more; ties by the score below): its signatures and the concepts already added. Never a
   trigger or a condition (those come later, from the faction's list); a drawback only for a faction that spends its
   own side. A concept is added to at most MAX_ADDED factions, the ones it fits best (its score when taken); the
   others take their next best. Two factions share at most SHARE_MAX of the concepts of the smaller one: while a pair
   shares more, the shared added concept with the lowest score is taken from its faction. A turn's score is the average over what the faction has of how many times chance real cards link the two,
   or real decks of one game hold both (each game alone, then averaged), on a log scale where FULL times chance is 1.
   What a faction is about: its signatures and the added concepts.
Then: what of it acts on enemy units (concepts under hurts_enemy in the concept tree; none is flagged), its decks and
design markers (the decks whose cards with what it is about make up DECK_SHARE times their game's average share or
more), its list (concept_list.Library -> lists/<letter>.tsv), the check that real cards link two of its concepts, and
its partners (strong card links between what the two are about, plus 3 per kernel concept of one that the other's decks
hold DECK_LIFT times as often as their games).
Names, what each does and their people are Claude's (NAMED, WORLD). Every tie is broken by the concept key in
alphabetical order.
python3 factions/roster/work/kernel_factions.py (from the repo, about a minute; needs links.sqlite) -> kernel_factions.md
(one sheet per faction), kernel_factions.tsv (the numbers; read by make_faction.py and the map) and lists/."""
import collections, csv, glob, json, math, os, re, string, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, HERE)
SIG_CARDS, SIG_LIFT, KERNEL, ADD, MAX_ADDED, FULL = 5, 1.5, 6, 10, 3, 8  # KERNEL, MAX_ADDED: Kaptain; the rest Claude's
MIN_DECKS, DECK_SHARE, DECK_LIFT, DECK_LINK, KEEP, KERNEL_COUNTS, SHARE_MAX = 3, 2, 1.5, 1.2, 12, 3, 0.3  # KEEP, KERNEL_COUNTS, SHARE_MAX: Kaptain; the rest Claude's
SPENDS, SPENT = {'sacrifice', 'discard'}, {'sacrifice', 'discard', 'friendly_fire', 'self_destruct'}  # Claude's
WORLD = ('Veyl, a world of drowned continents, floating islands and storm-rivers, where the peoples fight over the three '
         'Wells that still give water')  # Claude's
NAMED = {  # per real faction: (name, what it does, its people in Veyl, the real-world model, never shown); Claude's
    ('gwent', 'Northern Realms'): ('Drilled and armoured',
        'makes its units stronger and harder to hurt, and they act the turn they arrive',
        'The Gate Guilds of Orrun: bridge builders who strap on plate and march in drilled ranks between the islands', 'the city militias of medieval Flanders'),
    ('runeterra', 'Demacia'): ('Meets you head on',
        'toughens its units and sends them into the enemy, more than once',
        'The Oathbound of the White Steps: duelling orders who never refuse a challenge', 'the knightly orders of Burgundy'),
    ('runeterra', 'Freljord'): ('Outlasts and crushes',
        'fields big, tough units that hit whole groups and drain the strength of others',
        'The Rimefolk: herders of the frozen continents who move slowly, wrapped in layers of hide and ice', 'the Sami and Norse of the far north'),
    ('sts1', 'Watcher'): ('Shifts its stance',
        'changes stance, builds up supply and picks its cards until the huge ones come out',
        'The Still Monks of Anu: hermits who sit for years between one breath of calm and one of fury', 'the warrior monks of Mount Hiei'),
    ('runeterra', 'Shadow Isles'): ('Spends the dead',
        'kills its own units, brings them back and destroys yours',
        'The Returning Tide: drowned sailors the sea sends back to the shore every dawn', 'the embalmers of ancient Egypt'),
    ('duelyst', 'Magmar Aspects'): ('Grows and changes shape',
        'makes its units bigger for good, changes what they are and keeps them from dying',
        'The Cinderkin: scaled folk of the smoking islands who shed their skin and rise larger', 'the Aztec eagle and jaguar warriors'),
    ('gwent', 'Skellige'): ('Bleeds to win',
        'hurts everything, its own units too, with many small hits, and heals',
        'The Salt Reavers: storm-river raiders who cut themselves before a fight and bind the wounds after', 'the Norse raiders'),
    ('sts1', 'Silent'): ('Poisons slowly',
        'draws and discards cards, and weakens and wears down your units',
        'The Reed Stalkers: marsh hunters who dip every blade and wait', 'the blowpipe hunters of Borneo'),
    ('runeterra', 'Targon'): ("Can't be broken",
        'shields and heals its units and stops yours',
        'The Shellwardens of Kesh: a coastal people who grow living coral over their bodies and hold the tide-gates', 'the defenders of the walls of Constantinople'),
    ('faeria', 'Red'): ('Burns from afar',
        'damages your units from a distance, one or many at a time',
        'The Deep Bell: an old order inside the mountain that winds clockwork guns for years, then flattens the valley', 'World War I artillery'),
    ('gwent', 'Monster'): ('Devours',
        'sacrifices its own units and multiplies the strength of the rest',
        'The Ember Cult: fire-worshippers who feed their own to the furnace for power', 'the sacrifice priests of Tenochtitlan'),
    ('runeterra', 'Piltover & Zaun'): ('Churns through cards',
        'draws, discards and cheapens cards, and fires off damage',
        'The Tinkers of Brassreach: inventors who throw away ten designs to finish one', 'the workshops of Renaissance Florence'),
    ('duelyst', 'Vetruvian Imperium'): ('Strikes at once',
        'summons units that attack the turn they appear, and gives them up freely',
        'The Hive of Many Mouths: insect folk who hatch by the thousand from amber nests and cover the ground at once', 'the Zulu regiments'),
    ('gwent', 'Nilfgaard'): ('Takes what is yours',
        'copies and steals cards and units, and silences yours',
        'The Whisper Choir: masked singers whose songs unknit memory, break oaths and turn warriors against their orders', 'the spies and poisoners of the Venetian Council of Ten'),
    ('runeterra', 'Ionia'): ('Sends you back',
        'returns units to hand, yours and its own, and stops what stays',
        'The Drift Clans: sky-raft nomads who ride the winds between floating islands and shove their foes off the edges', 'the Comanche horse raiders'),
    ('runeterra', 'Bandle City'): ('A thousand small cuts',
        'pings your units, clutters hands and joins its units together',
        'The Burrow Peddlers: small folk who carry everything on their backs and nip from every side', 'the guerrillas of the Spanish hills'),
    ('runeterra', 'Shurima'): ('Calls and remakes',
        'calls units out of its deck, sacrifices them and turns them into something else',
        'The Sand Callers: dune priests who raise their dead kings in new bodies', 'the temple builders of Mesopotamia'),
    ('runeterra', 'Noxus'): ('Kills brutally',
        'kills your units, with hits so hard the rest carries on',
        'The Ashen Hunt: riders on burn-scarred lizards who sweep the dune seas and leave nothing standing', 'the Mongol tumens'),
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
def grow(have, closed=()):
    """step 4: the concepts added to a faction that has `have`, never one of `closed` -> (added by card links, added by
    decks, concept -> its score when taken)"""
    barred = WHEN | set(closed) | (drawbacks - SPENT if SPENDS & set(have) else drawbacks)
    have, added, fits = list(have), ([], []), {}
    for turn in range(ADD):
        pairs = (together, in_decks)[turn % 2]
        left = sorted(usable - barred - set(have))
        w = [KERNEL_COUNTS if i < KERNEL else 1 for i in range(len(have))]  # `have` starts with the kernel
        fit = {c: sum(wi * (pairs.get(frozenset((c, q)), 0) >= (1.2 if pairs is together else DECK_LINK)) for wi, q in zip(w, have)) / sum(w)
                  + sum(wi * score(pairs.get(frozenset((c, q)), 0)) for wi, q in zip(w, have)) / sum(w) / 1000 for c in left}
        best = max(left, key=fit.get)
        if fit[best] > 0: have.append(best); added[turn % 2].append(best); fits[best] = fit[best]
    return added[0], added[1], fits
def over_half(a, b):
    return len(a & b) > SHARE_MAX * min(len(a), len(b))
def grow_all(fac):
    """every faction grown, no concept added to more than MAX_ADDED of them: where more take it, it stays with the ones
    it fits best (ties by faction), the others grow again without it"""
    closed = [set() for _ in fac]
    while True:
        grown = [grow(x['sigs'], closed[i]) for i, x in enumerate(fac)]
        takers = collections.defaultdict(list)
        for i, (_, _, fits) in enumerate(grown):
            for c, v in fits.items(): takers[c].append((-v, fac[i]['source'], i))
        crowded = [c for c, t in takers.items() if len(t) > MAX_ADDED]
        for c in crowded:
            for _, _, i in sorted(takers[c])[MAX_ADDED:]: closed[i].add(c)
        if crowded: continue
        sets = [set(x['sigs']) | set(g[0]) | set(g[1]) for x, g in zip(fac, grown)]
        alike = [(a, b) for a in range(len(fac)) for b in range(a + 1, len(fac)) if over_half(sets[a], sets[b])]
        if not alike: return grown
        a, b = alike[0]
        _, c, i = min((grown[i][2][c], c, i) for i in (a, b) for c in grown[i][2] if c in sets[a] & sets[b])
        closed[i].add(c)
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
        above = signatures(f)
        if len(above) < KERNEL: continue
        kernel = sorted(above, key=lambda c: (-above[c], c))[:KERNEL]
        all_.append({'source': (f['game'], f['faction']), 'kernel': kernel,
                     'sigs': {c: round(100 * f['counts'][c] / f['cards']) for c in sorted(above, key=lambda c: (-above[c], c))},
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
            x['bycards'], x['bydecks'], x['about'] = bycards, bydecks, list(x['sigs']) + bycards + bydecks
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
                               ','.join(f'{c}:{n}' for c, n in x['sigs'].items()), ','.join(x['bycards'] + x['bydecks']), ','.join(x['enemy']),
                               str(x['ndecks']), ','.join(f'{k}:{v}' for k, v in x['markers'].items()),
                               ','.join(f"{fac[j]['letter']}:{strengths[(i, j)]}" for j in partners[i])]) + '\n')
    page = ['# The factions', '', f'The world: {WORLD}.', '']
    for i, x in enumerate(fac):
        cards = lambda c: f"{name(c)}: {x['sigs'][c]} of 100 cards"
        page += sheet(x['name'], x['does'], x['theme'],
                      [('Kernel', [cards(c) for c in x['kernel']]),
                       ('Its other signatures', [cards(c) for c in x['sigs'] if c not in x['kernel']]),
                       ('Added by card links', [name(c) for c in x['bycards']]),
                       ('Added by decks', [name(c) for c in x['bydecks']])],
                      x['enemy'], x['markers'], [fac[j]['name'] for j in partners[i]])
    open(os.path.join(HERE, 'kernel_factions.md'), 'w', encoding='utf-8').write('\n'.join(page) + '\n')
    for x, y in dropped: print('dropped:', x['source'], '(shares with %s)' % (y['source'],) if y else '(not chosen)')
    for i, x in enumerate(fac):
        print(x['letter'], x['source'], 'decks', x['ndecks'], 'K', x['kernel'], 'sigs+', [c for c in x['sigs'] if c not in x['kernel']],
              'cards', x['bycards'], 'decks', x['bydecks'], 'enemy', len(x['enemy']), 'P', [f"{fac[j]['letter']}{strengths[(i, j)]}" for j in partners[i]])


if __name__ == '__main__':
    run()
