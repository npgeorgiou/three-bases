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
# A. Lady Locke -> Golden Justicar (duelyst), Architect -> Devouring Plant (faeria): units that can't move grow tougher. Round end, the
# front cell and its dot. Holds and takes: a unit that stays in its front cell outgrows what faces it. Early: a cost-2 in
# front gains +1 each round end, the enemy must kill it at once; late: three copies end each round larger, the enemy's
# answer is a big hit in one action, which the growth makes harder each round; a 2x2 grows once (one unit), never per cell.
('Rooted', 'defence_gain immobilize', 'Immobile. At round end, I gain +1 stat.', "A's own Immobile units; any faction's units that hold a front cell", '', 'A', 'round end', 'hold,take',
 'stats now, and it can never move', '+1 stat each round end', 'three front units each +1 at every round end: +6 over two rounds', 'his hits must come at once, before it grows', 'each: stat 1 ; budget: 0.5',
 '[{"fixed": 1}, ' + S1 % ('round_end', 'def', 1) + ']'),
# A. Lightchaser -> Divine Bond (duelyst), Gabrian Commander -> Gabrian Enchantment (faeria): defence turned into strikes. The facing
# enemy, the front row across the base. Removes and holds: whoever hits it and fails to kill it is hit back. Early: a 1|3
# hit for 2 answers with 1 (its defence left); late: a 2x2 with 6 defence answers each hit with 6 on the enemy facing it;
# best answer: kill it in one hit, or hit it from a cell it does not face. Played out: it pays only when it is hit.
('Bulwark', 'attack_gain strikes_with_defence', "When I'm hit and survive, the enemy facing me takes damage equal to my defence.", "any faction's tough units in the front row; enemies that attack them", '', 'A', 'a unit is hit and survives', 'remove,hold',
 'stats for the keyword', 'damage equal to its defence each time it survives a hit', 'three front units punish every hit that does not kill: the enemy must kill them in one action', 'the unit facing it, or the attack that hit it', 'each: damage 3 ; budget: 1.5',
 '[' + '{"when": "hit", "do": "damage", "n": "def", "to": "facing"}' + ']'),
# A. Lady Locke -> Golden Justicar (duelyst), Unlikely Hero -> Shamanic Dance (faeria): the tough unit draws the attacks. Reach, the front
# row. Holds and takes: the enemy's attacks go into my toughest unit, the units beside it keep their dots. Early: a 1|4
# in front-middle takes every attack of the enemy's melee front; late: his Ranged units must hit it first too; best
# answer: a spell or ability, which this does not stop. A back-row Guard is reached only by Ranged units: it is placed in front.
('Guard', 'defence_gain taunt', 'Enemies that can reach me must attack me.', "A's tough units; partners whose units hold dots beside it", 'NEW RULE: an enemy unit that can reach a unit with Guard may attack only units with Guard; spells and abilities are not attacks and are not stopped', 'A', 'a unit attacks or strikes', 'take,hold,remove',
 'stats for the keyword', 'the enemy attacks only it while it is in reach', 'three Guards in three lanes: every enemy attack goes into the toughest units', 'the choice of what to attack', 'each: action 1 ; budget: 0.5',
 '[{"guard": 1}]'),
# B. Circle of Desiccation -> Grimes (duelyst), Doomsday -> Rakoan Shield Mates (faeria): units die and leave units behind. Each cell of a
# dying unit, the dots. Takes and holds: a kill no longer clears my front cell. Early: a cost-2 dies and a 1|1 still fills
# its dot; late: a 2x2 leaves four 1|1s, each cancelling or giving a dot; best answer: hit the 1|1s, one action each. A 1|1 is
# far weaker than what died and has no keyword, so nothing repeats.
('Remnant', 'board_wipe summon', 'When I die, a 1|1 with no keywords and no supply is put in each of my cells.', "B's sacrifices and board wipes; any faction's kills of B's units", '', 'B', 'a unit dies', 'take,hold',
 'stats for the keyword', 'a 1|1 in each of its cells when it dies', 'three deaths leave 1|1s in three front cells: the enemy needs one more action for each', 'the cell he just cleared', 'each: unit 2 ; budget: 1.5',
 '[{"when": "dies", "do": "token", "each": 1, "to": "me"}]'),
