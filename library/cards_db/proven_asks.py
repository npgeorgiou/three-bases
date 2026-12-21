"""Questions over proven card pairs (run through ask.py): two cards are proven when links.sqlite has a line between them AND
players put both in the same real decks of decks.tsv, more often than chance. "8 decks, x36" = together in 8 decks, 36 times as
often as chance. Only games with decks in decks.tsv have proven pairs. Every question takes plain words too (WORDS: push, stun,
poison ...). --generic leaves out what holds only in a card game: cards about hands, decks, costs or resources, and lines
about a named card or a kind of card; what is left can be copied into any game with units."""
import collections, csv, difflib, gzip, itertools, math, os, re, shutil, sqlite3
import mechanics

HERE = os.path.dirname(os.path.abspath(__file__))
MIN_DECKS, MIN_LIFT, SHOWN = 3, 1.5, 12  # SHOWN: answers printed; --all prints every one
WORDS = dict(push='forced_movement', pull='forced_movement', move='movement', stun='disable', freeze='disable', root='immobilize',
             poison='damage_over_time', burn='damage_over_time', wound='damage_over_time', guard='taunt', armour='damage_reduction',
             armor='damage_reduction', strength='attack_gain', defence='defence_gain', grow='permanent_growth', double='stat_multiply',
             again='repeat_trigger', drain='lifesteal', weaken='stat_loss', hide='stealth', thorns='counterattack', eat='sacrifice',
             helper='summon', neighbour='adjacency', rank='positional', ground='row_effects', hurt='on_damaged', survive='cheat_death',
             everyone='aoe_damage', mark='mark_target', shove='forced_movement', front='positional', back='positional')
CARD_GAME = set('''draw generate_cards resource_gain cost_reduction free_play selection tutor discard mill junk_cards cost_set
cost_increase base_resource_gain hand_disruption in_hand_buff recycle retain return_to_hand return_from_board return_on_leave
direct_damage player_heal spell_power counter_spell transform upgrade'''.split())
CARD_GAME_LINE = re.compile(r'it asks|it names|it counts or asks|played for its count|whose playing|whose summoning|creates|deck|hand\b|mana|cost|'
                            r'energy|spell|discard|Nexus|enemy player|landmark|summons \{B\}|is a card')


def roster():
    """our roster's factions by name -> their concepts (threes takes a faction's name in place of concepts)"""
    path = os.path.join(HERE, '..', '..', 'factions', 'roster', 'work', 'kernel_factions.tsv')
    if not os.path.exists(path): return {}
    with open(path, encoding='utf-8') as f:
        return {r['name'].lower(): set(filter(None, (r['kernel'] + ',' + r['added']).split(','))) for r in csv.DictReader(f, delimiter='\t')}


def words_to_concepts(args): return [WORDS.get(a.lower(), a) for a in args]


def unpacked():
    """links.sqlite, unpacked from links.sqlite.gz when missing or older than it"""
    db, gz = os.path.join(HERE, 'links.sqlite'), os.path.join(HERE, 'links.sqlite.gz')
    if not os.path.exists(db) or os.path.getmtime(db) < os.path.getmtime(gz):
        with gzip.open(gz) as f, open(db + '.part', 'wb') as g: shutil.copyfileobj(f, g)
        os.replace(db + '.part', db)
    return db


