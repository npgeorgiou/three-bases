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
# duelyst: Lady Locke -> Golden Justicar | faeria: Architect -> Devouring Plant
# moment: round end; stands on: front cells, round end; jobs: take,hold. The dots stay. Early: a 2-cost unit is at +2 after one round. Late: +2 is small beside 3 lanes of supply. Best answer: kill it before the round ends, or take the other two lanes. 2x2: +2 once, not per cell.
 ('Root', 'defence_gain immobilize', "At round end, if I'm in a front cell, I gain +2 defence and can't be moved from it.", 'defence from any faction keeps it in the front', "NEW RULE: a unit that can't be moved", 'A', 'round end', 'take,hold'),
# duelyst: Lightchaser -> Divine Bond | faeria: Gabrian Commander -> Gabrian Enchantment | gwent: Reynard Odo -> Living Armor | runeterra: Lux: Illuminated -> Glacial Fell
# moment: a unit attacks or strikes; stands on: strikes; jobs: hold,remove. The tough units remove what they face. Early: a defence-heavy 2-cost unit kills a 2-cost unit. Late: grows with each defence gain. Best answer: many small hits lower its defence and its strike with it. 2x2: the same.
 ('Brace', 'defence_gain strikes_with_defence', 'If my defence is higher than my strength, I strike with my defence.', 'anything that gives defence raises the strike', 'NEW RULE: a strike with defence', 'A', 'a unit attacks or strikes', 'hold,remove'),
# duelyst: Golem Vanquisher -> Warblade | faeria: Volcanic Colossus -> Earthfire Shaker | gwent: The Mushy Truffle -> Temple of Melitele: Congregation | runeterra: Ambush -> Rumble (level 2)
# moment: a unit is placed; stands on: facing, reach; jobs: take,remove. A tough unit stops what it faces. Early: stops most 2-cost units. Late: big attackers have the strength to ignore it. Best answer: kill it from the side or with a spell. 2x2: faces both columns.
 ('Disarm', 'cant_attack defence_gain', "The enemy facing me can't attack while its strength is lower than my defence.", 'defence from any faction widens what it stops', "NEW RULE: a unit that can't attack", 'A', 'a unit is placed', 'take,remove'),
# duelyst: Circle of Desiccation -> Grimes | faeria: Doomsday -> Rakoan Shield Mates | gwent: Scorch -> Penitent | into_the_breach: Self-Destruct -> Pull-Tank
# moment: a unit dies; stands on: cells, dots; jobs: take,hold. Killing its front costs it no dot. Early: a 2-cost unit leaves a weak Husk. Late: a wipe leaves a row of them. Best answer: banish, or hit the Husk again. 2x2: four Husks; its lower strength for its cost limits them.
 ('Husk', 'board_wipe summon', 'When I die, each of my cells gets a Husk: 0 strength, defence equal to my strength, no supply.', "my wipes, the enemy's hits, any partner's sacrifice", 'NEW RULE: a unit left behind that is no card', 'B', 'a unit dies', 'take,hold'),
# duelyst: Gnasher -> Cascading Rebirth (follow-up) | faeria: Plague Bearer -> Shaytan Assassin | gwent: Sabrina Glevissig -> Elf and Onion Soup | inscryption: Bomb Latcher -> Necromancer
# moment: a unit is placed; stands on: cells, columns, fixed damage; jobs: take,remove. A spent unit becomes removal, to the back row too. Early: a 1-cost offering kills small units. Late: scales with what was spent. Best answer: kill the offering first. 2x2: two columns.
 ('Offer', 'aoe_damage sacrifice', "Place: you may kill an ally touching me. Each enemy in my column takes damage equal to that ally's defence.", "Husks and partners' cheap units are offerings", '', 'B', 'a unit is placed', 'take,remove'),
# faeria: Deathwish Ghoul -> Shaytan Assassin | marvel_snap: X-23 -> Zombie Captain Marvel | runeterra: Hunting Boar -> Mordekaiser (level 2)
# moment: round end; stands on: carry-over; jobs: hold,remove. The dying pays for the next move. Early: fills the empty carry-over. Late: the limit of 5 keeps it small. Best answer: kill nothing in that lane. 2x2: once.
 ('Tithe', 'base_resource_gain sacrifice', 'At round end, if an ally in my lane died this round, I carry over my supply.', 'any death in the lane, from either side', '', 'B', 'round end', 'hold,remove'),