# B. Pandamonium -> Manakite Drifter (duelyst), Doomsday -> Rakoan Reveller (faeria): a wiped board pays supply. The lane's supply and
# its base. Takes and removes: losing the base gives the supply to take it back this round. Early: round 2, a lane of 2
# supply gains 3 and can place again; late: lanes are full of supply, so it pays mostly early; best answer: take the base
# at round end, when the supply can't be spent (it is carried over as leftover).
('Tithe', 'board_wipe resource_gain', "When my lane's base becomes the enemy's, my lane gains 2 supply, up to 12.", "B's units that die and lose the base; the enemy's attacks", '', 'B', 'a base changes owner', 'take,remove',
 'stats for the keyword', '2 supply in its lane when the base is lost', 'three units in a lane give 6 supply when it falls, enough to retake it at once', 'the base he took, often in the same round', 'each: supply 2 ; budget: 0.5',
 '[{"when": "base_lost", "do": "supply", "n": 2, "to": "owner"}]'),
# B. Darkfire Sacrifice -> Azure Horn Shaman (duelyst), Shaytan Assassin -> Verduran Emissary (faeria): units given up feed the next.
# Deaths in my lane this round. Holds and removes: B's sacrifices and the enemy's kills earlier in the round make it big.
# Early: one ally died, +1; late: B's sacrifices give +2 or +3; best answer: kill nothing in that lane, which leaves B's
# dots standing. It counts deaths, never doubles, and asks for nothing the baseline lacks (allies die in most rounds).
('Hungry', 'sacrifice stat_gain', "When I'm placed, I gain +1 stat for each ally of mine that died in my lane this round.", "B's sacrifices; the enemy's kills", '', 'B', 'a unit is placed', 'hold,remove',
 'stats for the keyword', '+1 stat for each ally that died in its lane this round', 'three placed after deaths each arrive larger', 'the gain of his kills', 'each: stat 1 ; times: 1 (once, when placed, about one death before it) ; budget: 0.5',
 '[{"when": "placed", "do": "stat", "stat": "str", "n": "deaths", "to": "me"}]'),
# C. Sunriser -> Lionize (duelyst), Corpse Explosion -> Glass Knife (sts1): one blow hits many. The base, reach. Removes and
# takes: taking a lane hits everything my units there reach. Early: round 2, a front-middle unit takes the base and hits
# all three enemy front units for 1; late: three units in a lane hit each enemy they reach three times; best answer: take
# the base at round end, when nothing is left to answer. Each unit hits only what it reaches.
('Sweep', 'aoe_damage multi_attack', "When my lane's base becomes yours, each enemy I can reach takes 1 damage.", "C's and E's units that take bases", '', 'C', 'a base changes owner', 'remove,take',
 'stats for the keyword', '1 damage on each enemy in reach when the lane turns', 'three units in a lane put 3 damage on every enemy they reach when it turns', 'defence on every unit in reach', 'each: damage 2 ; budget: 0.5',
 '[{"when": "base_mine", "do": "damage", "n": 1, "to": "reach"}]'),
# C. Wind Shrike -> Arid Unmaking (duelyst), Baron Thulgar -> Shaytan Assassin (faeria): a unit given up gives a card. The hand. Holds
# and removes: what dies in the sweep comes back as a card. Early: a cost-1 dies and draws; late: once per card, so three
# copies draw three over a game, never a deck; best answer: leave it alive, which leaves its dot cancelled.
('Last Word', 'draw sacrifice', 'When I die, draw 1.', "C's sacrifices; the enemy's kills", '', 'C', 'a unit dies', 'hold,remove',
 'stats for the keyword', 'a card when it dies', 'three deaths over three rounds draw three cards', 'the card his kill gives me', 'each: draw 1 ; budget: 1',
 '[{"when": "dies", "do": "draw", "n": 1, "to": "owner"}]'),
