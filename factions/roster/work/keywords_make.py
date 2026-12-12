"""Step 8.3: the keyword pool. Each keyword: name, its home faction, its moment, the jobs of the home faction's plan it does, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE, home factions (each chose it as one of its 3), moment, jobs of the home factions' plans (plans.tsv);
# the line above each names its real card pairs, the game's thing it stands on, why it was chosen and how it plays.
K = [
# A. Heirloom. Real: Necrotic Sphere -> Carrion Collector (duelyst), Doomsday -> Verduran Emissary (faeria). Thing: the hand. Moment: a unit dies.
# Why: A's units are meant to be hit; a death still grows the next wall unit (Kaptain: enhancing cards). Play: 2-cost Heirloom front-middle;
# the enemy kills it; the 5-cost unit in hand gains 2 strength and lands next round to kill the killer; a plain 2-cost unit leaves nothing.
("Heirloom", "friendly_fire in_hand_buff", "When I die, the most expensive unit card in your hand gains my strength for good (on a tie, the one drawn first).",
 "any death sets it off: the enemy's attacks, B and K giving up their own units", "NEW RULE: a card in hand keeps a stat change", "A", "a unit dies", "take,remove"),
# A. Bulwark. Real: Golem Vanquisher -> Warblade (duelyst), Volcanic Colossus -> Earthfire Shaker (faeria). Thing: strikes and fixed damage.
# Why: a front unit that never attacks and punishes every hit (Kaptain: units that do something when they survive damage). Play: 3-cost
# Bulwark front-middle with high defence; an enemy unit attacks it and it lives; that unit takes damage equal to Bulwark's defence and
# dies; the enemy must use spells or big units, which a plain unit of the same cost would not force.
("Bulwark", "cant_attack defence_gain", "I can't attack. When an enemy unit hits me and I survive, I deal damage equal to my defence to that unit.",
 "enemy attacks set it off; L heals it so it lives through the next hit too", "", "A", "a unit is hit and survives", "hold,remove"),
# A. Root. Real: Lady Locke -> Golden Justicar (duelyst), Architect -> Devouring Plant (faeria). Thing: round end, cells touching.
# Why: the moment only this game has; the wall that stays put grows. Play: three units side by side in the front row that don't move;
# at round end the middle one gains 2 defence, the corners 1; the enemy's one action can't undo it; a plain unit stays the same.
("Root", "defence_gain immobilize", "At round end, if I didn't move this round, I gain +1 defence for each ally touching me, for good.",
 "any ally placed beside it: G's rows, L's units placed beside others", "", "A", "round end", "hold,take"),
# B. Wake. Real: Circle of Desiccation -> Grimes (duelyst), Doomsday -> Rakoan Shield Mates (faeria). Thing: front cells and dots.
# Why: a dying unit leaves a unit, so killing its front row costs it no dots; with a wipe, B's side is the only one left. Play: 2-cost
# Wake front-left dies to an enemy attack; a Drowned with its strength stands in its cell and the dot stays; a plain unit leaves it empty.
("Wake", "board_wipe summon", "When I die, a Drowned appears in the one of my cells nearest the front (on a tie, the leftmost from your side): one cell, my strength, 1 defence, supply 1, no text.",
 "any death: the enemy's attacks, F's and G's wipes, A's hits on its own side", "NEW RULE: a unit made by a card's text (it is placed: summary/08)", "B", "a unit dies", "take,remove"),
# B, K. Encore. Real: Syanna -> Blightmaker (gwent), Onslaught -> Sam Wilson Captain America (marvel snap). Thing: deaths in the lane.
# Why: each ally lost in the lane fires a Place effect again, so B's deaths keep hitting. Play: Encore was placed and dealt 2 to the enemy
# facing it; an ally of B's dies in that lane; Encore's Place effect deals 2 again and kills the hurt unit.
("Encore", "repeat_trigger summon", "The first time each round an ally in my lane dies, my Place effect happens again.",
 "any death of an ally: the enemy's attacks, B's and G's cards that kill their own units", "", "B", "an effect repeats", "hold,remove"),
# B. Tithe. Real: Darkfire Sacrifice -> Azure Horn Shaman (duelyst), Shaytan Assassin -> Verduran Emissary (faeria). Thing: round start, deaths.
# Why: the moment only this game has; the units B lost in a lane make the one that stays stronger before anyone acts. Play: two of B's
# units died in lane 1 last round; at round start Tithe there gains 2 strength for good and attacks the enemy front first.
("Tithe", "sacrifice stat_gain", "At round start, I gain +1 strength for good for each of your units that died in my lane last round.",
 "any death of B's units: the enemy's attacks, B's and G's cards that kill their own units", "", "B", "round start", "take,hold"),
# C. Sweep. Real: Flaming Stampede -> Fog (duelyst), Plague Bearer -> Village Elder (faeria). Thing: draws.
# Why: hitting the whole lane finds the next hit. Play: C's spell hits every enemy unit in the lane for 2; two die at once; Sweep in that
# lane draws 1; a plain unit there draws nothing.
("Sweep", "aoe_damage draw", "The first time each round 2 or more enemy units in my lane die in one action, draw 1.",
 "any action that kills two at once: C's and E's spells, F's and G's wipes", "", "C", "a unit dies", "remove,hold"),
# C, G, J. Ebb. Real: Spirit Harvester -> Sand Burrower (duelyst), Crimson Awakener -> Unworthy Soul (runeterra). Thing: the hand, columns.
# Why: taking a hurt unit back hits the unit facing it on the way out. Play: an enemy hits C's 3-cost Ebb unit to 1 defence; C takes it
# back to hand; the enemy unit facing it takes 3 and dies; Ebb is placed again next turn.
("Ebb", "aoe_damage return_from_board", "When I return to your hand from the board, I deal damage equal to my supply to the enemy unit facing me.",
 "C's and I's cards that take units back to hand; J's Retreat; J sending units back", "", "C", "a unit returns to hand", "take,remove"),
# C. Undergrowth. Real: Kambi -> Fucusya (gwent), Colleen Wing -> Khonshu (marvel snap). Thing: round start, the hand, the discard pile.
# Why: the moment only this game has; a discarded card is not lost. Play: C's card discards Undergrowth from hand to draw; at the next round
# start it stands in the back row of the lane where C has fewest units and gives its supply there.
("Undergrowth", "discard revive", "When one of your cards discards me from your hand, at the next round start I come back in the back row of the lane where you have the fewest units (on a tie, the leftmost from your side), as far left as I fit; if I don't fit, I stay in the discard pile.",
 "C's and H's cards that discard", "NEW RULE: discarding from the hand; a unit comes back from the discard pile at round start", "C", "round start", "hold,take"),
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
 "any hit that breaks shields; H's and C's small hits break them, Vigil gives them back", "", "DL", "round start", "hold,remove"),
# E. Volley. Real: Crimson Coil -> Ion (duelyst), Volcanic Colossus -> Earthfire Shaker (faeria). Thing: strikes and fixed damage, reach.
# Why: damage lands before the enemy can act (Kaptain: units that deal damage on placement). Play: 3-cost Volley in the back row deals
# 3 damage to the enemy front unit at once and kills it; a plain back-row unit reaches nothing.
("Volley", "attack_now damage", "When I'm placed, I deal damage equal to my supply to an enemy unit in my lane.",
 "F's and J's cards that place units again; L's free plays", "", "E", "a unit is placed", "take,remove"),
# E. Cinder. Real: Boulder Thrower -> The World's Tear (faeria), Stargazer -> Murkwolf Shaman (runeterra). Thing: strength, strikes.
# Why: a unit E can't kill still stops hitting for good. Play: Volley deals 3 to a 5-defence enemy front unit; it survives; Cinder in that
# lane sets its strength to 0, so it stands in front but can't attack, and E's next unit takes the cell beside it.
("Cinder", "cant_attack transform", "The first time each round an enemy unit in my lane is hit and survives, its strength becomes 0 for good.",
 "any hit: E's damage, C's and H's small hits, D's fights", "", "E", "a unit is hit and survives", "hold,take"),
# E. Sentry. Real: Volcanic Colossus -> Earthfire Shaker (faeria), Thaler -> Carlo Varese (gwent). Thing: bases changing owner.
# Why: the moment only this game has; taking E's base costs the unit that took it. Play: the enemy places a unit that cancels E's dot and
# takes the base; Sentry deals its strength to the unit facing it and kills it; the base comes back at once.
("Sentry", "cant_attack damage", "I can't attack. When the enemy takes this lane's base, I deal damage equal to my strength to the enemy unit facing me.",
 "the enemy's own action sets it off; A's tough units keep E's dots up until he must take the base", "", "E", "a base changes owner", "hold,remove"),
# F. Clutter. Real: Gorthur Gvaed -> Viper Witcher Alchemist (gwent), Agatha Harkness -> Korg (marvel snap). Thing: the hand, draws.
# Why: F's crowded board fills the enemy's hand with cards that cost him actions or draws. Play: Clutter placed with two allies touching
# it; the enemy gets two Junk; he spends two turns playing them for nothing, or keeps them and draws 2 fewer at the next round start.
("Clutter", "free_play junk_cards", "When I'm placed, put a Junk card into the enemy's hand for each ally touching me. Junk: a spell that costs 0 and does nothing; while he holds it, he draws 1 card fewer at round start.",
 "any ally placed beside it; F's cards that place units", "NEW RULE: a made card in the enemy's hand", "F", "a unit is placed", "hold,take"),
# F. Refrain. Real: Alcuin Fugitive -> Duskweaver (duelyst), Gemshell Tortoise -> Gagana, Treasure Seeker (faeria). Thing: round start, the hand.
# Why: the moment only this game has; F plays more cards than the enemy can answer. Play: F casts a Refrain spell that kills a unit; at
# the next round start a copy without Refrain is in hand and kills the next one.
("Refrain", "copy generate_cards", "When I'm cast or placed, a copy of me without Refrain goes into your hand at the next round start.",
 "anyone playing the card; C's draws keep the hand moving", "NEW RULE: a made card", "F", "round start", "hold,remove"),
# F. Tribute. Real: Darkfire Sacrifice -> Grimes (duelyst), Magda, Queen of Meroval -> Magnus, King of Meroval (faeria). Thing: the hand, supply.
# Why: a unit that dies makes F's biggest card cheap enough to land early. Play: a 2-cost Tribute unit dies; the 6-cost unit in hand
# costs 4 and is placed this round, a round earlier than F's supply allows.
("Tribute", "cost_reduction high_cost", "When I die, the most expensive card in your hand costs my supply less, for good (on a tie, the one drawn first).",
 "any death: the enemy's attacks, B's and G's cards that kill their own units", "NEW RULE: a card in hand keeps a cost change", "F", "a unit dies", "take,remove"),
# G. Gorge. Real: Excelsious -> Life Coil (duelyst), Gabrian Noble -> Illusion of Grandeur (faeria). Thing: cells touching.
# Why: one big unit eats a small one and takes the lane. Play: a 1-cost unit, then Gorge beside it; Gorge kills the 1-cost unit and its
# 3 strength becomes 6; it kills the enemy front unit next turn.
("Gorge", "positional stat_multiply", "When I'm placed, I may kill one ally touching me; if I do, my strength doubles for good.",
 "B's units that leave a unit when they die; any cheap ally beside it", "", "G", "a unit is placed", "take,remove"),
# G. Rowfeast. Real: Lady Locke -> Orbrider (duelyst), Ruunin, the Relentless -> Meteor (faeria). Thing: rows, round end.
# Why: the moment only this game has; a full row grows together. Play: Rowfeast with two allies in its row; at round end each ally gains
# 1 strength for good, so the row kills the enemy front next round.
("Rowfeast", "buff positional", "At round end, each other ally in my row gains +1 strength for good.",
 "any ally placed in the row: A's rooted units, B's Drowned", "", "G", "round end", "hold,take"),
# G. Bonewall. Real: Plasma Storm -> Azure Horn Shaman (duelyst), Doomsday -> Earthfire Shaker (faeria). Thing: deaths in the lane.
# Why: G's wipes and the allies it kills make it tougher, so it lives through them. Play: a wipe kills a 2-supply and a 3-supply unit;
# Bonewall gains 5 defence and is the only unit left in the lane.
("Bonewall", "board_wipe defence_gain", "When another unit in my lane dies, I gain defence equal to its supply, for good.",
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
# H. Riptide. Real: Chaos Elemental -> Flaming Stampede (duelyst), Flash Wind -> Astral Weapon (faeria). Thing: rows, front cells.
# Why: pushing clears the facing cells, and what can't go back is hit, H's own units too (Kaptain: units that throw units). Play: Riptide
# placed front-middle pushes the enemy front unit facing it one row back, emptying the cell; its own ally beside it takes its strength.
("Riptide", "forced_movement friendly_fire", "When I'm placed, each enemy unit touching me moves one row back if its cells there are free; each that can't, and each ally touching me, takes damage equal to my strength.",
 "J's Tether and K's moves bring units next to it", "NEW RULE: moving an enemy unit", "H", "a unit is placed", "take,remove"),
# I. Molt. Real: Khanuum-ka -> Arid Unmaking (duelyst), Annoying Gnat -> Void Guardian (faeria). Thing: deaths.
# Why: the grown unit lives through the answer meant for it. Play: the enemy kills I's grown Molt unit with a spell; it survives with
# defence equal to its supply, loses Molt, and attacks next turn.
("Molt", "cheat_death sacrifice", "When I would die, I survive instead with defence equal to my supply and lose Molt.",
 "B's and G's cards that kill their own units; H's hits on its own side", "", "I", "a unit dies", "hold,remove"),
# I. Shed. Real: Cosmic Flesh -> Sand Burrower (duelyst), Adamantium Infusion -> Toxin (marvel snap). Thing: the hand.
# Why: going back to hand makes it bigger for the next lane. Play: I takes its hurt 3-cost Shed unit back to hand; it gains 3 strength
# and is placed in the lane the enemy left thin.
("Shed", "attack_gain return_from_board", "When I return to your hand from the board, I gain +strength equal to my supply for good.",
 "C's and I's cards that take units back to hand; J sending units back", "NEW RULE: a card in hand keeps a stat change", "I", "a unit returns to hand", "take,remove"),
# I, K. Swell. Real: Geralt: Axii -> Kikimore Queen (gwent), Wiseclock -> Tough Cell (inscryption). Thing: moving, round end.
# Why: the moment only this game has; a unit that moved into place grows there for good. Play: Swell moves to front-middle to take the
# dot; at round end it gains defence equal to its supply, so the enemy's next round can't kill it with one hit.
("Swell", "movement permanent_growth", "At round end, if I moved this round, I gain defence equal to my supply, for good.",
 "A's and K's cards that move units", "", "I", "round end", "take,hold"),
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
# J. Drive. Real: Chaos Elemental -> Glacial Fissure (duelyst), Flash Wind -> Windstorm Archer (faeria). Thing: rows, front cells, dots.
# Why: moving into place pushes away the unit cancelling J's dot. Play: Drive moves to front-left; the enemy unit facing it moves one row
# back; the dot is J's and that unit no longer reaches J's front.
("Drive", "forced_movement positional", "When I move, each enemy unit facing my cells from his front row moves one row back if its cells there are free.",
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
# K. Overrun. Real: Monstrous Hydra -> Spirit Spice (faeria), Bloody Baron -> Siege Ladder (gwent). Thing: bases changing owner, moving.
# Why: the moment only this game has; taking a base frees a unit to take the next cell at once, in the action that took it. Play: K's
# attack kills the enemy unit cancelling its dot and takes the base; Overrun moves from the back row to a free front cell for free.
("Overrun", "haste movement", "When an action of yours takes this lane's base, I may move at once, for free.",
 "any action that takes the base: D's and L's units holding dots", "", "K", "a base changes owner", "take,hold"),
# L. Escort. Real: Fulmar -> Tears of Siren (gwent), Agatha Harkness -> Gambit & Shang-Chi (marvel snap). Thing: cells touching, the hand.
# Why: one placed unit brings its guard with it. Play: 4-cost Escort front-middle places a 2-cost unit from hand into front-left for free;
# two dots for one action.
("Escort", "free_play positional", "When I'm placed, place a unit card from your hand that costs less than me, for free, in free cells of your camp touching me where it fits.",
 "any cheap unit in hand; F's Clutter fires on the free unit", "NEW RULE: placing a unit from the hand for free", "L", "a unit is placed", "take,hold"),
# L. Pierce. Real: Steel Enhancer -> Penumbra (monster train), Cithria, Lady of Clouds -> Xolaani the Bloodweaver (runeterra). Thing: rows.
# Why: Kaptain's words: the rest of the hit goes into the unit behind. Play: Pierce with 5 strength attacks a 2-defence front unit; it
# dies and the unit behind it takes 3.
("Pierce", "defence_gain excess_damage", "When I kill a unit, the rest of my hit goes into the unit behind it.",
 "D's and A's strength bonuses make the rest of the hit bigger", "", "L", "my unit kills", "take,remove"),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {
    'Vigil': 'I',        # I already lives through hits with Molt; shields fit D and L
    'Wake': 'IL',        # I: Molt already keeps the cell after a death; L: Escort already puts units into cells
    'Undergrowth': 'HL', # H: Reaver already brings its units back; L: Escort already puts units into cells for free
    'Gust': 'E',         # Volley already deals damage when placed
    'Volley': 'HJ',      # H: Riptide, J: Gust already deal damage when placed
    'Retreat': 'D',      # Spoils already gives the lane supply
    'Spoils': 'J',       # Retreat already gives the lane supply
    'Shed': 'A',         # Heirloom already grows a card in hand
    'Ebb': 'J',          # Gust already damages the unit facing it
}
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
