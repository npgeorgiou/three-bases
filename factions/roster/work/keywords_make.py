"""Step 8.3: the keyword pool. Each keyword: name, its home faction, its moment, the jobs of the home faction's plan it does, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and `keyword_check.py 8.3`. Which factions
carry each keyword beyond the synergy, and strength or defence for "+1 stat", are step 8.4's, in keywords_assign.py."""
import csv, collections, os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE, home factions (each chose it as one of its 3), moment, jobs of the home factions' plans (plans.tsv),
# what it pays, what it gets (never more than it pays), what three copies do over three rounds, what the enemy loses that matters,
# its value line (value.py: "each: supply 3 ; budget: 1", checked in keyword_check.py), its effects for real games
# (kwtest.js MENU, as JSON: '[{"when": "round_end", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'; "" if the menu lacks it);
# the line above each names its real card pairs, the game's thing it stands on, why it was chosen and how it plays.
S1 = '{"when": "%s", "do": "stat", "stat": "%s", "n": %s, "to": "me"}'
K = [
    # Netcast. Started from "When I attack, I also strike each other enemy I can reach" (Duelyst: Frenzy, Inscryption:
    # Omni Strike, Monster Train: Sweep); changed: the others take a fixed 1, not my strength. Real pairs: Flaming Stampede ->
    # Gnasher (duelyst), Groundshaker -> Earthfire Shaker (faeria), Prime Spear -> Cascading Resonator (into_the_breach).
    # Trigger: I attack. Stands on: reach and strikes. Jobs: take (the front dots open when his front units die together),
    # remove. FIT: "hits every enemy unit in a lane many times"; kernel aoe_damage and multi_attack make attacks with it often.
    # PLAY-OUT: round 2 (2 supply): a cost-2 melee in front-middle attacks for 2: the facing enemy takes 2+1, the two front
    # corners 1 each. Round 5: a cost-4 Ranged unit reaches every enemy in the lane: each takes 1 at every attack. Enemy's best
    # answer: few big units (1 damage barely touches a 6-defence unit) or kill it first. 2x2 unit: it reaches more cells, the
    # same 1 to each. Three copies over three rounds: at most 3 attacks a round, 3 damage to each enemy in reach; each attack
    # costs the unit's supply. Three cost-1 units: 1 supply each for 1 to every enemy they reach: a small sweep, no growth,
    # cut by any hit. No run-away: it never grows and every use is a paid attack.
    ('Netcast', 'aoe_damage damage', 'When I attack, after my strike, each enemy I can reach takes 1 damage.',
     'I: aoe_damage units and multi_attack cards attack often; any faction with Ranged units reaches the whole lane', '', 'I', 'a unit attacks or strikes', 'take,remove',
     'its budget in stats, and each attack costs supply as before', '1 damage to each enemy in reach at every attack', 'three attackers put 3 damage on every enemy they reach in a round, for 3 paid attacks',
     'his small units in that lane die together, so the front dots open',
     'each: damage 2 ; budget: 1', '[{"when": "attacks", "do": "damage", "n": 1, "to": "reach"}]'),
    # Reedsift. Started from "When you cast a spell in my lane, I gain +1 stat" (Magic: Prowess, Monster Train: Incant) and
    # "a Place bonus if I was drawn" (Marvel Snap: Quickdraw); changed: the moment is a card drawn by my card in my lane, so
    # only the lane where the faction plays its draw cards grows. Real pairs: Kambi -> Sunset Wanderers (gwent), Arena Bookie ->
    # Stress Testing (runeterra), Concentrate -> Expertise (sts1). Trigger: a card of mine in my lane makes me draw. Stands on:
    # draws and the hand. Jobs: take (bigger front unit), hold (it outgrows his hits). FIT: "draws and discards cards"; kernel
    # draw (22 of 100) makes it happen. PLAY-OUT: round 2: a cost-2 unit, then a cost-1 draw spell in its lane: +1. Round 5:
    # three draw cards in one lane, +3. Enemy's best answer: kill it before the draws come, or play in another lane. 2x2
    # unit: the same +1. Three copies over three rounds, all in one lane, about 2 draw cards a round there: each +6, at the
    # cost of 6 cards played into that lane. Three cost-1 units: each +1 per draw card in their lane, only in that lane;
    # draws in hand do not make spells cheaper or free, nothing grows in hand. Kept: growth only per card played there.
    ('Reedsift', 'discard draw', 'When a card of yours in my lane makes you draw, I gain +1 stat.',
     'I: its draw cards (22 of 100) and discard-and-draw cards; any faction with a draw card', '', 'I', 'a card is drawn', 'take,hold',
     'its budget in stats', '+1 stat each time a card of mine in its lane draws', 'three copies in one lane gain +1 each per draw card there: +6 each over three rounds if 6 draw cards go to that lane',
     'his hits on that unit must grow with it, or the dot stays mine',
     'each: stat 1 ; budget: 0.5', '[{"when": "drawn_lane", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
    # Sap. Started from "A lasting -1 stat on an enemy that adds up" (Runeterra: Gloom, Marvel Snap: Afflict) and "My damage
    # to units is a lasting stat loss" (Magic: Wither); changed: the loss is strength, 1 at each of my hits it survives.
    # Real pairs: Regis -> Sigvald (gwent), Flame Thrower -> Heat Converter (into_the_breach), Flash Freeze -> Titan Sentry
    # (monster_train), Toxic Sacrifice -> Crimson Sentry (stormbound). Trigger: I hit an enemy and it survives. Stands on:
    # strikes and strength. Jobs: hold (the unit that comes to retake deals almost nothing), remove. FIT: "wears every enemy
    # down"; kernel aoe_damage and multi_attack leave many survivors hit more than once. PLAY-OUT: round 2: a cost-2 unit hits a
    # 2|4: it is 1|2 for good. Round 5: a big 6|8 enemy hit three times by small units is 3|..: it still holds its dot. Enemy's
    # best answer: kill in one hit, or heal (rare). 2x2 unit: the same, one target. Three copies over three rounds: each
    # takes 1 strength a round from what it hits: about -9 strength spread over his lane. Three cost-1 units: -1 per hit
    # for 1 supply each; a 6-strength enemy needs 6 such hits. No run-away: 1 at a time, only on what I hit.
    ('Sap', 'damage damage_over_time', 'When I hit an enemy and it survives, it loses 1 strength.',
     'I: aoe_damage and multi_attack hit many enemies that survive; Netcast hits every enemy in reach', '', 'I', 'a unit is hit and survives', 'hold,remove',
     'its budget in stats', '-1 strength for good on each enemy it hits and does not kill', 'three copies take about 9 strength from his lane over three rounds, 1 per hit',
     'his units keep their dots but deal almost nothing, so they can\'t retake the base',
     'each: damage 1 ; budget: 0.5', '[{"when": "struck", "do": "stat", "stat": "str", "n": -1, "to": "target"}]'),
    # Meltwater. Started from "Your carry-over gains 1, up to 5; or my lane gains 1 supply, up to 12" (Runeterra: Attune,
    # Gwent: Profit, Monster Train: Infused) and "A Place bonus if this round a unit died" (Magic: Morbid); changed: 1 supply
    # for each enemy of my lane that died this round. Real pairs: Avalanche -> Malicious Wisp (duelyst), Plague Bearer ->
    # Rakoan Reveller (faeria), Inferno -> Wilting Sapwood (monster_train), Spirits Unleashed -> Hunting Boar (runeterra).
    # Trigger: I'm placed (once per card). Stands on: lane supply. Jobs: take (pays the big unit placed next), hold. FIT: "has
    # units that give more supply" and plays big cards; kernel aoe_damage (storms) kills his small units first. PLAY-OUT:
    # round 2: one enemy died in the lane, a cost-2 unit gives 1 back. Round 5: a storm killed 3, a cost-3 unit gives 3,
    # which pays most of a cost-5 unit next. Enemy's best answer: play few, tough units, so little dies. 2x2 unit: the same.
    # Three copies over three rounds: once each, about 1 to 3 each: 3 to 9 supply, never more than his deaths there allow,
    # up to 12. Three cost-1 units after 3 deaths: 9 supply for 3, once, and only after a round that cost him 3 units; no
    # repeat, nothing in hand changes. Kept: once per card, capped by his losses.
    ('Meltwater', 'aoe_damage base_resource_gain', "When I'm placed, my lane gains 1 supply for each enemy in my lane that died this round, up to 12.",
     'J: storms (aoe_damage) kill his small units; partners\' kills count too', '', 'J', 'a unit is placed', 'take,hold',
     'its budget in stats', '1 supply in its lane for each enemy that died there this round', 'three copies give 3 to 9 supply over three rounds, once each, only after his units died in that lane',
     'his units dying in a lane pay for my big units there',
     'each: supply 1 ; budget: 0.5', '[{"when": "placed", "do": "supply", "n": "enemy_deaths", "to": "owner"}]'),
    # Rime. Started from "When I'm attacked, the attacker takes 1 damage" (Slay the Spire: Thorns) and "The enemy facing me has
    # strength 0" (Runeterra: Frostbite); changed: the unit that hit me loses strength equal to my strength, for good.
    # Real pairs: Bonereaper -> Stygian Observer (duelyst), Flash Salmon -> Dream Keeper (faeria), Figgis Merluzzo -> Mahakam
    # Forge (gwent), Ambush -> Rumble (runeterra). Trigger: I'm hit and survive. Stands on: strikes and strength. Jobs: hold
    # (whatever attacks the big unit is frozen), remove. FIT: "freezes enemy units so they deal no damage"; kernel high_cost
    # (big units survive hits) and in_hand_buff (cards grown in hand hit back harder). PLAY-OUT: round 2: a cost-2 2|3 hit
    # for 2: the 2-strength attacker drops to 0. Round 5: a cost-6 6|8 hit by a 4|4: the attacker is 0|4 for good. Enemy's
    # best answer: kill it in one hit, or use spells (no unit hit it). 2x2 unit: the same. Three copies over three rounds:
    # each freezes about one attacker a round: three of his units at 0. Three cost-1 units: they rarely survive a hit, and
    # take 1 strength. Never acts from far: only on the unit that hit me.
    ('Rime', 'cant_attack in_hand_buff', "When I'm hit and survive, the unit that hit me loses strength equal to my strength.",
     'J: big units (high_cost) survive hits, cards grown in hand hit back harder; any tough unit', '', 'J', 'a unit is hit and survives', 'hold,remove',
     'its budget in stats', 'the unit that hit it loses my strength for good', 'three big copies freeze about three of his attackers over three rounds',
     'his units that attack my big units deal nothing afterwards',
     'each: damage 4 ; budget: 1', '[{"when": "hit", "do": "stat", "stat": "str", "n": "str", "x": -1, "to": "target"}]'),
    # Cairn. Started from "When I die, an ally gains my gains" (Magic: Modular) and "An expensive unit that gains +1|+1 in hand
    # every time you summon another unit" (Kaptain's ideas); changed: my death grows the big unit cards in hand by +1.
    # Real pairs: Necrotic Sphere -> Carrion Collector (duelyst), Doomsday -> Verduran Emissary (faeria), Dwarf Berserker ->
    # Mahakam Forge (gwent), Galactus -> Headpool (marvel_snap). Trigger: I die. Stands on: the hand. Jobs: take (the big unit
    # comes bigger), remove. FIT: "plays big expensive cards"; its plan's weak spot (the enemy kills its cheap supply units
    # early) and kernel aoe_damage storms that hit its own side make the deaths. PLAY-OUT: round 2: a cost-1 dies, the cost-6
    # card in hand is +1. Round 5: two die, two big cards +2 each. Enemy's best answer: leave it alive (then it gives supply).
    # 2x2 unit: dies once, +1. Three copies over three rounds: +3 on each big card in hand. Three cost-1 units: the same +3,
    # once per card; it never makes a card cheaper and never grows by itself in hand.
    ('Cairn', 'friendly_fire in_hand_buff', 'When I die, each unit card in your hand that costs 5 or more gains +1 stat.',
     'J: its storms hit its own units, the enemy kills its cheap units; any faction that gives up units', '', 'J', 'a unit dies', 'take,remove',
     'its budget in stats', '+1 stat on each big unit card in hand when it dies', 'three copies dying put +3 on each big card in hand',
     'killing my cheap units makes my big units bigger',
     'each: stat 2 ; budget: 0.5', '[{"when": "dies", "do": "grow_hand", "stat": "def", "n": 1, "min": 5}]'),
    # Feed. Started from "An ally of mine may die (the one behind me); I gain its strength" (Magic: Exploit, Devour; Gwent:
    # Consume); changed: always the ally behind me, chosen by where I'm placed. Real pairs: Darkfire Sacrifice -> Azure Horn
    # Shaman (duelyst), Shaytan Assassin -> Verduran Emissary (faeria), Champion of Svalblod -> Tyr (gwent), Misery -> Zombie
    # Venom (marvel_snap). Trigger: I'm placed. Stands on: cells (behind me in my column). Jobs: take (a strong front unit at
    # once), remove. FIT: "sacrifices its own units, multiplies the strength of the rest"; kernel sacrifice and positional.
    # PLAY-OUT: round 2: a cost-1 1|2 behind, a cost-2 placed in front of it: 3 strength. Round 5: a cost-3 3|4 behind
    # eaten by a cost-5: +3. Enemy's best answer: kill the fed unit (he faces one big unit, not two). 2x2 unit: eats the
    # ally behind each column it covers (two). Three copies over three rounds: three allies eaten, three strong units; each
    # meal costs a card and its supply. Three cost-1 units: each eats one ally and gains its strength: it scales only with
    # what it ate; no free card.
    ('Feed', 'sacrifice stat_gain', "When I'm placed, the ally behind me dies and I gain its strength.",
     'K: cheap units that give themselves up stand behind; partners\' units behind feed it too', '', 'K', 'a unit is placed', 'take,remove',
     'its budget in stats and the ally it eats', 'the eaten ally\'s strength on top of its own', 'three copies over three rounds eat three allies: three strong front units, three cards spent',
     'his front faces one unit as strong as two',
     'each: stat 3 ; budget: 1', '[{"when": "placed", "do": "eat", "to": "behind"}]'),
    # Gorge. Started from "When one of your spells targets me, I gain +1 stat" (Runeterra: Fated, Magic: Heroic); changed:
    # +2, since the moment is a rare one. Real pairs: Failed Experiment -> Shaytan Monstrosity (faeria), Cyclops -> Bleeding
    # Effigy (gwent), Attuma -> Deadpool (marvel_snap), Astral Fox -> Proliferating Darkwraith (runeterra). Trigger: a spell of mine targets me. Stands on: spells and strength. Jobs: take, hold. FIT:
    # "multiplies the strength of the rest"; kernel stat_multiply and sacrifice cards (16 and 17 of 100) are spells that aim at its own units.
    # PLAY-OUT: round 2: a cost-1 spell on a cost-2 unit: +2 plus the spell's own effect. Round 5: two spells, +4. Enemy's
    # best answer: kill it in answer to the first spell. 2x2 unit: the same +2. Three copies over three rounds: each +2 per
    # spell aimed at it, about one a round: +6 each, at a card each. Three cost-1 units: +2 per spell on each, paid by a
    # card each time; a sacrifice spell aimed at it kills it and gives nothing.
    ('Gorge', 'sacrifice stat_multiply', 'When one of your spells targets me, I gain +2 stat.',
     'K: its spells that multiply or give up units aim at its own units; any faction with spells on allies', '', 'K', 'a spell of mine targets my unit', 'take,hold',
     'its budget in stats, and a card for each spell aimed at it', '+2 stat for each spell of mine aimed at it', 'three copies gain +2 per spell aimed at them: about +6 each over three rounds, one card each time',
     'his one action must kill it before the spells add up',
     'each: stat 2 ; budget: 0.5', '[{"when": "spell_target", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
    # Pyre. Started from "When I die, the enemy facing me dies" (Inscryption: Steel Trap) and Banish (Runeterra: Obliterate,
    # Magic: Exile); changed: banished, and only if its strength is no higher than mine. Real pairs: Mnemovore -> Spinecleaver
    # (duelyst), Crystal Flower -> Yakkapult (faeria), Bleeding Effigy -> Triss: Meteor Shower (gwent). Trigger: I die.
    # Stands on: facing and the front row. Jobs: hold (killing my front unit costs him his), remove. FIT: "banishes enemies";
    # kernel sacrifice makes it die when the player wants. PLAY-OUT: round 2: a cost-2 2|3 dies: the facing 1|2 is
    # banished. Round 5: a cost-4 4|4 given up: the facing 3|5 is banished, nothing of it is left. Enemy's best answer: face it
    # with a stronger unit, or do not kill it. 2x2 unit: dies once, the facing enemy is the nearest in its columns. Three
    # copies over three rounds: three of his units no stronger than mine banished for three of mine. Three cost-1 units (1 strength): they
    # banish only units with 1 strength or less; no run-away: it trades one for one, only downward.
    ('Pyre', 'banish positional', 'When I die, the enemy facing me is banished if its strength is no higher than mine.',
     'K: units that give themselves up; Feed eats it; the enemy\'s kills', '', 'K', 'a unit dies', 'hold,remove',
     'its budget in stats, and its own life', 'the facing enemy, if no stronger, leaves the board with no death effect', 'three copies trade for three enemies no stronger than them over three rounds',
     'killing my front unit costs him the unit in front of it',
     'each: kill 3 ; budget: 1', '[{"when": "dies", "do": "banish", "to": "facing", "if": "no_stronger"}]'),
    # Taproot. Started from "The enemy facing me can't move while I live" (Into the Breach: Webbed) and "The enemy can't move or
    # attack until it is hit" (Into the Breach: Frozen); changed: set off by a spell of mine on me, and the enemy also can't
    # attack while I live (can't move alone is worth nothing). Real pairs: Lady Locke -> Golden Justicar (duelyst), Architect ->
    # Devouring Plant (faeria). Trigger: a spell of mine targets me. Stands on: facing, moves and attacks. Jobs: hold (his
    # facing unit can't retake), remove. FIT: "roots the enemies facing them"; kernel defence_gain and attack_gain cards (49 and
    # 42 of 100), many of them spells, aim at its own units. PLAY-OUT: round 2: a cost-1 defence spell on a cost-2 front unit: the facing
    # enemy is rooted. Round 5: the same on a big unit: his biggest front unit stands useless. Enemy's best answer: kill my
    # unit (his unit is free again), or use his back row and spells. 2x2 unit: one facing enemy. Three copies over three
    # rounds: three facing enemies rooted, each paid with a spell. Three cost-1 units: each roots one enemy for a spell, and
    # dies to any hit, freeing it. Only on the enemy facing me, never the lane.
    ('Taproot', 'defence_gain immobilize', "When one of your spells targets me, the enemy facing me can't move or attack while I live.",
     'L: its many spells that give defence or strength; any faction with spells on allies', '', 'L', 'a spell of mine targets my unit', 'hold,remove',
     'its budget in stats, and a spell aimed at it', 'the facing enemy can\'t move or attack while it lives', 'three copies root three facing enemies over three rounds, a spell each',
     'his unit facing mine stands useless until he kills mine',
     'each: damage 4 ; budget: 0.5', '[{"when": "spell_target", "do": "root", "to": "facing"}]'),
    # Seedbed. Started from "When I'm hit and survive, a cost-1 card goes to your hand" (Inscryption: Bees Within) and Kaptain's
    # "units that do stuff when they survive damage"; changed: the top card of my deck grows, one card, no choice. Real pairs:
    # Stygian Observer -> Impervious Giago (duelyst), Eredon -> Ogre Battler (faeria), Onslaught -> Covenant of Steel (gwent).
    # Trigger: I'm hit and survive. Stands on: the deck and hits. Jobs: take (the next big unit drawn), hold. FIT: "improves
    # its cards"; kernel taunt and defence_gain pull hits onto tough units that survive. PLAY-OUT: round 2: a cost-2 0|5 hit
    # twice: the next card is +2 if it is a unit. Round 5: three hits: one card +3. Enemy's best answer: do not hit it (it
    # holds its dot), or kill it in one hit. 2x2 unit: the same. Three copies over three rounds: about 6 hits: the cards
    # drawn next are +1 to +3 each; the growth goes to one card at a time and moves on when it is drawn. Three cost-1 units:
    # they rarely survive a hit. Never grows a card in hand, never makes one cheaper.
    ('Seedbed', 'in_hand_buff taunt', "When I'm hit and survive, the top card of your deck gains +1 stat if it is a unit card.",
     'L: units that pull attacks onto themselves and tough units; any tough unit', '', 'L', 'a unit is hit and survives', 'take,hold',
     'its budget in stats', '+1 stat on the next card drawn, if a unit, each time it survives a hit', 'three copies grow the next cards by about +6 in all over three rounds',
     'every hit he lands on my tough units makes my next unit bigger',
     'each: stat 1 ; budget: 0.5', '[{"when": "hit", "do": "grow_top", "stat": "def", "n": 1}]'),
    # Bulwark. Started from "My strikes use my defence, not my strength" (Runeterra: Formidable); changed: said of attacks.
    # Real pairs: Lightchaser -> Divine Bond (duelyst), Gabrian Commander -> Gabrian Enchantment (faeria), Reynard Odo -> Living
    # Armor (gwent), Lux: Illuminated -> Glacial Fell (runeterra). Trigger: always (each attack). Stands on: attacks and
    # defence. Jobs: take, remove (its tough holders clear the front). FIT: "strengthens and toughens its units"; kernel
    # defence_gain (49 of 100) makes its attacks hit hard. PLAY-OUT: round 2: a cost-2 1|4 hits for 4. Round 5: a cost-5
    # 2|9 grown by spells hits for 9, at 5 supply an attack. Enemy's best answer: damage it (defence lost lowers its hits),
    # or banish it. 2x2 unit: the same. Three copies over three rounds: three tough units each hitting for their defence once
    # a round, paid each time. Three cost-1 units: 0|3 hitting for 3 for 1 supply: about a stat point better than a plain
    # unit, and it shrinks with every hit it takes.
    ('Bulwark', 'attack_gain strikes_with_defence', 'My attacks hit with my defence instead of my strength.',
     'L: defence spells and tough units; any faction with tough units', '', 'L', 'always', 'take,remove',
     'its budget in stats', 'its attacks hit for its defence', 'three tough copies hit for their defence each round, each attack paid',
     'his front units die to my holders, which used to only hold',
     'each: damage 2 ; times: 1 (value.py TIMES, a unit attacks or strikes) ; budget: 1', '[{"brace": 1}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
TEST = {
    'Netcast': {'costs': [1, 2, 3, 4]},
    'Reedsift': {'add': [['study', 3], ['il_survey', 3]], 'costs': [1, 2, 3, 4]},
    'Sap': {'costs': [1, 2, 3, 4], 'also': [{'when': 'attacks', 'do': 'damage', 'n': 1, 'to': 'reach'}]},
    'Meltwater': {'add': [['il_storm', 3], ['firebolt', 3]]},
    'Rime': {'costs': [4, 5, 6], 'also': [{'tough': 1}]},
    'Cairn': {'costs': [1, 2, 3]},
    'Feed': {'costs': [3, 4, 5, 6]},
    'Gorge': {'add': [['focus', 3], ['old_ward', 3]]},
    'Pyre': {'add': [['marigold', 3]], 'costs': [2, 3, 4]},
    'Taproot': {'add': [['old_ward', 3], ['focus', 3], ['youth', 3]], 'costs': [3, 4, 5, 6]},
    'Seedbed': {'costs': [2, 3, 4, 5, 6], 'also': [{'tough': 1}]},
    'Bulwark': {'also': [{'tough': 1}]},
}
import json
from keywords_assign import NOT, STAT
S = list(csv.DictReader(open('work/synergies.tsv'), delimiter='\t'))
syn = collections.defaultdict(set)
for r in S: syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
src = collections.defaultdict(list)
import re, sys
from real_links import FAKE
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
w = csv.writer(open('keywords.tsv', 'w'), delimiter='\t', lineterminator='\n', quoting=csv.QUOTE_NONE, quotechar=None, escapechar='\\')
w.writerow(['keyword', 'rule', 'synergy', 'home', 'moment', 'jobs', 'signature', 'a_little', 'partners_carrying', 'how_factions_feed_it', 'sources', 'new_rule', 'not_for', 'pays', 'gets', 'three_copies', 'enemy_loses', 'stat', 'value', 'fx', 'test'])
for name, pair, rule, feed, new, home, moment, jobs, pays, gets, three, loses, value, fx in K:
    k = tuple(sorted(pair.split())); sig = ''.join(sorted(syn[k] - set(NOT.get(name, ''))))
    assert sig, name
    little = ''.join(L for L in sorted(F) if L not in sig and L not in NOT.get(name, '') and fits(L, *k))
    car = ''.join(sorted(sig + little))
    pc = [f"{a}{b} {part[a+b]}" for i, a in enumerate(car) for b in car[i+1:] if a+b in part]
    by = collections.OrderedDict()
    for r in src[k]:
        if r['game'] not in by: by[r['game']] = f"{r['game']}: {r['card_1']} -> {r['card_2']}"
    w.writerow([name, rule, f"{k[0]} + {k[1]}", home, moment, jobs, sig, little, ', '.join(pc), feed, ' | '.join(list(by.values())[:4]), new, NOT.get(name, ''), pays, gets, three, loses, STAT.get(name, ''), value, fx, json.dumps(TEST[name]) if name in TEST else ''])