# duelyst: Flaming Stampede -> Fog | faeria: Plague Bearer -> Village Elder | monster_train: Inferno -> Votivary | runeterra: Bellows Breath -> Ceaseless Sentry
# moment: a unit dies; stands on: draws, lanes; jobs: take,remove. Finds the next hit. Early: rarely fires. Late: once per unit per round, the hand limit of 10 stops it. Best answer: kill this unit. 2x2: once.
 ('Glean', 'aoe_damage draw', 'The first time each round an enemy in my lane dies, draw 1.', "any death of an enemy, a partner's too", '', 'C', 'a unit dies', 'take,remove'),
# duelyst: Spirit Harvester -> Sand Burrower | runeterra: Crimson Awakener -> Unworthy Soul
# moment: a unit returns to hand; stands on: reach, hand; jobs: hold,remove. Taking a hurt unit back also hits. Early: kills small front units. Late: melee reaches three at most. Best answer: kill it outright. 2x2: reaches more.
 ('Parting blow', 'aoe_damage return_from_board', 'When I go back to hand from the grid, I first strike every enemy I reach.', 'its own cards, or a partner or enemy sending it back', '', 'C', 'a unit returns to hand', 'hold,remove'),
# gwent: Kambi -> Sunset Wanderers | runeterra: Arena Bookie -> Stress Testing | sts1: Concentrate -> Expertise
# moment: round end; stands on: round end, back row, hand; jobs: take,hold. Turns cheap cards into the next spell. Early: swaps a weak card. Late: keeps the hand moving, never grows it. Best answer: reach the back row. 2x2: once.
 ('Cycle', 'discard draw', "At round end, if I'm in the back row, discard your cheapest card and draw 1.", 'draws from any faction, cards that pay on discard', '', 'C', 'round end', 'take,hold'),
# faeria: Unlikely Hero -> Gabrian Warden | gwent: Kaedweni Cavalry -> Watchman | runeterra: Legion General -> Lord Eldred, Mageseeker Leader
# moment: a unit is hit and survives; stands on: hits, shields; jobs: hold,remove. Many small hits no longer strip it. Early: ignores 1-damage hits. Late: a grown unit ignores most. Best answer: one big hit. 2x2: the same.
 ('Hardened', 'attack_gain damage_reduction', 'A hit weaker than my strength does nothing to me.', 'strength from any faction widens what it ignores', 'NEW RULE: a hit that does nothing', 'D', 'a unit is hit and survives', 'hold,remove'),
# duelyst: Hollow Grovekeeper -> Mana Deathgrip | faeria: Boulder Thrower -> Blood Obelisk | inscryption: Hydra -> Raccoon | runeterra: Grappling Hook -> The Darkin Staff
# moment: my unit kills; stands on: lane supply; jobs: take,remove. The kill pays the next attack. Early: a 2-cost unit gets its 2 back. Late: the limit of 12 caps it. Best answer: keep units out of its reach. 2x2: once.
 ('Spoils', 'attack_now base_resource_gain', 'The first time each round I kill, my lane gains supply equal to my supply, up to 12.', 'fights, strikes and spells that make it kill', '', 'D', 'my unit kills', 'take,remove'),
# duelyst: Sol -> Animus Plate | faeria: Volcanic Colossus -> Earthfire Shaker | runeterra: Kalista (level 2) -> Illaoi (level 2) | stormbound: Lunatic Lunas -> Herald’s Hymn
# moment: a base changes owner; stands on: bases, shields; jobs: take,hold. The unit that holds the line is ready again. Early: whole again before the answer. Late: a second attack for its supply. Best answer: cancel a dot before the line is whole. 2x2: takes a base alone, still once.
 ('Breach', 'attack_now defence_gain', "When my side takes my lane's base, I get back my lost defence and may attack once more, once each round.", 'any unit of mine that completes the line', 'NEW RULE: acting again in one round', 'D', 'a base changes owner', 'take,hold'),
