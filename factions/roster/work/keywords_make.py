"""Step 8: the keyword pool. Each keyword: name, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE
K = [
("Burst","aoe_damage sacrifice","When I die, I deal damage equal to my defence before the hit that killed me to every enemy unit I could strike.","Needs my units to die: Offer (B, C, G) and Pyre (G) kill them, K gives up the units it puts, enemy strikes. B and K make the deaths, C and G carry a few.",""),
("Offer","revive sacrifice","Offer N: I can be placed only if my lane has N allies; when I am placed, N allies of your choice in my lane die.","Makes deaths for Burst, Ebb, Wake and Revenant. Needs cheap allies in the lane: Wake units (B), Spawn units (K, I).","NEW RULE: a card that can be placed only with N allies in the lane"),
("Spawn","sacrifice summon","Place: put a unit in each free cell beside me in my row. Each has half my strength and defence (rounded up) and supply 1.","Makes cheap units that hold dots and are given up for Offer and Burst, or die for Molt (I); Rally and Brace count them.",""),
("Splash","aoe_damage ping","When I damage an enemy unit, every other enemy unit around it takes half that damage, rounded up.","Needs units that deal damage often: E's guns (Scorch, Salvo), H's Bleed, K's small hits. Gains from enemies packed together: Snatch and Shove (K) leave them side by side.",""),
("Shove","aoe_damage forced_movement","Place: each enemy unit facing me is pushed one row back. One that can't be pushed (the cell behind it is taken, or it stands in the back row) takes damage equal to my strength, and so does the unit behind it.","Empties the front cell that cancels my dot. Pushed units line up in the column for Rake (E, J) and Pierce (L); a full camp turns the push into damage.",""),
("Rake","aoe_damage positional","My strikes also hit every other enemy unit in the column of the unit I strike.","Needs enemies stacked in one column: Shove (H, J, K) and Switch (J) put them there; E's Ranged guns strike from the back row.",""),
("Brace","defence_gain positional","I have +1 defence for each ally around me.","Needs allies packed around it: Spawn (I, K, L) fills the cells beside it, G's rows of units, L's shields keep the neighbours alive.",""),
("Mend","defence_gain heal","At each round start, I restore all my lost shields.","Needs damage that does not kill: Rooted and Guard (A) take the hits, G's units survive the round; Stalwart (D) leaves units hurt but alive.",""),
("Ward","defence_gain shield","The first time each round I would take damage, I take none.","Gains from units that must be hit twice a round: L's front units, I's growing units that must live to grow.",""),
("Recall","positional return_from_board","Place: return an ally around me to your hand.","Needs allies whose Place is worth firing again: Shove and Switch (J), Gust (J), Offer (G); I places the returned unit again in a cell where it grows.",""),
("Revenant","discard revive","You can place me from your discard pile; I cost 1 more there.","Needs me in the discard pile: Sift (C) discards, Bleed (H) and Offer kill.","NEW RULE: placing a card from the discard pile."),
("Rally","attack_gain defence_gain","Place: every other ally in my row gains +1|+1 for each ally with Rally in my row, me included.","Needs allies in the same row: A's Rooted front row, D's front units, I's units that keep growing; Spawn (I) fills the row.",""),
("Duel","defence_gain fight_enemy","Place: I and an enemy unit I could strike strike each other at once.","Needs defence to survive the fight: Stalwart (D), Ward (L); a kill pays Oath (D).",""),
("Press","defence_gain extra_turn","Place: you take another action at once, before the enemy acts; it can't be an action of mine.","Lets a second card or another unit's attack follow before the enemy can answer: a Duel unit (D, L) placed right after, or an attack by a unit already standing.","NEW RULE: two actions in one turn."),
("Scar","friendly_fire permanent_growth","Each time I survive damage, I gain strength equal to the damage I took.","Needs damage on my own units: Bleed (H) and H's hits on everything feed H's and I's Scar units; Mend and Haven heal them for the next hit.",""),
("Encore","free_play repeat_trigger","My Place effects happen twice.","Needs good Place effects: Echo (F) copies, Spawn (K), Salvo and Shove.",""),
("Rooted","defence_gain immobilize","Immobile. At each round start, I gain defence equal to half my supply, rounded up.","Needs to be placed where it should stay: the front cell that holds a dot. Guard (A) keeps the hits on it; Haven (L) restores its lost shields.",""),
("Guard","defence_gain taunt","Enemy units that could strike me can't move and can't strike my other units in this lane.","Needs a unit tough enough to take every hit: Rooted (A) grows it, Mend and Haven restore it.","NEW RULE: enemy units that can't strike my other units while they could strike me."),
("Wake","board_wipe summon","When I die, a unit is put in each cell I covered. Each has my strength and defence shared among those cells (rounded up, at least 1|1) and supply 1.","Needs my units to die: Offer, enemy strikes, lane wipes. The units it leaves hold the dots and pay for Offer.",""),
("Glean","aoe_damage draw","The first time each round enemy units in my lane die, draw a card for each enemy unit that died then (at most 2).","Needs enemy units to die together: C's damage to many, Burst (B, C) and Splash.",""),
("Oath","attack_now base_resource_gain","When my strike kills an enemy unit, my lane gains supply equal to its supply (up to 12).","Needs strikes that kill: Duel (D) fights on Place, Pounce (I) attacks for free.",""),
("Scorch","damage damage_over_time","At each round start, I deal damage equal to my strength to each enemy unit facing me.","Needs to live through rounds: a gun in the back row, out of melee reach. Splash (E) spreads each hit.",""),
("Echo","copy generate_cards","Place: put a copy of me without Echo into your hand.","Feeds Encore (F, K): each copy is a Place played again later.",""),
("Clog","free_play junk_cards","Place: put Junk on top of the enemy's deck, one for every 2 supply I have (rounded up). Junk can't be played; when he draws it, it goes to his discard pile.","Costs the enemy his draws for the next rounds; Encore (F) puts twice as much.","NEW RULE: Junk cards."),
("Kindle","positional stat_multiply","While I stand in the front row, my strength is doubled.","Needs strength to double: G's cards that give strength when allies die; Rally (A, D, I) and Scar (H, I) grow it first.",""),
("Bleed","friendly_fire revive","At each round start, I deal damage equal to half my strength (rounded up) to every other unit around me and every enemy unit I could strike, my own units too.","Makes damage for Scar (H, I) and deaths for Cling and Revenant (H); Mend and Haven heal what survives.",""),
("Molt","cheat_death sacrifice","When I would die, an ally directly behind me dies instead (the first, left to right) and I restore all my lost shields.","Needs a cheap ally behind it: Spawn (I, K) and Wake (B) units fill the cell behind.",""),
("Switch","forced_movement positional","Place: each enemy unit facing me trades cells with the enemy unit behind it.","Pulls a back-row unit into the front row, where melee units reach it; Rake (E, J) then hits the whole column.",""),
("Gust","bounce_enemy swap","Place: each enemy unit facing me returns to his hand if its supply is no more than mine.","Empties the cell that cancels my dot; Recall (J) brings my Gust unit back to hand to place it again.",""),
("Snatch","movement steal","Place: each enemy unit facing me whose supply is less than mine becomes mine and moves to a free cell of my camp in this lane (if none is free, it stays his).","Needs a free cell in my camp: K gives up its summoned units (Offer, Burst). A taken unit can be given up too.","NEW RULE: where a taken unit goes."),
("Scurry","haste movement","The round I am placed, my moves cost nothing.","Moves a unit into the empty front cell the round it arrives; Pounce (I) then gives a free attack after the move.",""),
("Pierce","defence_gain excess_damage","When my strike kills a unit, the damage left over hits the unit behind it.","Needs enemies lined up in a column: Shove (H, J, K) and Switch (J); D's and L's tough strikers.",""),
("Ebb","base_resource_gain destroy","When I die, my lane gains supply equal to half my supply, rounded up (up to 12).","Needs my units to die: Offer, Pyre (G), enemy strikes; the supply pays for the next unit in that lane.",""),
("Sift","discard draw","Place: discard up to half my supply (rounded up) cards from your hand, then draw as many.","Puts Revenant cards (C, H, L) into the discard pile, where they can be placed.",""),
("Stalwart","attack_gain damage_reduction","No single hit deals me more than half my defence, rounded up.","Keeps a unit alive through a fight: Duel (D) and Scar (H, I) units live to strike again; Mend (A) restores what it lost.",""),
("Salvo","attack_now damage","Place: I strike an enemy unit I could strike.","A Ranged gun hits any enemy in the lane the turn it arrives; Splash (E, H, K) spreads the hit; Encore (F) strikes twice.",""),
("Pyre","board_wipe positional","Place: every other unit around me and every enemy unit I could strike dies if its defence is lower than my strength, my own units too.","Kills my cheap units for Burst and Offer's revive (G), and the enemy's small units beside them; Kindle (G) doubles the strength it compares.",""),
("Cling","cheat_death revive","When I die, I come back at once in the same cells, without Cling.","Comes back for another Place; Bleed (H) and Offer kill it on purpose.",""),
("Pounce","attack_now movement","After I move, my next attack this round costs nothing.","Needs a reason to move: Scurry (K) moves it for free, I's cards that grow a unit in a new cell.",""),
("Haven","positional regeneration","At each round start, every other ally around me restores all its lost shields.","Needs allies that survive hits beside it: Brace (L), Ward (L), Rooted (A).",""),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {'Spawn': 'B', 'Mend': 'L', 'Ward': 'D', 'Cling': 'I', 'Wake': 'IKL', 'Molt': 'C', 'Snatch': 'EJ', 'Scorch': 'H'}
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
