"""Step 8: the keyword pool. Each keyword: name, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE
K = [
("Burst","aoe_damage sacrifice","","",""),
("Offer","revive sacrifice","","",""),
("Spawn","sacrifice summon","","",""),
("Splash","aoe_damage ping","","",""),
("Shove","aoe_damage forced_movement","","",""),
("Rake","aoe_damage positional","","",""),
("Brace","defence_gain positional","","",""),
("Mend","defence_gain heal","","",""),
("Ward","defence_gain shield","","",""),
("Recall","positional return_from_board","","",""),
("Revenant","discard revive","","",""),
("Rally","attack_gain defence_gain","","",""),
("Duel","defence_gain fight_enemy","","",""),
("Press","defence_gain extra_turn","","",""),
("Scar","friendly_fire permanent_growth","","",""),
("Encore","free_play repeat_trigger","","",""),
("Rooted","defence_gain immobilize","","",""),
("Guard","defence_gain taunt","","",""),
("Wake","board_wipe summon","","",""),
("Glean","aoe_damage draw","","",""),
("Oath","attack_now base_resource_gain","","",""),
("Scorch","damage damage_over_time","","",""),
("Echo","copy generate_cards","","",""),
("Clog","free_play junk_cards","","",""),
("Kindle","positional stat_multiply","","",""),
("Bleed","friendly_fire revive","","",""),
("Molt","cheat_death sacrifice","","",""),
("Switch","forced_movement positional","","",""),
("Gust","bounce_enemy swap","","",""),
("Snatch","movement steal","","",""),
("Scurry","haste movement","","",""),
("Pierce","defence_gain excess_damage","","",""),
("Ebb","base_resource_gain destroy","","",""),
("Sift","discard draw","","",""),
("Stalwart","attack_gain damage_reduction","","",""),
("Salvo","attack_now damage","","",""),
("Pyre","board_wipe positional","","",""),
("Cling","cheat_death revive","","",""),
("Pounce","attack_now movement","","",""),
("Haven","positional regeneration","","",""),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {'Spawn': 'B'}
S = list(csv.DictReader(open('work/synergies.tsv'), delimiter='\t'))
syn = collections.defaultdict(set)
for r in S: syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
src = collections.defaultdict(list)
for r in csv.DictReader(open('work/synergy_cards.tsv'), delimiter='\t'): src[(r['a'], r['b'])].append(r)
part = {}
for r in csv.DictReader(open('combos.tsv'), delimiter='\t'):
    if r['partner'] == 'yes': part[r['pair']] = r['rating']
TOP = 30
F = {r['letter']: set(r['kernel'].split(',')) | {x for x in r['added'].split(',') if x}
     for r in csv.DictReader(open('work/kernel_factions.tsv'), delimiter='\t')}
rank = {}
for L in F:
    rows = sorted((r for r in csv.DictReader(open(f'work/lists/{L}.tsv'), delimiter='\t') if int(r['games'] or 0) >= 2), key=lambda r: -float(r['score']))
    rank[L] = {r['concept']: i + 1 for i, r in enumerate(rows)}
def fits(L, a, b):
    return (a in F[L] and rank[L].get(b, 999) <= TOP) or (b in F[L] and rank[L].get(a, 999) <= TOP)
sigs = collections.Counter(L for name, pair, *_ in K for L in syn[tuple(sorted(pair.split()))])
w = csv.writer(open('keywords.tsv', 'w'), delimiter='\t', lineterminator='\n')
w.writerow(['keyword', 'rule', 'synergy', 'signature', 'a_little', 'partners_carrying', 'how_factions_feed_it', 'sources', 'new_rule', 'not_for'])
for name, pair, rule, feed, new in K:
    k = tuple(sorted(pair.split())); sig = ''.join(sorted(syn[k] - set(NOT.get(name, ''))))
    assert sig, name
    little = ''.join(L for L in sorted(F) if L not in sig and L not in NOT.get(name, '') and fits(L, *k))
    car = ''.join(sorted(sig + little))
    pc = [f"{a}{b} {part[a+b]}" for i, a in enumerate(car) for b in car[i+1:] if a+b in part]
    by = collections.OrderedDict()
    for r in src[k]:
        if r['game'] not in by: by[r['game']] = f"{r['game']}: {r['card_1']} -> {r['card_2']}"
    w.writerow([name, rule, f"{k[0]} + {k[1]}", sig, little, ', '.join(pc), feed, ' | '.join(list(by.values())[:4]), new, NOT.get(name, '')])
