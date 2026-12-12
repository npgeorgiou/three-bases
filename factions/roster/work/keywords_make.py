"""Step 8.3: the keyword pool. Each keyword: name, its home faction, its moment, the jobs of the home faction's plan it does, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE, home faction, moment, jobs of the home faction's plan (plans.tsv);
# the line above each names its real card pairs, the game's thing it stands on, why it was chosen and how it plays.
K = [
# A. Heirloom. Real: Necrotic Sphere -> Carrion Collector (duelyst), Doomsday -> Verduran Emissary (faeria). Thing: the hand. Moment: a unit dies.
# Why: A's units are meant to be hit; a death still grows the next wall unit (Kaptain: enhancing cards). Play: 2-cost Heirloom front-middle;
# the enemy kills it; the 5-cost unit in hand gains 2 strength and lands next round to kill the killer; a plain 2-cost unit leaves nothing.
("Heirloom", "friendly_fire in_hand_buff", "When I die, the most expensive unit card in your hand gains my strength for good (on a tie, the one drawn first).",
 "any death sets it off: the enemy's attacks, B and K giving up their own units", "NEW RULE: a card in hand keeps a stat change", "A", "a unit dies", "take,remove"),
# A. Bulwark. Real: Golem Vanquisher -> Warblade (duelyst), Volcanic Colossus -> Earthfire Shaker (faeria). Thing: strikes and fixed damage.
# Why: a front unit that never attacks and punishes every hit (Kaptain: units that do something when they survive damage). Play: 3-cost
# Bulwark front-middle with high defence; the enemy attacks it with a 2-strength unit and it lives; that unit takes damage equal to
# Bulwark's defence and dies; the enemy must use spells or big units, which a plain unit of the same cost would not force.
("Bulwark", "cant_attack defence_gain", "I can't attack. When I'm hit and survive, I deal damage equal to my defence to the unit that hit me.",
 "enemy attacks set it off; L heals it so it lives through the next hit too", "", "A", "a unit is hit and survives", "hold,remove"),
# A. Root. Real: Lady Locke -> Golden Justicar (duelyst), Architect -> Devouring Plant (faeria). Thing: round end, cells touching.
# Why: the moment only this game has; the wall that stays put grows. Play: three units side by side in the front row that don't move;
# at round end the middle one gains 2 defence, the corners 1; the enemy's one action can't undo it; a plain unit stays the same.
("Root", "defence_gain immobilize", "At round end, if I didn't move this round, I gain +1 defence for each ally touching me, for good.",
 "any ally placed beside it: G's rows, L's units placed beside others", "", "A", "round end", "hold,take"),
# B. Wake. Real: Circle of Desiccation -> Grimes (duelyst), Doomsday -> Rakoan Shield Mates (faeria). Thing: front cells and dots.
# Why: a dying unit leaves a unit, so killing its front row costs it no dots. Play: 2-cost Wake front-left dies to an enemy attack;
# a Drowned with its strength stands in its cell and the dot stays; a plain unit's cell would be empty.
("Wake", "board_wipe summon", "When I die, a Drowned appears in my cell: one cell, my strength, 1 defence, supply 1, no text.",
 "any death: the enemy's attacks, F's and G's wipes, A giving up its units", "NEW RULE: a unit appears in a cell without being placed", "B", "a unit dies", "take,hold"),
# B. Requiem. Real: Ulrich -> Cyrus Engelkind Hemmelfart (gwent), Arnim Zola -> Misery (marvel snap). Thing: the discard pile, deaths.
# Why: giving up a unit pays twice. Play: B gives up a 1-cost Requiem unit whose Death effect deals 2 damage to the enemy facing it;
# it deals 2 twice and kills a 4-defence unit; a plain unit given up does it once.
("Requiem", "copy sacrifice", "When I die to one of your own cards, my Death effects happen twice.",
 "B's and I's cards that give up units; A's and H's hits on their own side", "", "B", "an effect repeats", "take,remove"),
# B. Tidebound. Real: Zurael, the Lifegiver -> Wasteland Wraith (duelyst), Sigrdrifa's Rite -> Disgraced Brawler (gwent). Thing: round start.
# Why: the moment only this game has; the enemy must banish it or meet it again. Play: Tidebound front-middle dies; at the next round
# start, before anyone acts, it stands in its cell again and gives its supply; only banishing stops it.
("Tidebound", "revive self_destruct", "When I die, I come back in my cell at the next round start, if it is free.",
 "any death; I and G give up their own units", "NEW RULE: a unit comes back from the discard pile at round start", "B", "round start", "hold,remove"),
# C. Sweep. Real: Flaming Stampede -> Fog (duelyst), Plague Bearer -> Village Elder (faeria). Thing: draws.
# Why: hitting the whole lane finds the next hit. Play: a 3-cost Sweep spell hits every enemy unit in the lane for 2; two 2-defence
# units die; it draws 1; a plain spell kills the same and leaves the hand one card shorter.
("Sweep", "aoe_damage draw", "If I kill 2 or more units at once, draw 1.",
 "E's damage leaves units low enough to die to the next hit", "", "C", "a unit dies", "remove,hold"),
# C. Ebb. Real: Blaze Hound -> Orbrider (duelyst), Cable -> Toxin (marvel snap). Thing: the hand.
# Why: taking a hurt unit back costs no card. Play: an enemy hits C's Ebb unit to 1 defence; C takes it back to hand, draws 1, and places
# it again in the lane the enemy left thin with its Place effect firing again.
("Ebb", "draw return_from_board", "The first time each round I return to your hand from the board, draw 1.",
 "C's and I's cards that take units back to hand; J sending units back", "", "C", "a unit returns to hand", "take,remove"),
# C. Undergrowth. Real: Kambi -> Fucusya (gwent), Colleen Wing -> Khonshu (marvel snap). Thing: round start, the hand, the discard pile.
# Why: the moment only this game has; a discard is not a lost card. Play: C discards Undergrowth to draw; at the next round start it
# stands in a back-row cell of the lane where C has fewest units and gives its supply there.
("Undergrowth", "discard revive", "When I'm discarded from your hand, I come back at the next round start in a free back-row cell of the lane where you have the fewest units.",
 "C's and H's discards; the enemy making C discard", "NEW RULE: a unit comes back from the discard pile at round start", "C", "round start", "hold,take"),
# D. Spoils. Real: Hollow Grovekeeper -> Mana Deathgrip (duelyst), Boulder Thrower -> Blood Obelisk (faeria). Thing: supply per lane.
# Why: a kill early pays for the next unit in that lane. Play: D's 3-cost Spoils unit attacks and kills a 2-supply unit; D's lane gains
# 2 supply; D places another unit there the same round while the enemy's lane lost its income.
("Spoils", "attack_now base_resource_gain", "When I kill a unit with my attack, my lane gains supply equal to that unit's supply (up to 12).",
 "K's units that attack at once; any ally that softens the unit first", "", "D", "my unit kills", "take,hold"),
# D. Oath. Real: Bloodsworn Gambler -> Stygian Observer (duelyst), Deepwood Stalker -> Verduran Emissary (faeria). Thing: the hand, deaths.
# Why: the fight earlier in the round makes the next unit stronger. Play: D's fights kill two enemy units in lane 1; D places Oath there
# with +2 strength and it attacks the next unit; a plain unit placed then would be smaller.
("Oath", "fight_enemy in_hand_buff", "When I'm placed, I gain +1 strength for good for each enemy unit that died in this lane this round.",
 "E's and K's damage killing units in the lane", "", "D", "a unit is placed", "take,remove"),
# D, I, L. Vigil. Real: Eredon, Voice of All -> Ulani, Defender of Oversky (faeria), Immortals -> Knight-Errant (gwent). Thing: shields, round start.
# Why: the moment only this game has; shields lost in a fight come back before the round. Play: Vigil front-middle loses its 2 shields
# to small hits; at round start both are back, so the enemy spends the round breaking them again.
("Vigil", "defence_gain shield", "At round start, I get back every shield I lost.",
 "any hit that breaks shields; H's and C's small hits break them, Vigil gives them back", "", "D", "round start", "hold,remove"),
# E. Volley. Real: Crimson Coil -> Ion (duelyst), Volcanic Colossus -> Earthfire Shaker (faeria). Thing: strikes and fixed damage, reach.
# Why: damage lands before the enemy can act (Kaptain: units that deal damage on placement). Play: 3-cost Volley in the back row deals
# 3 damage to the enemy front unit at once and kills it; a plain back-row unit reaches nothing.
("Volley", "attack_now damage", "When I'm placed, I deal damage equal to my supply to an enemy unit in my lane.",
 "F's and J's cards that place units again; L's free plays", "", "E", "a unit is placed", "take,remove"),
# E. Smoulder. Real: Regis -> Sigvald (gwent), Flame Thrower -> Heat Converter (into the breach). Thing: round start, the column.
# Why: the moment only this game has; the enemy's front is hit every round before he acts. Play: Smoulder in the back row of lane 2;
# at each round start it deals its strength to the nearest enemy in its column, so the enemy must spend his first action there.
("Smoulder", "damage damage_over_time", "At round start, I deal damage equal to my strength to the nearest enemy unit in my column.",
 "J pulling enemy units into the column; any ally that softens the unit", "", "E", "round start", "remove,hold"),
# E. Sentry. Real: Volcanic Colossus -> Earthfire Shaker (faeria), Thaler -> Carlo Varese (gwent). Thing: bases changing owner.
# Why: the moment only this game has; taking E's base costs the unit that took it. Play: the enemy places a unit that cancels E's dot and
# takes the base; Sentry deals its strength to the unit facing it and kills it; the base comes back at once.
("Sentry", "cant_attack damage", "I can't attack. When the enemy takes this lane's base, I deal damage equal to my strength to the enemy unit facing me.",
 "the enemy's own action sets it off; A's tough units keep E's dots up until he must take the base", "", "E", "a base changes owner", "hold,take"),
# F. Clutter. Real: Gorthur Gvaed -> Viper Witcher Alchemist (gwent), Agatha Harkness -> Korg (marvel snap). Thing: the hand, the hand limit.
# Why: every free play fills the enemy's hand with junk, so his draws stop at 10. Play: F puts a Clutter unit into play for free; the
# enemy gets a Junk card; at 10 cards he draws nothing and must spend actions playing Junk.
("Clutter", "free_play junk_cards", "When I'm put into play for free, put a Junk card into the enemy's hand (cost 1, no text, discarded when played).",
 "F's, K's and L's cards that put units into play for free", "NEW RULE: a made card in the enemy's hand", "F", "a unit is placed", "hold,take"),
# F. Refrain. Real: Alcuin Fugitive -> Duskweaver (duelyst), Gemshell Tortoise -> Gagana, Treasure Seeker (faeria). Thing: round start, the hand.
# Why: the moment only this game has; F plays more cards than the enemy can answer. Play: F casts a Refrain spell that kills a unit; at
# the next round start a copy without Refrain is in hand and kills the next one.
("Refrain", "copy generate_cards", "When I'm cast or placed, a copy of me without Refrain goes into your hand at the next round start.",
 "anyone playing the card; C's draws keep the hand moving", "NEW RULE: a made card", "F", "round start", "take,remove"),
# F. Ransom. Real: Hailstone Prison -> Rokadoptera (duelyst), Defiant Dance -> Treasure Seeker (runeterra). Thing: the hand.
# Why: sending a unit back also gives F a copy. Play: F sends the enemy's 4-cost unit back to hand; F gets a copy and places it in the
# empty cell next round; the enemy pays 4 again for his.
("Ransom", "bounce_enemy generate_cards", "When an enemy unit in my lane returns to his hand, a copy of it goes into your hand.",
 "F's and E's cards that send enemy units back", "NEW RULE: a made card", "F", "a unit returns to hand", "remove,hold"),
# G. Gorge. Real: Excelsious -> Life Coil (duelyst), Gabrian Noble -> Illusion of Grandeur (faeria). Thing: cells touching, unit size.
# Why: one big unit eats a small one and takes the lane. Play: a 1-cost unit, then Gorge beside it; Place gives the 1-cost unit up and
# Gorge's 3 strength becomes 6; it kills the enemy front unit next turn.
("Gorge", "positional stat_multiply", "When I'm placed, I may give up one ally touching me; if I do, my strength doubles for good.",
 "B's units that leave a unit when they die; any cheap ally beside it", "", "G", "a unit is placed", "take,remove"),
# G. Rowfeast. Real: Lady Locke -> Orbrider (duelyst), Ruunin, the Relentless -> Meteor (faeria). Thing: rows, round end.
# Why: the moment only this game has; a full row grows together. Play: Rowfeast with two allies in its row; at round end each ally gains
# 1 strength for good, so the row kills the enemy front next round.
("Rowfeast", "buff positional", "At round end, each other ally in my row gains +1 strength for good.",
 "any ally placed in the row: A's rooted units, B's Drowned", "", "G", "round end", "hold,take"),
# G. Bonewall. Real: Plasma Storm -> Azure Horn Shaman (duelyst), Doomsday -> Earthfire Shaker (faeria). Thing: deaths in the lane.
# Why: G's wipes and sacrifices make it tougher, so it lives through them. Play: G gives up two allies and a wipe kills three enemy
# units; Bonewall gains 5 defence and is the only unit left in the lane.
("Bonewall", "board_wipe defence_gain", "When another unit in my lane dies, I gain +1 defence for good.",
 "any death in the lane: the enemy's attacks, B's and F's wipes", "", "G", "a unit dies", "hold,remove"),
# H. Regrow. Real: Trinity Oath -> Lightchaser (duelyst), Redoubled Valor -> Retired Reckoner (runeterra). Thing: round end.
# Why: the moment only this game has; every hit H's units take, its own or the enemy's, turns into strength. Play: H's spell hits every
# unit in the lane for 2; Regrow lives; at round end it heals 2 and gains 2 strength for good.
("Regrow", "heal permanent_growth", "At round end, I heal all my damage and gain that much strength for good.",
 "H's and I's hits on their own side; any enemy hit it lives through", "", "H", "round end", "take,hold"),
# H. Reaver. Real: Hexclaw -> Blood Echoes (duelyst), Scorch -> Ruehin (gwent). Thing: the hand.
# Why: H's own hits never cost it a card. Play: H's spell kills its own Reaver and two enemy units; Reaver goes back to hand and is
# placed again next turn.
("Reaver", "friendly_fire revive", "When I die to damage from your own cards, I return to your hand.",
 "H's, I's and A's hits on their own side", "", "H", "a unit dies", "hold,remove"),
# H. Riptide. Real: Chaos Elemental -> Flaming Stampede (duelyst), Flash Wind -> Astral Weapon (faeria). Thing: cells, rows, front cells.
# Why: pushing clears the facing cells, and what can't move is hit (Kaptain: units that throw units). Play: Riptide placed front-middle
# pushes the enemy front unit one row back, emptying the cell facing it, and the ally behind it, which can't move, takes its strength.
("Riptide", "forced_movement friendly_fire", "When I'm placed, every unit touching me is pushed one cell straight away from me, yours too; each that can't move takes damage equal to my strength.",
 "J's and K's pulls and moves bring units next to it", "NEW RULE: pushing a unit", "H", "a unit is placed", "take,remove"),
# I. Molt. Real: Khanuum-ka -> Arid Unmaking (duelyst), Annoying Gnat -> Void Guardian (faeria). Thing: deaths.
# Why: the grown unit lives through the answer meant for it. Play: the enemy kills I's grown Molt unit with a spell; it survives with
# defence equal to its supply and attacks next turn.
("Molt", "cheat_death sacrifice", "The first time I would die, I survive instead with defence equal to my supply.",
 "B's and G's cards that give up units; H's hits on its own side", "", "I", "a unit dies", "hold,remove"),
# I. Shed. Real: Cosmic Flesh -> Sand Burrower (duelyst), Adamantium Infusion -> Toxin (marvel snap). Thing: the hand.
# Why: going back to hand makes it bigger for the next lane. Play: I takes its hurt 3-cost Shed unit back to hand; it gains 3 strength
# and is placed in the lane the enemy left thin.
("Shed", "attack_gain return_from_board", "When I return to your hand from the board, I gain +strength equal to my supply for good.",
 "C's and I's cards that take units back to hand; J sending units back", "NEW RULE: a card in hand keeps a stat change", "I", "a unit returns to hand", "take,remove"),
# I, K. Swell. Real: Geralt: Axii -> Kikimore Queen (gwent), Wiseclock -> Tough Cell (inscryption). Thing: unit size, round end.
# Why: the moment only this game has; a unit that moves grows into more cells (I's identity: changes shape). Play: Swell moves to the
# front-middle; at round end it grows into the free front-left cell and fills two front cells: two dots from one unit.
("Swell", "movement permanent_growth", "At round end, if I moved this round and a free cell touches me, I grow into that cell and gain defence equal to my supply, for good.",
 "A's and K's cards that move units", "NEW RULE: a unit grows into another cell", "I", "round end", "take,hold"),
# J. Retreat. Real: Corvus Glaive -> Toxin (marvel snap), Shellshocker -> Unworthy Soul (runeterra). Thing: carry-over, round end.
# Why: the moment only this game has; a hurt unit leaves before it dies and its supply is kept. Play: Retreat ends the round with 1
# defence; it goes back to hand and its lane gains its supply, which fills carry-over for the next round.
("Retreat", "base_resource_gain return_from_board", "At round end, if I'm damaged, I return to your hand and my lane gains supply equal to my supply (up to 12).",
 "any hit it lives through; A's and H's hits on their own side", "", "J", "round end", "take,hold"),
# E, J. Gust. Real: Hailstone Prison -> Frostbone Naga (duelyst), Tag Out! -> Chemtech Drake (runeterra). Thing: front cells, the hand.
# Why: the enemy unit facing it is gone either way. Play: Gust placed front-middle deals 3 to the 5-defence unit facing it; it survives
# and goes back to his hand; the dot is J's.
("Gust", "bounce_enemy damage", "When I'm placed, I deal damage equal to my strength to the enemy unit facing me; if it survives, it returns to his hand.",
 "E's damage leaves the unit low enough to die", "", "J", "a unit is placed", "hold,remove"),
# J. Tether. Real: Chaos Elemental -> Glacial Fissure (duelyst), Flash Wind -> Windstorm Archer (faeria). Thing: columns, rows, reach.
# Why: the back row is really behind the front; Tether pulls it forward into reach. Play: Tether moves into the column of an enemy Ranged
# unit in his back row; that unit moves to the free front cell facing it, where J's melee units reach it.
("Tether", "forced_movement positional", "When I move, the nearest enemy unit in my new column moves to the front cell facing me, if that cell is free.",
 "A's and K's cards that move units", "NEW RULE: moving an enemy unit", "J", "a unit moves", "take,remove"),
# K. Swift. Real: Xenkai Cannoneer -> DECEPTIB0T (duelyst), War Chariot -> Redanian Secret Service (gwent). Thing: supply, one action per turn.
# Why: a unit that attacks the round it arrives costs only its placing. Play: Swift placed front-middle attacks next turn for nothing and
# kills the enemy front unit before he builds up.
("Swift", "haste summon", "My first attack in the round I'm placed costs nothing.",
 "D's Spoils pays back the kill; any unit placed", "", "K", "a unit is placed", "take,remove"),
# K. Pounce. Real: Aperion's Claim -> Teleport (duelyst), Doomsday -> Manta Rider (faeria). Thing: moving, front cells.
# Why: moving into the front kills what faces it. Play: Pounce moves from the back row to front-left; the enemy unit facing it has less
# defence than Pounce's strength and dies; the dot is K's.
("Pounce", "destroy movement", "When I move into a front cell, the enemy unit facing me dies if its defence is lower than my strength.",
 "A's and I's cards that move units", "", "K", "a unit moves", "remove,hold"),
# K. Hatch. Real: Monstrous Hydra -> Spirit Spice (faeria), Bloody Baron -> Siege Ladder (gwent). Thing: round start, front cells, dots.
# Why: the moment only this game has; a back-row unit is in the front before anyone acts, so it counts for the round-start dots. Play:
# Hatch waits in the back row; at round start it moves to the free front cell and the base is K's when the round starts.
("Hatch", "haste movement", "At round start, if I'm in the back row, I move to a free front cell of my lane, for free.",
 "any unit placed in the back row; A's rooted units leave the front cells to Hatch", "", "K", "round start", "take,hold"),
# L. Escort. Real: Fulmar -> Tears of Siren (gwent), Agatha Harkness -> Gambit & Shang-Chi (marvel snap). Thing: cells touching, the hand.
# Why: one placed unit brings its guard with it. Play: 4-cost Escort front-middle puts a 2-cost unit from hand into front-left for free;
# two dots for one action.
("Escort", "free_play positional", "When I'm placed, put a unit card from your hand that costs less than me into a free cell touching me, for free.",
 "any cheap unit in hand; F's Clutter fires on the free unit", "NEW RULE: a unit put into play from the hand for free", "L", "a unit is placed", "take,hold"),
# L. Pierce. Real: Steel Enhancer -> Penumbra (monster train), Cithria, Lady of Clouds -> Xolaani the Bloodweaver (runeterra). Thing: rows.
# Why: Kaptain's words: the rest of the hit goes into the unit behind. Play: Pierce with 5 strength attacks a 2-defence front unit; it
# dies and the unit behind it takes 3.
("Pierce", "defence_gain excess_damage", "When I kill a unit, the rest of my hit goes into the unit behind it.",
 "D's and A's strength bonuses make the rest of the hit bigger", "", "L", "my unit kills", "take,remove"),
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
w.writerow(['keyword', 'rule', 'synergy', 'home', 'moment', 'jobs', 'signature', 'a_little', 'partners_carrying', 'how_factions_feed_it', 'sources', 'new_rule', 'not_for'])
for name, pair, rule, feed, new, home, moment, jobs in K:
    k = tuple(sorted(pair.split())); sig = ''.join(sorted(syn[k] - set(NOT.get(name, ''))))
    assert sig, name
    little = ''.join(L for L in sorted(F) if L not in sig and L not in NOT.get(name, '') and fits(L, *k))
    car = ''.join(sorted(sig + little))
    pc = [f"{a}{b} {part[a+b]}" for i, a in enumerate(car) for b in car[i+1:] if a+b in part]
    by = collections.OrderedDict()
    for r in src[k]:
        if r['game'] not in by: by[r['game']] = f"{r['game']}: {r['card_1']} -> {r['card_2']}"
    w.writerow([name, rule, f"{k[0]} + {k[1]}", home, moment, jobs, sig, little, ', '.join(pc), feed, ' | '.join(list(by.values())[:4]), new, NOT.get(name, '')])