# C. Blaze Hound -> Orbrider (duelyst), Shadow Assassin -> Unworthy Soul (runeterra): a unit sent back to hand gives a card. The hand.
# Takes and holds: C's own cards send its units back to be placed again, and each return draws. Early: a cost-1 sent back
# by a spell draws one; late: once per return, so it never empties the deck; best answer: kill it before it goes back.
('Recall', 'draw return_from_board', 'When I go back to your hand, draw 1.', "C's cards that send its units back; J's and partners' returns", '', 'C', 'a unit returns to hand', 'take,hold',
 'stats for the keyword', 'a card each time it goes back to hand', 'three returns draw three cards', 'the cards he faces next round', 'each: draw 1 ; budget: 0.5',
 '[{"when": "returned", "do": "draw", "n": 1, "to": "owner"}]'),
# D. Hollow Grovekeeper -> Mana Deathgrip (duelyst), Boulder Thrower -> Blood Obelisk (faeria): an attack that wins pays supply. The base
# and the lane's supply. Takes and removes: taking a base pays the next attack. Early: round 2, the base turns and 2
# supply place one more unit; late: lanes are full, it pays less; best answer: take it back at once, then it is earned again.
('Rally', 'attack_now base_resource_gain', "When my lane's base becomes yours, my lane gains 2 supply, up to 12.", "D's attacks that take bases; partners' units that fill the dots", '', 'D', 'a base changes owner', 'take,remove',
 'stats for the keyword', '2 supply in its lane when the base is taken', 'three units in a lane give 6 supply on taking it', 'the base, and the tempo of its next action', 'each: supply 2 ; budget: 1.5',
 '[{"when": "base_mine", "do": "supply", "n": 2, "to": "owner"}]'),
# D. Unlikely Hero -> Gabrian Warden (faeria), Kaedweni Cavalry -> Watchman (gwent): less damage taken. Shields, the front row. Holds and
# takes: small hits do nothing, the unit stays in its front cell. Early: a 1-strength hit breaks nothing; late: big hits
# still kill it; best answer: one big hit. A 2x2 takes 1 less from each hit.
('Bastion', 'attack_gain damage_reduction', 'Each hit on me deals 1 less damage.', "D's shielded front units; partners' tough units", '', 'D', 'a unit is hit and survives', 'hold,take',
 'stats for the keyword', '1 less damage from every hit', 'three front units shrug off small hits and spells of 1', 'his small hits', 'each: stat 1 ; times: 1 (every hit on a front unit, about one a round) ; budget: 0.5',
 '[{"armor": 1}]'),
# D. War Surge -> Bloodsworn Gambler (duelyst), Cithria the Bold -> The List (runeterra): a unit that toughens as it fights. The
# front row across the base. Removes and holds: each attack leaves it harder to kill back. Early: a 2|2 attacks, 2|3;
# late: it attacks every round and outlasts the facing units; best answer: kill it before it attacks. A 2x2 attacks once a round.
('Vanguard', 'defence_gain fight_enemy', 'When I attack, I gain +2 stat.', "D's front attackers; partners' attackers (L)", '', 'D', 'a unit attacks or strikes', 'remove,hold',
 'stats for the keyword', '+2 stat each time it attacks', 'three front attackers each +2 a round', 'the hit back that would kill it', 'each: stat 2 ; budget: 0.5',
 '[' + S1 % ('attacks', 'def', 2) + ']'),
# E. Crimson Coil -> Ion (duelyst), Volcanic Colossus -> Earthfire Shaker (faeria): units that hit as they arrive. The facing enemy.
# Removes and takes: the unit cancelling my dot is hit before it can answer. Early: a 2|1 placed hits the 1|2 facing it;
# late: a back-row unit hits the enemy furthest back in its column; best answer: no unit in that column. It is a Place
# effect, once per card.
('Searing', 'attack_now damage', "When I'm placed, the enemy facing me takes damage equal to my strength.", "E's units of every row; partners' units that move it again (Place again)", '', 'E', 'a unit is placed', 'remove,take',
 'stats for the keyword', 'a hit as it arrives', 'three hits on the units facing them', 'a unit, or its shields', 'each: damage 3 ; times: 1 (once, when placed) ; budget: 1',
 '[{"when": "placed", "do": "damage", "n": "str", "to": "facing"}]'),
