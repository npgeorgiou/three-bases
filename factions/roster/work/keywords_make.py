"""Step 8: the keyword pool. Each keyword: name, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE; the line above each says which finding it comes from
K = [
# B: kill-all and destroy cards set off units that leave a unit where they died (Circle of Desiccation -> Grimes, Doomsday -> Rakoan Shield Mates, Scorch -> Penitent; 8 games). Moment: Death. Game thing: the front cell keeps its dot.
("Husk","destroy summon","Death: a unit with 0 strength, defence equal to my supply, supply 1 and no text is placed in each cell I stood in.","My own destroy and kill-all cards set it off (B); a partner's damage to many does too.",""),
# B: destroy cards set off units that give resource when they die (Crossbones -> Mana Deathgrip, Doomsday -> Rakoan Reveller, Adder -> Raccoon; 7 games). Moment: Death. Game thing: lane supply, then carry-over.
("Tithe","destroy resource_gain","Death: my lane gains supply equal to my supply, up to 12.","My own cards that kill my units set it off (B); unspent, it fills carry-over at round end.",""),
# B: giving up units feeds units that grow when allies die (Darkfire Sacrifice -> Azure Horn Shaman, Shaytan Assassin -> Verduran Emissary, Ouroboros -> Necromancer; 7 games). Moment: an ally dies.
("Gorge","sacrifice stat_gain","Whenever an ally in my lane dies, I gain +1|+1.","Husk and Tithe units dying in its lane grow it (B).",""),
# D: units that strike at once make kills that units turn into resource (Hollow Grovekeeper -> Mana Deathgrip, Boulder Thrower -> Blood Obelisk, Hydra -> Raccoon; 4 games). Moment: my attack kills. Game thing: lane supply; the dead enemy's lane earns less.
("Spoils","attack_now base_resource_gain","The first time each round my attack kills an enemy, my lane gains supply equal to that enemy's supply, up to 12.","Challenge weakens the enemy first (D); Mettle units survive to attack again next round (D).",""),
# D: units that survive damage grow (Unlikely Hero -> Gabrian Warden, Kaedweni Cavalry -> Watchman, Legion General -> Lord Eldred; 3 games). Moment: I survive damage. Game thing: the front unit holding the dot is the one struck.
("Mettle","attack_gain damage_reduction","Whenever I take damage and survive, I gain +1 strength.","Challenge makes it take damage on purpose (B, D).",""),
# B, D: units that fight an enemy grow (Ethereal Blades -> Bloodsworn Gambler, Cithria the Bold -> The List, Tegor the Vengeful -> Lunatic Lunas; 3 games). Moment: Place. Game thing: the facing enemy is the one that cancels my dot.
("Challenge","attack_gain fight_enemy","Place: I and the enemy facing me strike each other.","Mettle units grow from it (D); Gorge units grow when the challenger dies (B).",""),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {}
S = list(csv.DictReader(open('work/synergies.tsv'), delimiter='\t'))
syn = collections.defaultdict(set)
for r in S: syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
src = collections.defaultdict(list)
import re, sys
sys.path.insert(0, 'work'); from real_links import FAKE
for r in csv.DictReader(open('work/synergy_cards.tsv'), delimiter='\t'):
    if not FAKE.search(r['link']): src[(r['a'], r['b'])].append(r)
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
