"""Step 8: the keyword pool. Each keyword: name, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE; the line above each says which finding it comes from
K = [
# part 1: damage to many on death, some taking the amount from a stat of the unit (Atrocity, Boulder Thrower)
("Burst","aoe_damage sacrifice","Death: I deal damage equal to my strength to each enemy in my reach.","Needs my own cards to kill it where enemies stand in its reach: Offer (B, C, G), Pyre (G).",""),
# part 1: giving up a unit is paid back; +2 for each unit destroyed (Glustyworp); the given-up units come back (Nether Summoning -> Darkfire Sacrifice)
("Offer","revive sacrifice","Place: you may choose an ally adjacent to me. It dies, and I gain +X|+X, X being its supply.","Needs allies beside it worth giving up: Spawn (I, K) and Wake (B) leave units behind; the dead come back with Revenant (C, H, L).",""),
# part 1: units that make units when they die (Remnant Host makes 2; Twin of Wax's take its strength)
("Spawn","sacrifice summon","Death: two 1-cell units with my strength, 1 defence, supply 1 and no text are placed in free cells adjacent to my cells.","Needs to die: Offer (B, C, G) and Pyre (G) kill it; the units it leaves feed Offer.",""),
# part 2: damage to each enemy beside the target (Boulder Thrower, Victors of the Melee); Kaptain's idea: on hit, damage the struck unit's neighbours
("Splash","aoe_damage ping","When I strike an enemy, each other enemy adjacent to it takes damage equal to my supply.","Needs enemies standing together: Shove (H, J, K) and Switch (J) put them side by side.",""),
# part 3: push a column back and damage it (Flaming Stream, Crypt Builder); units pushed into each other take damage (Into the Breach)
("Shove","aoe_damage forced_movement","Place: the enemy facing me is pushed one cell back. If that cell is taken, it and the unit there each take damage equal to my supply.","Needs enemies two rows deep: Splash (E, H, K) and Rake (E, G, J) then hit the units pushed together.","NEW RULE: an enemy pushed in its own camp moves one cell away from the base, keeping its orientation; a unit of several cells moves only if all the cells it moves into are free, else it stays and the damage is dealt."),
# part 2: lines of fire that hit a whole column (Into the Breach's beams, Flaming Stampede); push into a line, then hit the line
("Rake","aoe_damage positional","Place: I deal damage equal to my supply to each enemy in my column of the enemy camp.","Needs enemies lined up in one column: Shove (H, J, K) and Switch (J) line them up.",""),
# part 3: units tougher beside allies (Snowmasons, Necromancer's Tome, Shield-Tank)
("Brace","defence_gain positional","I have +1 defence for each ally adjacent to me.","Needs allies around it: Spawn (I, K) and Wake (B) fill the cells; Rally (A, D, I) grows the same row.",""),
# part 2: heal at each round start (Regeneration; Suntide Maiden fully heals itself)
("Mend","defence_gain heal","At round start, I restore all my lost shields.","Needs to lose shields and survive: Duel (D, L) and Bleed (H) hurt it; Scar (H, I) gains from the same hits.",""),
# part 3: the next damage is stopped (Barrier, Shield, Forcefield), Forcefield comes back each turn
("Ward","defence_gain shield","The first damage I take each round is stopped.","Needs hits to stop: it stands at the front, and Guard (A) draws hits to units that can take them.","NEW RULE: damage that is stopped breaks no shields and counts as no damage."),
# part 3: return a nearby unit to hand (Orbrider, Sandswirl Reader), the cards at their location (Beast, Toxin)
("Recall","positional return_from_board","Place: you may return one other ally adjacent to me with supply no more than mine to your hand.","Needs allies with Place effects worth playing again: Salvo (E), Rake (E, G, J), Encore (F, K).","NEW RULE: a unit returned to hand goes back as its card, with its printed stats; with 10 cards in hand it goes to the discard pile."),
# part 1: discard units, then bring a discarded unit back (Colleen Wing -> Khonshu, Kambi -> Fucusya, Aloof Travelers -> Harrowing Return)
("Revenant","discard revive","Place: place a unit with less supply than mine from your discard pile into a free cell adjacent to me.","Needs units in the discard pile: Sift (C) discards them, Offer (B, C, G) and Bleed (H) kill them.","NEW RULE: placing from your discard pile costs nothing, is a Place (its Place effects fire), and the unit stands in my lane."),
# part 2: a row of allies grows together (Lyrian Scytheman -> Uprising)
("Rally","attack_gain defence_gain","Place: other allies in my row gain +1|+1.","Needs a row of allies: Brace (G, I, L) and Spawn (I, K) units fill rows.",""),
# part 2: +0|+2, then the ally and an enemy strike each other (Gentlemen's Duel)
("Duel","defence_gain fight_enemy","Place: I gain +2 defence, then I and one enemy in my reach strike each other.","Needs to survive the fight: Ward (D, I, L) and Mend (A, G, L) keep it alive.",""),
# part 2: +4|+4 and attack again (Champions' Strength, Runeterra's Rally)
("Press","defence_gain extra_turn","The first time each round I kill an enemy with an attack, I gain +1|+1 and may attack once more this round.","Needs kills: Pierce (L) and Duel (D, L) weaken the enemy first.","NEW RULE: a unit attacks a second time in a round; the second attack costs its supply like the first."),
# part 3: hurts itself or is hurt and grows (Crimson Bloodletter, Wild Avenger); Kaptain's idea: units that do something when they survive damage
("Scar","friendly_fire permanent_growth","Whenever I take damage and survive, I gain +1 strength.","Needs my own cards to hurt it without killing it: Bleed (H) and Duel (D, L); Mend (A, G, L) and Haven (L) restore it for the next hit.",""),
# part 2: Deploy effects again (Dandelion: Poet -> Syanna), play twice (Omniscience -> Necronomicon)
("Encore","free_play repeat_trigger","Place: the Place effects of one ally adjacent to me with less supply than mine happen again.","Needs allies with strong Place effects: Salvo (E), Rake (E, G, J), Recall (G, I, J).",""),
# part 2: growth that keeps coming while the unit stays (Wild Avenger; the plant that grows where it stands)
("Rooted","defence_gain immobilize","Immobile. At round end, I gain +1 defence.","Needs time and a base worth holding: Guard (A) pulls the hits onto it; Mend (A, G, L) restores it.",""),
# part 2: Provoke and Taunt make the enemies around attack the taunting unit first
("Guard","defence_gain taunt","Enemies that can attack me can't strike my other allies.","Needs defence: Rooted (A), Mend (A, G, L) and Brace (G, I, L) raise it.","NEW RULE: a unit the enemy must strike first: an enemy that has me in reach may attack, or strike with an ability, only me among my side's units."),
# part 1: kill-all cards set off units that put a unit where they died (Rakoan Shield Mates, Shady Ghoul's grows with its level); Necrotic Sphere does both
("Wake","board_wipe summon","Death: a unit with 0 strength, defence equal to my supply, supply 1 and no text is placed in each cell I stood in.","Needs my side to die all at once: Pyre (G) and Burst (B, C, G, K) clear the board; Offer (B, C, G) kills one at a time.",""),
# part 2: damage to all enemies and draw (Dark Crystal), each enemy death gives a card (Gremlin Horn)
("Glean","aoe_damage draw","The first time each round an enemy dies in my lane, draw 1.","Needs enemies to die in its lane: Splash (E, H, K), Rake (E, G, J) and Scorch (E) hit many.",""),
# part 2: a kill gives resource (Mana Deathgrip, Hollow Grovekeeper, Boulder Thrower -> Blood Obelisk)
("Oath","attack_now base_resource_gain","The first time each round I kill an enemy with an attack, my lane gains supply equal to that enemy's supply, up to 12.","Needs kills by attacks: Duel (D, L) weakens, Press (D, L) attacks again.",""),
# part 2: damage from a unit at each turn start (Venomfall Spire, Obelisk of Souls)
("Scorch","damage damage_over_time","At round start, I deal damage equal to my supply to the enemy facing me.","Needs time on the board: Ward (D, I, L) and Guard (A) keep it alive.",""),
# part 2: a card makes a copy of itself (Legion, Multiple Man); Kaptain's idea: a spell that puts a copy of itself in hand
("Echo","copy generate_cards","When I am played, a copy of me without Echo goes into your hand.","Needs strong cards to copy: Encore (F, K) repeats their Place.","NEW RULE: with 10 cards in hand the copy is not made."),
# part 2: fill the enemy's hand (Rapala), put a card on top of his deck (Cynthia), rocks and traps in his deck (Korg, Malicious Finch)
("Clog","free_play junk_cards","Place: put a Clutter on top of the enemy's deck. Clutter: a card that does nothing; playing it costs 0 and takes his turn.","Needs the enemy's draws to matter: Echo (F) fills my hand while his draws give Clutter.","NEW RULE: junk cards: Clutter is a card with no effect; it counts toward the hand limit and leaves the hand only when played."),
# part 3: doubles a unit beside it (Blood Baronette), row doublers (Gwent)
("Kindle","positional stat_multiply","Place: the ally directly in front of me doubles its strength.","Needs a strong ally in front: Rally (A, D, I) and Scar (H, I) grow it first.",""),
# part 3: damages itself and an enemy (Dimun Warship); own units hurt for what their death brings back; Kaptain's idea: on summon, damage to friend and enemy
("Bleed","friendly_fire revive","Place: I deal damage equal to my supply to the enemy facing me and to one ally adjacent to me.","Needs allies that gain from being hurt or killed: Scar (H, I) grows, Cling (H) and Revenant (C, H, L) bring back.",""),
# part 3: returns and eats an ally (Ruehin), its death takes a friendly unit with it (Khanuum-ka)
("Molt","cheat_death sacrifice","When I would die, the ally adjacent to me with the least supply dies instead, and I restore all my lost shields.","Needs allies beside it to give up: Spawn (I, K) and Wake (B) leave them.","NEW RULE: a death replaced: the unit that would die stays; the first ally in resolution order among those with the least supply dies."),
# part 3: moving enemies about the board (Flash Wind, Desert Twister, Into the Breach's pulls), moving the front unit back (Vine Grasp)
("Switch","forced_movement positional","Place: move the enemy facing me, if its supply is no more than mine, to a free cell of its camp.","Needs enemies worth moving: Rake (E, G, J) and Splash (E, H, K) hit the line it makes.","NEW RULE: moving an enemy: it goes to a free cell of its own camp in its lane, in any orientation, chosen by the unit's owner; it pays nothing."),
# part 3: returning an enemy to hand (recalls), with a swap: both sides give back a unit (Defiant Dance -> Gorlith, Ardal aep Dahy -> Baccala)
("Gust","bounce_enemy swap","Place: if the enemy facing me has supply no more than mine, it returns to its owner's hand and I return to yours.","Needs a free turn to place me again: cheap allies hold the cells meanwhile; Echo (F) gives a second copy.","NEW RULE: a unit returned to hand goes back as its card, with its printed stats; with 10 cards in hand it goes to the discard pile."),
# part 3: seizes a unit with power up to a count (Geralt: Axii, Master of Puppets)
("Snatch","movement steal","Place: the enemy facing me becomes mine if its supply is less than mine.","Needs enemies weaker than it and free cells: Splash (E, H, K) and Scorch (E) wear them down.","NEW RULE: where a taken unit goes: it moves to a free cell of my camp in the same lane, in any orientation, keeping its damage; with no free cell nothing happens."),
# part 3: moves an ally at once (Siege Ladder), Rush; Kaptain's idea: on placement, throw a unit to another cell of my lane
("Scurry","haste movement","Place: move one ally in my lane with supply no more than mine to a free cell, at no cost.","Needs allies whose place matters: Kindle (G), Brace (G, I, L) and Rally (A, D, I) rows.",""),
# part 3: Overwhelm, Trample; Kaptain's words: the rest of the hit goes into the unit behind
("Pierce","defence_gain excess_damage","When I strike and kill an enemy, the rest of my strength hits the enemy directly behind it.","Needs enemies one behind the other: Shove (H, J, K) pushes them together.",""),
# part 1: units that give resource when they die, killed by destroy cards (Deathwish Ghoul -> Doomsday); Death's Desire gives its cost
("Ebb","base_resource_gain destroy","Death: my lane gains supply equal to my supply, up to 12.","Needs to die: Offer (B, C, G) and Pyre (G) kill it.",""),
# part 2: draw, then discard the same number (Birna Bran, Offering Token)
("Sift","discard draw","Place: draw 1, then discard 1.","Feeds cards that gain from the discard pile: Revenant (C, H, L).",""),
# part 2: damage taken turned into strength (Apex Imp), Armor; Kaptain's idea: only units with 3 or more strength can hit me
("Stalwart","attack_gain damage_reduction","Damage to me that is less than my strength is stopped.","Needs strength: Rally (A, D, I) and Kindle (G) raise it.","NEW RULE: damage that is stopped breaks no shields and counts as no damage."),
# part 2: attack on arrival (Rush, Enrage Shot); Kaptain's idea: units that deal damage on placement
("Salvo","attack_now damage","Place: I strike one enemy in my reach, at no cost.","Needs enemies in reach when it arrives: Switch (J) pulls them in front.",""),
# part 3: destroy everything in an area, own units too (Aperion's Claim, Necrotic Sphere, Self-Destruct)
("Pyre","board_wipe positional","Place: every other unit in my reach, ally or enemy, with less supply than mine dies.","Needs units with Death effects on my side: Burst (B, C, G, K), Spawn (I, K), Wake (B).",""),
# part 3: comes back when destroyed (Wolverine), respawns beside where it died (Diehards), to the same row (Dettlaff)
("Cling","cheat_death revive","Death: I come back in a free cell adjacent to where I stood, with 1 defence and without Cling.","Needs to die: Bleed (H) and Offer (B, C, G) kill it.",""),
# part 3: moves after attacking (Grappling Hook), Sprinter
("Pounce","attack_now movement","After I attack, I move to a free cell of my camp at no cost.","Needs free cells to step back to: Recall (G, I, J) clears them.",""),
# part 3: heals the allies around it at each turn end (Lux Ignis), restores the units around it (Temple of Time)
("Haven","positional regeneration","At round end, allies adjacent to me restore all their lost shields.","Needs hurt allies around it: Duel (D, L), Bleed (H) and Scar (H, I) hurt them.",""),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {'Spawn': 'B', 'Mend': 'L', 'Ward': 'D', 'Cling': 'CI'}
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