# duelyst: Crimson Coil -> Ion | faeria: Volcanic Colossus -> Earthfire Shaker | into_the_breach: Enrage Shot -> Arachnoid | runeterra: Realm of Death -> Anivia (level 2)
# moment: a unit is placed; stands on: fixed damage, facing; jobs: take,remove. Empties the column before the front is filled. Early: kills a small unit from the back row. Late: softens a big one for the next hit. Best answer: tough front units. 2x2: faces two columns, one target each.
 ('Opening shot', 'attack_now damage', 'Place: the enemy facing me takes damage equal to my strength.', 'cards that send it back to hand fire it again', '', 'E', 'a unit is placed', 'take,remove'),
# faeria: Volcanic Colossus -> Earthfire Shaker | gwent: Thaler -> Carlo Varese | runeterra: Bloodcursed Harpy -> Xerath's Rite of the Arcane (created) | sts1: Barricade -> Body Slam
# moment: a unit is hit and survives; stands on: facing, strength; jobs: hold,remove. It stays but stops doing harm. Early: a small hit disarms a 2-cost unit. Late: big units need several. Best answer: kill this unit, or step a different unit up. Only the facing enemy, so no lane is locked from the back. 2x2: two columns.
 ('Daze', 'cant_attack damage', 'When the enemy facing me is hit and lives, it loses that much strength for good.', 'any hit on the facing enemy', '', 'E', 'a unit is hit and survives', 'hold,remove'),
# duelyst: Spirit Harvester -> Jaxi | gwent: Sigvald -> Svalblod | into_the_breach: Arachnoid Injector -> Arachnoid | stormbound: Toxic Sacrifice -> Avian Stalkers
# moment: a player passes; stands on: passing, columns, fixed damage; jobs: take,hold,remove. Waiting is not free. Early: a 2-cost unit kills nothing big, but softens. Late: hits once a round only. Best answer: act until it is safe, or kill the back row. 2x2: two columns.
 ('Watch', 'ping positional', "The first time each round the enemy passes, if I'm in the back row, the enemy furthest back in my column takes damage equal to my supply.", 'any pass of the enemy', '', 'E', 'a player passes', 'take,hold,remove'),
# duelyst: Alcuin Fugitive -> Duskweaver | faeria: Gemshell Tortoise -> Gagana, Treasure Seeker | gwent: Arachas Queen -> Runemage | marvel_snap: Multiple Man -> The Collector
# moment: a card is made; stands on: cards in hand; jobs: take,hold. More units than the enemy has answers. Early: a second cheap unit. Late: a copy of his big one, still paid in supply. Best answer: place nothing facing, or cheap units. 2x2: one copy.
 ('Double', 'copy generate_cards', 'Place: put in your hand a copy of the enemy unit facing me.', 'every unit the enemy places is something to copy', '', 'F', 'a card is made', 'take,hold'),
# gwent: Gorthur Gvaed -> Viper Witcher Alchemist | marvel_snap: Agatha Harkness -> Korg | runeterra: Manasoul Student -> Flashbomb Peddler
# moment: a player passes; stands on: passing, hand; jobs: hold,remove. Passing to wait costs him a draw slot. Early: little, hands are small. Late: blocks one of 10 places, never more. Best answer: act before passing. 2x2: the same.
 ('Clutter', 'free_play junk_cards', "When the enemy passes and holds no Junk, he gets a Junk card: it can't be played and leaves his hand at the end of the next round.", 'works with any faction that makes the enemy wait', "NEW RULE: a Junk card that can't be played", 'F', 'a player passes', 'hold,remove'),
# gwent: Dandelion: Poet -> Syanna | inscryption: Master Bleene -> Necromancer | marvel_snap: Cable -> Misery | runeterra: Protective Broodfather -> Headmistress Telsi
# moment: a spell is cast; stands on: lanes, spells; jobs: take,remove. One card answers two. Early: repeats a cheap spell. Late: needs a big body for a big spell. Best answer: kill this unit before the spell. 2x2: once.
 ('Encore', 'draw repeat_trigger', 'The first spell you cast in my lane each round happens twice, if it costs no more than my supply.', "any spell, a partner's too", 'NEW RULE: a spell that happens twice', 'F', 'a spell is cast', 'take,remove'),