class Proven:
    def __init__(self, x, generic, enemies, asked=()):
        """asked: names of cards the question is about, which --generic never leaves out"""
        self.x, marks = x, ','.join('?' * len(x.games))
        self.game = dict(x.c.execute(f"select id, game from card where game in ({marks}) and is_keyword=0 and is_stub=0" +
                                     ('' if enemies else " and coalesce(category,'') not in ('boss','monster','event','modifier')"), x.games))
        self.concepts, self.does = collections.defaultdict(set), collections.defaultdict(set)
        for i, k in x.c.execute('select card, concept from flat_concept'): self.concepts[i].add(k)
        for i, k in x.c.execute('select card, concept from flat_do'): self.does[i] |= set(re.findall(r'\w+', k or ''))
        kept = {i for a in asked for i in self.named(a)}
        if generic: self.game = {i: g for i, g in self.game.items() if i in kept or (self.does[i] and not self.does[i] & CARD_GAME)}
        self.all = False; self.read_decks(); self.read_lines(generic)

    def named(self, name):
        """the cards with this name; else those whose name starts with it ("Eloth" finds Eloth the Ignited)"""
        low = {i: bare(self.name(i)) for i in self.game}; q = bare(name)
        return [i for i, n in low.items() if n == q] or [i for i, n in low.items() if q and n.startswith(q + ' ')]

    def unknown(self, name):
        near = difflib.get_close_matches(name, {self.name(i) for i in self.game}, 5, 0.6)
        print(f'No card "{name}" in {", ".join(self.x.games)}' + (f'; nearest: {" | ".join(near)}' if near else ''))

    def read_decks(self):
        """card -> the real decks that hold it (every deck of the chosen games read in one pass)"""
        ids = {(g, n): i for i, n, g in self.x.c.execute('select id, name, game from card where is_keyword=0 and is_stub=0 order by id desc')}
        self.decks, self.holds = collections.Counter(), collections.defaultdict(set)
        with open(os.path.join(HERE, 'decks.tsv'), encoding='utf-8') as f:
            for k, r in enumerate(csv.DictReader(f, delimiter='\t')):
                if r['game'] not in self.x.games: continue
                self.decks[r['game']] += 1
                parts, p = [s.strip() for s in r['cards'].split(',')], 0
                while p < len(parts):  # a card's name may hold commas: the longest known name wins
                    for w in (3, 2, 1):
                        i = ids.get((r['game'], ', '.join(parts[p:p + w])))
                        if i: self.holds[i].add(k); p += w; break
                    else: p += 1

    def together(self, *ids):
        """decks that hold all these cards, and how many times more often than chance"""
        n = len(set.intersection(*(self.holds[i] for i in ids)))
        return n, n * self.decks[self.game[ids[0]]] ** (len(ids) - 1) / math.prod(len(self.holds[i]) for i in ids) if n else 0

    def read_lines(self, generic):
        """(A, B) -> weight, reason, decks, lift; of a pair's reasons the most special one (weight: how few cards do the same)"""
        best = {}
        L = sqlite3.connect(unpacked())
        for a, b, w, why in L.execute('select l.a, l.b, l.weight, p.text from link l join phrase p on p.id = l.phrase'):
            if a == b or a not in self.game or b not in self.game or (generic and CARD_GAME_LINE.search(why)): continue
            if w > best.get((a, b), (0,))[0]: best[a, b] = (w, why.replace(' (levels it up)', ''))
        self.lines = {}
        for (a, b), (w, why) in best.items():
            n, lift = self.together(a, b)
            if n >= MIN_DECKS and lift >= MIN_LIFT: self.lines[a, b] = (w, why, n, lift)

    def has(self, i, concept): return any(self.x.under(k, concept) for k in self.concepts[i])
    def name(self, i): return mechanics.name(self.x.c, i)
    def show(self, i): return f'{self.name(i)}: {self.x.text(i, 230)}'
    def why(self, a, b): return plain(self.lines[a, b][1])

    def vary(self, rows, ids, limit=SHOWN):
        """best first, no card twice, no game more than a third of the answer when several games are asked"""
        used, games, k = set(), collections.Counter(), 0
        for r in sorted(rows, reverse=True):
            i = ids(r); g = self.game[i[0]]
            if not self.all and (used & set(i) or (len(self.x.games) > 1 and games[g] >= max(3, limit // 3))): continue
            if not all(self.x.text(j, 230) for j in i): continue
            used |= set(i); games[g] += 1; k += 1
            yield r
            if k == limit and not self.all: print(f'\n({k} of {len(rows)} shown, one per card and spread over the games; --all shows every one)'); return


def bare(name): return ' '.join(re.sub(r'[^\w ]', '', name.lower()).split())  # a name without capitals, commas and apostrophes


def plain(reason): return reason.replace('{A}', 'the first').replace('{B}', 'the second')


def score(n, lift, w): return math.log2(1 + lift) * min(1, n / 6) ** .5 * w ** .3  # more than chance, in enough decks, for a special reason


def games_in(p, rows): return len({p.game[r[1]] for r in rows})


def ideas(p, args):
    """ask.py <games> ideas [word]: the reasons two cards work together, those proven in most games first"""
    by = collections.defaultdict(list)
    for (a, b), (w, why, n, lift) in p.lines.items():
        if not args or args[0].lower() in why.lower(): by[why].append((score(n, lift, w), a, b, n, lift))
    for why, v in sorted(by.items(), key=lambda k: (-games_in(p, k[1]), -len(k[1]), k[0]))[:None if p.all else 40]:
        _, a, b, n, lift = max(v)
        print(f'{plain(why)} | {games_in(p, v)} games, {len(v)} pairs | {p.name(a)} + {p.name(b)} ({p.game[a]}, {n} decks, x{lift:.0f})')
    if len(by) > 40 and not p.all: print(f'(40 of {len(by)} shown; --all shows every one)')
    if not by: print('no proven pair has this word in its reason; the reasons use words such as moves, damages, heals, grows, dies, shield, poison')


def pairs(p, args):
    """ask.py <games> pairs <A> <B>: proven pairs where the first card does A and sets off the second, which does B"""
    rows = [(score(n, lift, w), a, b, n, lift) for (a, b), (w, _, n, lift) in p.lines.items() if p.has(a, args[0]) and p.has(b, args[1])]
    print(f'{len(rows)} proven pairs in {games_in(p, rows)} games')
    for _, a, b, n, lift in p.vary(rows, lambda r: r[1:3]):
        print(f'\n[{p.game[a]}, {n} decks, x{lift:.0f}] {p.show(a)}\n   {p.why(a, b)}\n {p.show(b)}')


def threes(p, args):
    """ask.py <games> threes [concept|roster faction ...]: three cards where A sets off B and B sets off C, all in the same
    real decks; every concept asked is on one of the three (a roster faction: every card has one of its concepts)"""
    named = roster(); need = [named.get(a.lower(), {a}) for a in args]; whole = [q for a, q in zip(args, need) if a.lower() in named]
    after, rows = collections.defaultdict(set), []
    fits = {i: [any(p.has(i, k) for k in q) for q in need] for i in {i for ab in p.lines for i in ab}}
    for a, b in p.lines: after[a].add(b)
    for a, b in p.lines:
        for d in after.get(b, ()):
            if d == a or p.lines[a, b][1] == p.lines[b, d][1]: continue
            of = [fits[i] for i in (a, b, d)]
            if not all(any(f[j] for f in of) for j in range(len(need))) or (whole and not all(any(f) for f in of)): continue
            n, lift = p.together(a, b, d)
            if n >= MIN_DECKS: rows.append((score(n, lift, p.lines[a, b][0]) + score(n, lift, p.lines[b, d][0]), a, b, d, n))
    print(f'{len(rows)} proven chains of three in {games_in(p, rows)} games')
    for _, a, b, d, n in p.vary(rows, lambda r: r[1:4]):
        print(f'\n[{p.game[a]}, all three in {n} decks]\n 1 {p.show(a)}\n   {p.why(a, b)}\n 2 {p.show(b)}\n   {p.why(b, d)}\n 3 {p.show(d)}')


def around(p, args):
    """ask.py <games> around <card>: the proven cards it sets off and those that set it off, with the reasons"""
    found = p.named(' '.join(args))
    for i in found:
        print(f'[{p.game[i]}, in {len(p.holds[i])} decks] {p.show(i)}')
        for title, end in (('sets off', 0), ('is set off by', 1)):
            rows = [(score(n, lift, w), ab[1 - end], ab, n, lift) for ab, (w, _, n, lift) in p.lines.items() if ab[end] == i]
            for _, o, ab, n, lift in sorted(rows, reverse=True)[:None if p.all else 8]: print(f' {title} ({n} decks, x{lift:.0f}) {p.show(o)}\n     {p.why(*ab)}')
            if len(rows) > 8 and not p.all: print(f' (8 of {len(rows)} shown; --all shows every one)')
    if not found: p.unknown(' '.join(args))


def same_decks(p, args):
    """ask.py <games> same_decks "<card>" "<card>" [...]: in how many real decks all these cards are together, for the group and
    each two of it, and the lines between them"""
    found = [p.named(a) for a in args]
    for a, f in zip(args, found):
        if not f: p.unknown(a)
    if not all(found): return
    groups = [ids for ids in itertools.product(*found) if len({p.game[i] for i in ids}) == 1]
    if not groups: print('these cards are not of one game'); return
    ids = max(groups, key=lambda g: p.together(*g)[0]); n, lift = p.together(*ids)
    print(f'[{p.game[ids[0]]}] all {len(ids)} in {n} decks, x{lift:.0f}')
    for i in ids: print(f' {p.show(i)}')
    for a, b in itertools.combinations(ids, 2):
        n, lift = p.together(a, b); print(f' {p.name(a)} + {p.name(b)}: {n} decks, x{lift:.0f}')
        for s, t in ((a, b), (b, a)):
            if (s, t) in p.lines: why = p.lines[s, t][1]; print('     ' + (why if '{A}' in why else '{A} ' + why).replace('{A}', p.name(s)).replace('{B}', p.name(t)))
        if (a, b) not in p.lines and (b, a) not in p.lines: print('     no proven line between them')


def cards(p, args):
    """ask.py <games> cards <concept> [...]: the cards that do all of these, the simplest first (few other effects), then the
    most played, with their texts and in how many real decks they are"""
    rows = [(len(args) / max(1, len(p.does[i])), len(p.holds[i]), i) for i in p.game if all(p.has(i, a) for a in args)]
    print(f'{len(rows)} cards in {len({p.game[i] for _, _, i in rows})} games')
    for _, n, i in p.vary(rows, lambda r: r[2:3], 24): print(f' [{p.game[i]}, {n} decks] {p.show(i)}')


def proven(p, args):
    """ask.py <games> proven: the concepts of proven pairs, by how many pairs have them (the values pairs and threes find most on), and the plain words"""
    count = collections.Counter(k for ab in p.lines for i in ab for k in p.concepts[i])
    print(', '.join(f'{k} {n}' for k, n in count.most_common()))
    print('plain words that work too: ' + ', '.join(sorted(WORDS)))


ASKS = {'ideas': ideas, 'pairs': pairs, 'threes': threes, 'around': around, 'same_decks': same_decks, 'cards': cards, 'proven': proven}
NEEDS = {'pairs': 2, 'around': 1, 'same_decks': 2, 'cards': 1}  # how many values a question takes at least
NAMES = ('around', 'same_decks')  # questions whose values are card names
CONCEPTS = ('pairs', 'threes', 'cards')  # questions whose values are concepts