# E. Volcanic Colossus -> Earthfire Shaker (faeria), Thaler -> Carlo Varese (gwent): damage that leaves the unit weaker. The hit enemy.
# Removes and holds: an enemy hit and not killed hits less for good. Early: a 2|3 hit for 1 becomes 1|3; late: hit twice it
# deals nothing; best answer: hit back first. Only what I hit, never the whole lane.
('Scorch', 'cant_attack damage', 'When I hit an enemy and it survives, it loses 2 strength.', "E's Ranged units; partners' attackers", '', 'E', 'a unit is hit and survives', 'remove,hold',
 'stats for the keyword', '2 strength off each enemy it hits and leaves alive', 'three Ranged units take 2 strength a hit from the enemy front', 'strength, for good', 'each: damage 2 ; times: 2 (tough enemies survive its hits) ; budget: 1',
 '[{"when": "struck", "do": "stat", "stat": "str", "n": -2, "to": "target"}]'),
# E. Bonereaper -> Stygian Observer (duelyst), Flash Salmon -> Dream Keeper (faeria): units that grow while they wait. Carry-over.
# Holds and takes: supply left unspent becomes strength in the back row. Early: round 1-2 little is left, it grows little;
# late: carry-over gains almost every round, so it grows once a round; best answer: kill it early. Lands on the unit itself.
('Kindling', 'cant_attack in_hand_buff', 'When your carry-over gains supply, I gain +1 stat.', "every faction's unspent supply", '', 'E', 'carry-over is gained', 'hold,take',
 'stats for the keyword', '+1 stat when carry-over gains', 'three units each +1 a round, +6 over two rounds', 'the time to kill it', 'each: stat 1 ; budget: 0.5',
 '[' + S1 % ('carry', 'str', 1) + ']'),
# F. Alcuin Fugitive -> Duskweaver (duelyst), Gemshell Tortoise -> Gagana (faeria): a card that makes more of itself. The hand. Takes and
# holds: a killed unit is placed again. Early: a cost-2 dies and comes back to hand without its keyword; late: three copies
# give three more bodies; best answer: none on the board, so he must spend actions twice. The copy has no keyword, so it never repeats.
('Echo', 'copy generate_cards', 'When I die, a copy of me with no keywords goes to your hand.', "F's units; the enemy's kills", '', 'F', 'a unit dies', 'take,hold',
 'stats for the keyword', 'a copy of the card when it dies', 'three deaths give three cards that are placed again', 'the card his kill should have cost me', 'each: draw 1 ; budget: 0.5',
 '[{"when": "dies", "do": "copy", "to": "owner"}]'),
