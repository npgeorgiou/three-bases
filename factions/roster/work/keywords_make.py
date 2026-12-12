"""Step 8: the keyword pool. Each keyword: name, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE
K = [
("Burst","aoe_damage sacrifice","When I die, I deal damage equal to my defence before the hit that killed me to every enemy unit I could strike.","Needs my units to die: Offer (B, G), Spawn units given up (K), enemy strikes. Gains: B and K kill their own units; C and G carry a few.",""),
("Rise","aoe_damage revive","When I die, I come back in my cell at the next round start with half my strength and defence (rounded up), if the cell is free and my lane can pay my supply, and lose Rise.","Needs my units to die: Bleed and hits on everything (H), Offer (G, B, C). H makes the deaths for itself; B's Offer feeds G's and H's Rise in a mixed deck.","NEW RULE: the lane pays my supply to bring me back"),
("Offer","revive sacrifice","Offer N: I can be placed only if my lane has N allies; when I am placed, N allies of your choice in my lane die.","Makes deaths for Burst, Rise, Wake and Revenant. Needs cheap allies in the lane: Spawn units (B), returned Rise units (G).","NEW RULE: a card that can be placed only with N allies in the lane"),
("Spawn","sacrifice summon","Place: put a unit in each free cell beside me in my row. Each has half my strength and defence (rounded up) and supply 1.","Makes cheap units that hold dots and are given up for Offer, Burst and Molt (I).",""),
("Splash","aoe_damage ping","When I deal damage to an enemy unit, every enemy unit beside it in its camp takes 1 damage.","Needs units that deal damage: E's guns, H's Bleed, K's small hits.",""),
("Shove","aoe_damage forced_movement","Place: the enemy unit facing me is pushed one row back, if that cell is free.","Pushes the unit that cancels my dot out of the front row; then hits on a row (H, K) find units lined up.",""),
("Rake","aoe_damage positional","My strikes also hit every other enemy unit in the column of the unit I strike.","Needs enemies stacked in one column: Shove (J) pushes front units back into the column behind.",""),
("Brace","defence_gain positional","While an ally stands directly beside me in my row, I have +0|+1.","Needs allies side by side in the front row: Spawn (K), L's and G's lines of units.",""),
("Mend","defence_gain heal","At each round start, I restore 1 lost shield.","Needs units the enemy hurt but did not kill: A's units that can't move, L's front units.",""),
("Ward","defence_gain shield","The first hit I take is stopped, then I lose Ward.","Gains from fights: D's Duel units strike and are struck; L restores Ward with its cards.",""),
("Recall","positional return_from_board","At round end, you may return me to your hand.","Needs Place effects worth firing again: Shove, Switch (J), Offer (G); I places a returned unit in a better cell to grow.",""),
("Revenant","discard revive","You can place me from your discard pile; I cost 1 more there.","Needs me in the discard pile: discarding (C), deaths from Bleed (H), Offer.","NEW RULE: placing a card from the discard pile."),
("Rally","attack_gain defence_gain","Place: every ally in my row gains +1|+1.","Needs allies in the same row: A's rooted front row, I's growing units, D's front units.",""),
("Duel","defence_gain fight_enemy","Place: I fight the enemy unit facing me: we strike each other at once.","Needs defence to survive the fight: Ward (D, L), Rally (D).",""),
("Press","defence_gain extra_turn","Place: you take another action before the enemy acts.","Lets Duel or a second unit happen before the enemy can answer.","NEW RULE: two actions in one turn."),
("Scar","friendly_fire permanent_growth","Each time I am damaged and survive, I gain +1 strength.","Needs damage on my own units: Bleed and hits on everything (H) feed H's and I's Scar units.",""),
("Encore","free_play repeat_trigger","My Place effect happens twice.","Needs good Place effects: Echo copies (F), Spawn (K).",""),
("Rooted","defence_gain immobilize","Immobile. At each round start, I gain +0|+1.","",""),
("Guard","defence_gain taunt","An enemy that could strike me must strike a unit with Guard first.","","NEW RULE: a unit the enemy must strike first."),
("Wake","board_wipe summon","When I die, a unit is put in each cell I covered. Each has my strength and defence shared among those cells (rounded up, at least 1|1) and supply 1.","",""),
("Glean","aoe_damage draw","The first time each round an enemy unit dies in my lane, draw a card.","",""),
("Oath","attack_now base_resource_gain","The first time each round I strike, my lane gains 1 supply (up to 12).","",""),
("Scorch","damage damage_over_time","An enemy unit I damage loses 1 more shield at the next round start.","",""),
("Echo","copy generate_cards","Place: put a copy of me without Echo into your hand.","",""),
("Clog","free_play junk_cards","Place: put a Junk card into the enemy's hand: it costs 1 and does nothing.","","NEW RULE: Junk cards."),
("Kindle","positional stat_multiply","While I stand in the front row, my strength is doubled.","",""),
("Bleed","friendly_fire revive","At each round start, I deal 1 damage to every unit beside me, my own too.","",""),
("Molt","cheat_death sacrifice","The first time each round I would die, an ally beside me dies instead and I gain +1|+1.","",""),
("Switch","bounce_enemy swap","Place: the enemy unit facing me trades cells with an enemy unit behind it.","",""),
("Snatch","movement steal","Place: if the enemy unit facing me costs less than me, it becomes mine and moves to a free cell of my camp in this lane.","","NEW RULE: where a taken unit goes."),
("Scurry","haste movement","The round I am placed, my move costs nothing.","",""),
("Pierce","defence_gain excess_damage","When my strike kills a unit, the damage left over hits the unit behind it.","",""),
("Ebb","base_resource_gain destroy","When I die, my lane gains supply equal to half my supply, rounded up (up to 12).","",""),
("Sift","discard draw","Place: discard a card from your hand, then draw a card.","",""),
("Stalwart","attack_gain damage_reduction","I take 1 less damage from each hit. Each time an enemy hits me and I survive, I gain +1 strength.","",""),
("Salvo","attack_now damage","Place: I deal 1 damage to the nearest enemy unit in my column.","",""),
("Pyre","board_wipe positional","When I die, I deal 2 damage to every unit in my row and in the enemy row facing it.","",""),
("Cling","cheat_death revive","The first time I would die, I stay with 1 shield instead, then I lose Cling.","",""),
("Pounce","attack_now movement","After I move, my next attack this round costs nothing.","",""),
("Gust","forced_movement positional","Place: move the enemy unit facing me to a free cell of your choice in his camp in this lane.","",""),
("Haven","positional regeneration","At each round start, every ally beside me restores 1 lost shield.","",""),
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