# duelyst: Excelsious -> Life Coil | faeria: Gabrian Noble -> Illusion of Grandeur | gwent: Siren -> Overwhelming Hunger | marvel_snap: Misery -> Venom
# moment: a unit is placed; stands on: rows; jobs: take,hold. Small units become one holder. Early: eats one 1-cost unit. Late: eats two. Best answer: kill it or send it back to hand. 2x2: eats beside both rows.
 ('Devour', 'positional stat_multiply', 'Place: kill the allies beside me in my row. I gain their strength and defence.', "its own small units and a partner's", '', 'G', 'a unit is placed', 'take,hold'),
# duelyst: Circle of Desiccation -> Grimes | faeria: Doomsday -> Thyrian Globe | gwent: Scorch -> Ruehin | into_the_breach: Self-Destruct -> Ramming Speed
# moment: a unit attacks or strikes; stands on: rows, strikes; jobs: take,remove. Clears a front row. Early: weak strength kills only small units. Late: a grown unit clears the row. Best answer: place in different rows. 2x2: one row, the target's.
 ('Maw', 'board_wipe positional', "When I attack, I also strike the other enemies in the target's row.", 'strength from any faction', 'NEW RULE: a strike on a row', 'G', 'a unit attacks or strikes', 'take,remove'),
# duelyst: Carrion Collector -> Corporeal Cadence | faeria: Eredon, Voice of All -> Shaytan Assassin | gwent: Iris von Everec -> Cyclops | marvel_snap: Headpool -> Venom
# moment: round end; stands on: round end, rows, hand; jobs: hold,remove. The dead feed the next unit. Early: a 1-cost unit doubles. Late: +2|+2 a round stays small. Best answer: leave the row alone. 2x2: two rows, still once.
 ('Brood', 'in_hand_buff sacrifice', 'At round end, if an ally in my row died this round, the cheapest unit in your hand gains +2|+2.', 'any death in the row', 'NEW RULE: a card in hand grows', 'G', 'round end', 'hold,remove'),
# duelyst: Trinity Oath -> Lightchaser | runeterra: Redoubled Valor -> Retired Reckoner | stormbound: Temple of Time -> Greenwood Ancients
# moment: a unit is hit and survives; stands on: hits; jobs: take,remove. Its own hits feed it. Early: +2 nearly doubles a small unit. Late: once a round, so never huge fast. Best answer: kill it in one hit. 2x2: once.
 ('Scarred', 'heal permanent_growth', "The first time each round I'm hit and live, I gain +2 strength.", "its own small hits, or the enemy's", '', 'H', 'a unit is hit and survives', 'take,remove'),
# duelyst: Hexclaw -> Blood Echoes | gwent: Scorch -> Ruehin | inscryption: Bomb Latcher -> Necromancer | marvel_snap: Galactus -> Wolverine
# moment: round end; stands on: round end, discard pile, cells; jobs: take,hold. Its own sweeps cost it nothing lasting. Early: the unit is back for supply. Late: holds the dot after a wipe. Best answer: fill its cells or banish it. 2x2: needs all four cells.
 ('Undying', 'friendly_fire revive', 'At round end, the first time I have died, I come back to my cells if they are empty.', 'any death, its own hits included', 'NEW RULE: coming back from the discard pile', 'H', 'round end', 'take,hold'),
# duelyst: Decimate -> Sellsoul | gwent: Scorch -> Sabrina Glevissig | stormbound: Vindictive Wretches -> Broken Truce
# moment: a unit is placed; stands on: strikes, cells; jobs: hold,remove. One card hurts them and feeds mine. Early: place it apart if allies are thin. Late: sets off many Scarred units. Best answer: tough facing unit. 2x2: touches more allies.
 ('Frenzy', 'destroy friendly_fire', 'Place: I strike the enemy facing me and every ally touching me.', 'sets off every hurt-unit effect of mine', '', 'H', 'a unit is placed', 'hold,remove'),