# F. Alcuin Fugitive -> Theobule (duelyst), Gemshell Tortoise -> Gagana (faeria): drawing makes cards stronger. Draws by cards. Holds and
# removes: each card that draws grows the units already placed. Early: one draw card gives +1; late: F's draws give +1
# each, only when the player plays a drawing card; best answer: kill it before the draws. Lands on the unit itself.
('Studied', 'copy draw', 'When a card of yours makes you draw, I gain +1 stat.', "F's drawing cards; partners' drawing cards (C)", '', 'F', 'a card is drawn', 'hold,remove',
 'stats for the keyword', '+1 stat each time a card draws', 'three units each +1 per drawing card played', 'the time to kill it', 'each: stat 1 ; budget: 0.5',
 '[{"when": "drawn", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
# F. Dandelion: Poet -> Syanna (gwent), Agatha Harkness -> Surge (marvel_snap): free actions that repeat. The base, moves and attacks.
# Takes and removes: taking a base readies the unit to act again. Early: it moves into the next cell and attacks again
# (paying again); late: with supply, two actions where he has one; best answer: take back the base, which does not undo it.
('Again', 'free_play repeat_trigger', "When my lane's base becomes yours, I can attack again this round, at no cost.", "F's and K's units that take bases", '', 'F', 'a base changes owner', 'take,remove',
 'stats for the keyword', 'a free second attack', 'three units each attack twice in the round the base turns', 'the time between my actions', 'each: action 3 ; budget: 1',
 '[{"when": "base_mine", "do": "reattack", "to": "me"}, {"when": "base_mine", "do": "free", "to": "me"}]'),
# G. Lady Locke -> Orbrider (duelyst), Ruunin -> Meteor (faeria): a row that feeds its unit. My row, round end. Holds and takes: the big
# unit grows from the line beside it. Early: one ally beside, +1 a round; late: a full row gives +2 a round; best answer:
# kill the units beside it. A 2x2 counts the units beside its two rows.
('Feeding', 'buff positional', 'At round end, I gain +1 stat for each ally beside me in my row.', "G's rows of units; any faction's units placed beside it", '', 'G', 'round end', 'hold,take',
 'stats for the keyword', '+1 stat a round for each ally beside it', 'three in one row each grow +2 a round', 'the units beside it, or the round', 'each: stat 1 ; budget: 0.5',
 '[{"when": "round_end", "do": "stat", "stat": "str", "n": "beside", "to": "me"}]'),
# G. Plasma Storm -> Azure Horn Shaman (duelyst), Doomsday -> Earthfire Shaker (faeria): what survives a wipe grows. Deaths in my lane.
# Holds and removes: every ally that dies makes the last one bigger. Early: one death, +1; late: G's sacrifices give +2 or
# +3 a round; best answer: kill it first.
('Glutton', 'board_wipe defence_gain', 'When an ally in my lane dies, I gain +1 stat.', "G's sacrifices; the enemy's kills", '', 'G', 'a unit dies', 'hold,remove',
 'stats for the keyword', '+1 stat for each ally that dies in its lane', 'three in a lane grow with every death there', 'the gain of his kills', 'each: stat 1 ; times: 1 (allies die in its lane about once while it lives) ; budget: 0.5',
 '[{"when": "ally_dies", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
# G. Failed Experiment -> Shaytan Monstrosity (faeria), Cyclops -> Bleeding Effigy (gwent): a unit that grows on what it takes. My kills.
# Removes and takes: each kill makes it able to kill bigger. Early: a 2|2 kills a 1|1, 3|2; late: a 2x2 grows each round it
# kills; best answer: a unit it can't kill in one hit.
('Swallow', 'sacrifice stat_multiply', 'When I kill an enemy, I gain +2 stat.', "G's and K's attackers", '', 'G', 'my unit kills', 'remove,take',
 'stats for the keyword', '+2 stat a kill', 'three each grow a kill at a time', 'a unit, and the next one is harder to keep', 'each: stat 2 ; budget: 0.5',
 '[{"when": "kills", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
# H. Blistering Skorn -> Gor (duelyst), Plague Bearer -> Annoying Gnat (faeria): units that survive hits on everything. Round end, shields.
# Holds and takes: H's own hits on both sides are healed at round end, the enemy's are not. Early: a 2|3 hit for 2 is whole
# again; late: three copies make every hit that does not kill wasted; best answer: kill in one action.
('Mend', 'aoe_damage cheat_death', 'At round end, I heal all damage.', "H's hits on its own units; the enemy's hits", '', 'H', 'round end', 'hold,take',
 'stats for the keyword', 'all damage healed each round end', 'three units start each round whole', 'every hit that did not kill', 'each: stat 2 ; budget: 1',
 '[{"when": "round_end", "do": "heal", "n": "all", "to": "me"}]'),
# H. Punish -> Shadowdancer (duelyst), Salamandra Assassin -> Ignatius Hale (gwent): a kill heals. My kills, the units around me. Removes
# and holds: the unit that kills heals the line it stands in. Early: a kill heals one ally; late: a kill heals a whole
# front row hurt by H's own hits; best answer: kill the units around it first.
('Butcher', 'destroy heal', 'When I kill an enemy, each ally adjacent to me heals all damage.', "H's hits on its own units; any faction's units around it", '', 'H', 'my unit kills', 'remove,hold',
 'stats for the keyword', 'all damage healed on each adjacent ally when it kills', 'three kills heal three lines', 'the damage he put on my line', 'each: stat 2 ; budget: 0.5',
 '[{"when": "kills", "do": "heal", "n": "all", "to": "adjacent"}]'),
# H. Necrotic Sphere -> Soul Grimwar (duelyst), Plague Bearer -> Seedling (faeria): units hurt by their own side grow. Placing, shields.
# Takes and removes: it arrives hurt and stronger, H's heals make it whole. Early: a 2|2 placed is a 4|2 with 1 damage;
# late: with Mend it is whole at round end; best answer: kill it while hurt.
('Bloodletting', 'friendly_fire permanent_growth', "When I'm placed, I take 1 damage and gain +2 stat.", "H's heals; partners' heals (L)", '', 'H', 'a unit is placed', 'take,remove',
 'stats, and 1 damage when placed', '+2 stat', 'three units placed stronger, each hurt by 1', 'the hit it would need to kill it', 'each: stat 1 ; times: 1 (once, when placed) ; budget: 0.5',
 '[{"when": "placed", "do": "damage", "n": 1, "to": "me"}, ' + S1 % ('placed', 'str', 2) + ']'),
# I. Oak in the Nemeton -> Snow Rippler (duelyst), Triton Trainer -> Monstrous Hydra (faeria): growth from where it stands. The base. Takes
# and holds: the units that take a base grow, so they keep it. Early: round 2-3, +2 on the unit that took it; late: three
# copies grow +2 each time the lane turns; best answer: take the base back, which makes it grow again when it turns again.
('Outgrow', 'attack_gain positional', "When my lane's base becomes yours, I gain +2 stat.", "I's front units; partners' units that take bases", '', 'I', 'a base changes owner', 'take,hold',
 'stats for the keyword', '+2 stat each time its lane is taken', 'three units in a lane each +2 when it turns', 'the base, then the hit he needs to take it back', 'each: stat 2 ; budget: 0.5',
 '[' + S1 % ('base_mine', 'str', 2) + ']'),
# I. Mortar-maw -> Teleport (duelyst), Boulder Thrower -> Desert Twister (faeria): a move that readies an attack. Moves, reach. Takes and
# removes: it moves into a cell from which it reaches more and attacks again. Early: a move is costly, so seldom; late:
# supply pays the move and two attacks; best answer: no unit in its new reach.
('Stride', 'attack_now movement', 'When I move to another cell, I can attack again this round, at no cost.', "I's and J's moves; any faction's card that moves units", '', 'I', 'a unit moves', 'take,remove',
 'stats for the keyword', 'a free second attack after a move', 'three units move and attack twice where he expects one', 'a unit, a second time', 'each: action 3 ; budget: 0.5',
 '[{"when": "moves", "do": "reattack", "to": "me"}, {"when": "moves", "do": "free", "to": "me"}]'),
# I. Soul Grimwar -> Blistering Skorn (duelyst), Soulbound Sagami -> Doomsday (faeria): units that grow from damage. Shields. Holds and
# removes: every hit that fails makes it bigger. Early: a 2|3 hit for 1 becomes 3|3; late: H's and I's own hits grow it;
# best answer: kill it in one hit.
('Toughen', 'attack_gain friendly_fire', "When I'm hit and survive, I gain +1 stat.", "the enemy's hits; H's and I's hits on their own units", '', 'I', 'a unit is hit and survives', 'hold,remove',
 'stats for the keyword', '+1 stat each time it survives a hit', 'three front units grow from every hit', 'his hits that do not kill', 'each: stat 1 ; budget: 0.5',
 '[' + S1 % ('hit', 'def', 1) + ']'),
# J. Ardal aep Dahy -> Baccala (gwent), Defiant Dance -> Gorlith (runeterra): hits that send units away. The hand. Removes and takes:
# whatever it hits and leaves alive goes back, he pays for it again. Early: a 1|1 hits a cost-3 2|4 and sends it back;
# late: a big unit is sent back, his lane loses its income; best answer: units it kills, which go to the discard pile.
('Rebound', 'bounce_enemy swap', "When I hit an enemy and it survives, it goes back to its owner's hand.", "J's attackers; partners' small hits", '', 'J', 'a unit is hit and survives', 'remove,take',
 'stats for the keyword', 'the enemy unit sent back to hand', 'three attackers send three units back', 'the supply he paid for it', 'each: return 3 ; budget: 1.5',
 '[{"when": "struck", "do": "back", "to": "target"}]'),
# J. Sandswirl Reader -> Grimes (duelyst), Yennefer's Invocation -> Arcane Tome (gwent): sending back where it stands. The base, the
# facing enemy. Holds and removes: taking a lane sends back the unit facing each of mine. Early: round 2, one unit sent
# back; late: three units clear the facing cells; best answer: units that don't face mine.
('Ebb', 'bounce_enemy positional', "When my lane's base becomes yours, the enemy facing me goes back to its owner's hand.", "J's and E's units that take bases", '', 'J', 'a base changes owner', 'hold,remove',
 'stats for the keyword', 'the facing enemy sent back when the lane turns', 'three units clear the three facing cells', 'the units he must place again', 'each: return 3 ; budget: 0.5',
 '[{"when": "base_mine", "do": "back", "to": "facing"}]'),
# J. Crystal Wisp -> Blistering Skorn (duelyst), Rakoan Reveller -> Thunder Eel (faeria): a unit's death pays the lane. Lane supply.
# Takes and holds: a killed unit leaves supply to place another. Early: 2 supply in round 2 is a whole unit; late: lanes
# are full, it matters less; best answer: send it back to hand instead.
('Refund', 'base_resource_gain damage', 'When I die, my lane gains 2 supply, up to 12.', "the enemy's kills; J's units", '', 'J', 'a unit dies', 'take,hold',
 'stats for the keyword', '2 supply when it dies', 'three deaths give 6 supply', 'the tempo of his kill', 'each: supply 2 ; budget: 1',
 '[{"when": "dies", "do": "supply", "n": 2, "to": "owner"}]'),
# K. Xenkai Cannoneer -> DECEPTIB0T (duelyst), War Chariot -> Redanian Secret Service (gwent): units that act as they arrive. Supply,
# placing and attacking. Takes and removes: placed and attacking in one round costs only the placing. Early: round 1, a
# cost-2 placed attacks for free; late: a cost-6 attacks for free; best answer: nothing in its reach.
('Haste', 'haste summon', "In the round I'm placed, my attack costs nothing.", "K's units; partners' cards that place units", '', 'K', 'a unit is placed', 'take,remove',
 'stats for the keyword', 'a free attack when placed', 'three free attacks', 'a unit, before he can answer', 'each: action 3 ; times: 1 (once, when placed) ; budget: 1.5',
 '[{"when": "placed", "do": "free", "to": "me"}]'),
# K. Aymara Healer -> Circle of Desiccation (duelyst), Earthfire Shaker -> Flying Piranha (faeria): a kill that sets off another. My kills.
# Removes and holds: each kill readies another attack (paid again). Early: one more attack; late: a big unit clears a front
# row; best answer: units it can't kill.
('Rampage', 'damage destroy', 'When I kill an enemy, I can attack again this round, at no cost.', "K's and G's attackers; partners' hits that weaken", '', 'K', 'my unit kills', 'remove,hold',
 'stats for the keyword', 'a free attack after a kill', 'three units chain kills', 'a second unit in one round', 'each: action 3 ; budget: 1',
 '[{"when": "kills", "do": "reattack", "to": "me"}, {"when": "kills", "do": "free", "to": "me"}]'),
# K. Monstrous Hydra -> Spirit Spice (faeria), Bloody Baron -> Siege Ladder (gwent): units that act again at once. The base. Takes and
# holds: losing the base readies the unit to take it back. Early: the base turns, the unit moves and attacks again; late:
# with supply it takes it back at once; best answer: take the base at round end.
('Counter', 'haste movement', "When my lane's base becomes the enemy's, the enemy facing me takes damage equal to my strength.", "K's units; the enemy's attacks", '', 'K', 'a base changes owner', 'take,hold',
 'stats for the keyword', 'a hit on the facing enemy when the base is lost', 'three units hit back at once when the lane falls', 'the base he just took', 'each: damage 3 ; budget: 0.5',
 '[{"when": "base_lost", "do": "damage", "n": "str", "to": "facing"}]'),
# L. Halo Bulwark -> Sol Pontiff (duelyst), Ulani -> Verduran Emissary (faeria): units a spell protects grow. A spell of mine on my unit.
# Holds and removes: each spell aimed at it gives +2 for good. Early: a spell of 1 on it gives +2 more; late: L's spells
# grow it twice a round; best answer: kill it before the spells. Lands on the unit itself.
('Ward', 'shield stat_gain', 'When one of your spells targets me, I gain +2 stat.', "L's spells on its units; partners' spells (F, D)", '', 'L', 'a spell of mine targets my unit', 'hold,remove',
 'stats for the keyword', '+2 stat for each spell aimed at it', 'three units grow with every spell of mine', 'the time to kill it', 'each: stat 2 ; budget: 0.5',
 '[{"when": "spell_target", "do": "stat", "stat": "def", "n": 2, "to": "me"}]'),
# L. Sunriser -> Dawn's Eye (duelyst), The Sentient -> Olde Magic (monster_train): a unit that mends those around it. Round end, adjacent
# cells. Holds and takes: the line around it starts each round mended. Early: heals 1 on one ally; late: heals a whole front
# row; best answer: kill it, in the back row (Ranged only).
('Tend', 'positional regeneration', 'At round end, each ally adjacent to me heals 1.', "L's units around it; any faction's units", '', 'L', 'round end', 'hold,take',
 'stats for the keyword', '1 heal on each adjacent ally every round end', 'three heal a whole camp each round', 'the damage he put on the line', 'each: stat 2 ; budget: 1',
 '[{"when": "round_end", "do": "heal", "n": 1, "to": "adjacent"}]'),
# L. Steel Enhancer -> Penumbra (monster_train), Cithria -> Xolaani (runeterra): damage beyond a kill goes on. The unit behind the one I
# kill, the back row. Removes and takes: a big hit kills the front unit and hurts the one behind. Early: a 4-strength hit on
# a 1|2 puts 2 on the unit behind; late: clears a column; best answer: no unit behind.
('Overflow', 'defence_gain excess_damage', 'When I kill an enemy, the unit behind it takes the rest of my hit.', "L's strong units; partners' big hits", '', 'L', 'my unit kills', 'remove,take',
 'stats for the keyword', 'the rest of the hit on the unit behind', 'three big hits reach the back row', 'a back-row unit', 'each: damage 2 ; budget: 0.5',
 '[{"when": "kills", "do": "damage", "n": "excess", "to": "behind_target"}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
FIRE = [["firebolt", 3]]
BLEED = {"when": "placed", "do": "damage", "n": 1, "to": "me"}      # Bloodletting's self-hit, H's keyword
TOUGH = [{"tough": 1}, BLEED]
FILL = [["firebolt", 3], ["focus", 3]]
DEATHS = [["marigold", 3], ["carrion", 3]]
TEST = {
    'Bulwark': {'also': [{'guard': 1}] + TOUGH, 'add': FIRE}, 'Toughen': {'also': TOUGH, 'add': FIRE}, 'Mend': {'also': TOUGH, 'add': FIRE},
    'Tend': {'also': TOUGH, 'add': FIRE}, 'Butcher': {'also': TOUGH, 'add': FIRE}, 'Scorch': {'also': [{"tough": 1}]},
    'Guard': {'costs': [4, 5, 6], 'place': 'front'}, 'Hungry': {'add': DEATHS},
    'Last Word': {'add': [["marigold", 3]] + FILL}, 'Glutton': {'add': DEATHS},
    'Remnant': {'add': [["marigold", 3]]}, 'Echo': {'add': [["marigold", 3]]}, 'Recall': {'add': [["recall", 3]] + FILL},
    'Studied': {'add': [["study", 3]] + FILL}, 'Ward': {'add': [["focus", 3], ["old_ward", 3]]},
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