# duelyst: Oak in the Nemeton -> Snow Rippler | faeria: Triton Trainer -> Monstrous Hydra | gwent: Siren -> Necromancer's Tome | inscryption: Buff Conduit -> Muscle Mage
# moment: round end; stands on: moving, round end, front cells; jobs: take,hold. Grown units take the dots without paying. Early: back row to middle. Late: stops growing at the front. Best answer: fill the cells ahead. 2x2: moves as one.
 ('Advance', 'attack_gain positional', 'At round end, if the cells ahead of me are free, I move one row forward and gain +2 strength.', 'any strength gain makes the arrival count', 'NEW RULE: a free move', 'I', 'round end', 'take,hold'),
# duelyst: Khanuum-ka -> Arid Unmaking | faeria: Annoying Gnat -> Void Guardian | marvel_snap: Nimrod -> Venom | runeterra: Anivia -> Mordekaiser (level 2)
# moment: a unit dies; stands on: cells; jobs: hold,remove. A grown unit outlives the answer. Early: trades a 1-cost unit for the grown one. Late: needs neighbours, which three lanes afford. Best answer: kill the neighbours first. 2x2: has more neighbours.
 ('Shed', 'cheat_death sacrifice', 'When I would die, an ally without Shed touching me dies instead.', "a partner's cheap units are what it sheds", '', 'I', 'a unit dies', 'hold,remove'),
# duelyst: Ethereal Blades -> Bloodsworn Gambler | faeria: Earthfire Shaker -> Grappling Hook | inscryption: Alpha -> Daus | runeterra: Mountain Sojourners -> Trevor Snoozebottom
# moment: a unit attacks or strikes; stands on: strikes, facing; jobs: take,remove. Growing also removes. Early: one buff kills a small unit. Late: once a round. Best answer: leave the column empty. 2x2: one of the two columns.
 ('Surge', 'attack_gain attack_now', 'The first time each round I gain strength or defence, I strike the enemy facing me.', "any strength or defence gain, a partner's too", '', 'I', 'a unit attacks or strikes', 'take,remove'),
# marvel_snap: Corvus Glaive -> Toxin | runeterra: Shellshocker -> Unworthy Soul
# moment: a unit returns to hand; stands on: lane supply, hand; jobs: take,hold. Pays to place it again. Early: the unit is paid back. Late: the limit of 12 caps it. Best answer: kill it instead. 2x2: once.
 ('Homecoming', 'base_resource_gain return_from_board', 'When I go back to hand from the grid, my lane gains supply equal to my supply, up to 12.', "its own cards, a partner's or the enemy's", '', 'J', 'a unit returns to hand', 'take,hold'),
# duelyst: Chaos Elemental -> Glacial Fissure | faeria: Flash Wind -> Windstorm Archer | inscryption: Wiseclock -> Kind Cell | into_the_breach: Prime Spear -> Cascading Resonator
# moment: a unit is placed; stands on: columns, moving, fixed damage; jobs: take,remove. Brings the back row to where it can be hit. Early: kills a small gun. Late: sets up the next attack. Best answer: keep his front cell filled; it then only takes the damage. 2x2: two columns.
 ('Hook', 'forced_movement positional', 'Place: the enemy furthest back in my column moves to its front cell, if free, and takes damage equal to my strength.', 'returning it to hand hooks again', '', 'J', 'a unit is placed', 'take,remove'),
# duelyst: Sandswirl Reader -> Recombobulus | gwent: Ardal aep Dahy -> Baccalà | runeterra: Defiant Dance -> Gorlith the Unscalable
# moment: a base changes owner; stands on: bases, hand; jobs: hold,remove. Taking the base costs him the unit. Early: undoes a cheap push. Late: he pays a big unit again. Best answer: take with a unit that faces an empty column. 2x2: faces two, sends one.
 ('Undertow', 'bounce_enemy movement', "When the enemy takes my lane's base, the enemy facing me goes back to hand.", 'sets off when any enemy unit completes his line', '', 'J', 'a base changes owner', 'hold,remove'),
# duelyst: Xenkai Cannoneer -> DECEPTIB0T | gwent: War Chariot -> Redanian Secret Service
# moment: a unit is placed; stands on: supply; jobs: take,remove. Takes a thin lane in one turn. Early: saves half the price of acting. Late: a big unit acts at once. Best answer: tough front units. 2x2: the same.
 ('Rush', 'haste summon', "My attack in the round I'm placed costs no supply.", 'any way of placing it again', 'NEW RULE: a free attack', 'K', 'a unit is placed', 'take,remove'),
# duelyst: Aymara Healer -> Arid Unmaking | faeria: Enslaved Priest -> Bloated Toad | gwent: Rotfiend -> Overwhelming Hunger | monster_train: Devourer of Death -> Hallowed Halls
# moment: a unit dies; stands on: fixed damage, facing; jobs: hold,remove. Dying is never wasted. Early: trades up. Late: punishes a big attacker a little. Best answer: kill it from a column it doesn't face. 2x2: one of two columns.
 ('Sting', 'damage sacrifice', 'When I die, the enemy facing me takes damage equal to my strength.', "its own sacrifices or the enemy's kills", '', 'K', 'a unit dies', 'hold,remove'),
# duelyst: Lady Locke -> Radiant Standard | gwent: Leticia Charbonneau -> Redanian Secret Service | marvel_snap: Basic Arrow -> Malekith | runeterra: The Undying -> Dragonsong Dreamer
# moment: a base changes owner; stands on: bases, lanes; jobs: take,hold. The taken base is harder to take back. Early: two units grow. Late: a full lane grows once a round. Best answer: cancel a dot before the line is whole. 2x2: takes alone, gains for others only.
 ('Banner', 'buff summon', "When my side takes my lane's base, the allies in my lane gain +2 strength, once each round.", 'any unit of the lane that completes the line', '', 'K', 'a base changes owner', 'take,hold'),
# duelyst: Excelsious -> Halo Bulwark | faeria: Emerald Salamander -> Ulani, Defender of Oversky | gwent: Immortals -> Knight-Errant | into_the_breach: Enrage Shot -> Shield-Tank (unit)
# moment: round end; stands on: shields, cells, round end; jobs: take,hold. The enemy's small hits are wasted. Early: one neighbour. Late: several. Best answer: finish a unit in the same round. 2x2: touches more.
 ('Shelter', 'positional shield', 'At round end, the allies touching me get back their lost defence.', "any ally, a partner's too", 'NEW RULE: restoring lost defence', 'L', 'round end', 'take,hold'),
# monster_train: Steel Enhancer -> Penumbra | runeterra: Cithria, Lady of Clouds -> Xolaani the Bloodweaver
# moment: a unit attacks or strikes; stands on: strikes, rows; jobs: take,remove. Softly hitting units still reach the back. Early: rarely anything left. Late: kills two. Best answer: keep the cell behind empty. 2x2: each target's own column.
 ('Pierce', 'defence_gain excess_damage', 'When I strike, the damage beyond what kills goes to the enemy behind.', 'strength from any faction', 'NEW RULE: the rest of a hit goes on', 'L', 'a unit attacks or strikes', 'take,remove'),
# duelyst: Halo Bulwark -> Sol Pontiff | faeria: Ulani, Defender of Oversky -> Verduran Emissary | gwent: Cintrian Artificer -> Immortals | runeterra: Sacred Protector -> Shen (level 2)
# moment: a unit is hit and survives; stands on: hits, cells; jobs: hold,remove. Its neighbours outlast him, then answer. Early: saves a small unit. Late: once a round, so no wall of shields grows fast. Best answer: kill in one hit. 2x2: more neighbours, still once.
 ('Warden', 'shield stat_gain', 'The first time each round an ally touching me is hit and lives, it gains +2 defence.', 'any hit on an ally', '', 'L', 'a unit is hit and survives', 'hold,remove'),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {'Husk': 'H', 'Undying': 'B', 'Offer': 'G', 'Devour': 'B', 'Breach': 'I'}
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
