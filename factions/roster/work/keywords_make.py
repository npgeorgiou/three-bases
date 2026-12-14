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
    # Arcanists. Real pairs: Ragh Nar Roog -> Runemage, Omniscience -> Pen Nib (a played spell sets off a stronger effect). Moment: a spell of mine targets my unit. Stands on: spells and strikes. Jobs: hold (a buff on the caster also clears its facing cell), remove (each spell aimed at it is a strike). Kaptain's ideas: "units that do something when they are the target of spells" and "spells cast on own units that set off the THEN part". A draw at this moment was cut: drawing 1 or 2 lost in every test, hands are full.
    ('Channel', 'free_play spell_power', "When one of your spells targets me, I strike the enemy facing me.", 'A: cheap spells aimed at its casters; partners Collision, Growers: spells that buff or move a unit', '', 'A', 'a spell of mine targets my unit', 'hold,remove',
     'a spell aimed at my own unit, and the stats the card gives up', 'a free strike for each spell aimed at me', 'three casters each strike when a buff lands on them: one more strike a round', 'the unit facing the caster',
     'each: damage 3 ; budget: 1', '[{"when": "spell_target", "do": "damage", "n": "str", "to": "facing"}]'),
    # Arcanists. Real pairs: Ragh Nar Roog -> Runemage, Mageseeker Conservator -> Albus Ferros (spells make the caster stronger). Moment: a spell is cast. Stands on: spells and the lane. Jobs: take (casters grow into dot holders), remove (a grown caster kills the facing unit). From the old Attunement, kept for good: a gain for this round only is worth nothing here.
    ('Attunement', 'generate_cards spell_power', "When you cast a spell in my lane, I gain +2 stat.", 'A: every spell; partners Reedstalkers and Devourers cast spells too', '', 'A', 'a spell is cast', 'take,remove',
     'the stats the card gives up', '+2 stat for each spell cast in its lane', 'three casters in one lane each grow with every spell there: one spell a round makes them +6 each by round 5', 'its dots: a caster that keeps growing outlasts the unit facing it',
     'each: stat 2 ; times: 1 (its lane sees about one spell of mine a round while it lives) ; budget: 0.5', '[{"when": "cast", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
    # Arcanists. Real pairs: Gemshell Tortoise -> Gagana, Alcuin Fugitive -> Duskweaver (cards that make cards). Moment: a base changes owner. Stands on: bases and the hand. Jobs: take (a lane taken pays a card), hold (a second body behind the front). From the old Twins, moved to a moment only this game has.
    ('Twin', 'copy generate_cards', "When my lane's base becomes yours, a copy of my card with no keywords is put in the cell behind me.", 'A: casters that clear the facing cell; partners Collision (pushes) and Growers take bases too', '', 'A', 'a base changes owner', 'take,hold',
     'the stats the card gives up', 'a second body, my own unit without the keyword, behind me each time my lane is taken', 'three in one lane fill the cells behind them when it is taken, if those are free', 'the lane: a second unit stands ready behind the dot he must clear',
     'each: unit 2 ; budget: 1', '[{"when": "base_mine", "do": "copy_behind", "to": "me"}]'),
    # Menders. Real pairs: Trinity Oath -> Lightchaser, Redoubled Valor -> Retired Reckoner (heals feed units). Moment: round end. Stands on: cells around the unit and round end. Jobs: hold (the units around it are near whole each round), take (healed units attack again). From the old Back-line healers, widened to the cells around it: the cell in front alone was rarely damaged at round end (real games).
    ('Mend', 'heal permanent_growth', "At round end, each ally adjacent to me heals 2 damage.", 'B: healers in rows 2-3; partners Bastion and Legion put tough units in front', '', 'B', 'round end', 'hold,take',
     'the stats the card gives up', 'up to 2 lost defence back for each ally around it, each round end', 'three healers in a lane keep its units near whole; only a kill in one round removes them', 'every hit that did not kill: it is undone at round end',
     'each: stat 2 ; budget: 1', '[{"when": "round_end", "do": "heal", "n": 2, "to": "adjacent"}]'),
    # Menders. Real pairs: Sarlac the Eternal -> Catalyst Quillbeast, Annoying Gnat -> Kaios (a unit that survives pays out small damage). Moment: a unit is hit and survives. Stands on: strikes and defence. Jobs: hold (attacking it costs the attacker), remove (the attacker is worn down). The plan's answer: attacking its front costs the attacker its own front.
    ('Thorns', 'cheat_death ping', "When I'm hit and survive, the unit that hit me takes 2 damage.", 'B: tough and healed units; partners Bastion (Guard) and Reedstalkers', '', 'B', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', '2 damage to the attacker each hit I survive', 'three front units hit twice a round deal 12 damage back', 'defence on his attackers, so the next hit on them kills',
     'each: damage 2 ; budget: 0.5', '[{"when": "hit", "do": "damage", "n": 2, "to": "target"}]'),
    # Menders. Real pairs: Trinity Oath -> Lightchaser, Redoubled Valor -> Retired Reckoner (a heal grows the unit). Moment: a unit is healed. Stands on: defence lost and restored. Jobs: take (healed units outgrow the facing enemy), remove (they hit harder).
    ('Bloom', 'heal permanent_growth', "When I'm healed, I gain +1 stat.", 'B: Mend and healing spells; partners Bastion (Regrow) and Frostborn heal too', '', 'B', 'a unit is healed', 'take,remove',
     'the stats the card gives up', '+1 stat each time I am healed', 'with Mend behind it, a front unit hit each round grows each round end: +3 by round 5', 'his chip damage: every hit that did not kill makes it bigger',
     'each: stat 1 ; times: 1 (Menders heal their hit units at most round ends) ; budget: 0.5', '[{"when": "healed", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
    # Legion. Real pairs: Lady Locke -> Radiant Standard, Leticia Charbonneau -> Redanian Secret Service (new units feed the leader). Moment: a unit is placed. Stands on: the 3x3 camp and units placed. Jobs: take (the crowd's anchor grows into a dot holder), remove (it hits harder). From the old Muster.
    ('Muster', 'buff summon', "When an ally is placed in my lane, I gain +1 stat.", 'C: tokens and cheap units; partners Rotborn and Devourers put units into play', '', 'C', 'a unit is placed', 'take,remove',
     'the stats the card gives up', '+1 stat for each ally placed in its lane', 'three in one lane, then four cheap units: each grows by 4', 'tempo: each small unit he kills is replaced and makes the big one bigger',
     'each: stat 1 ; times: 2 (allies are placed in its lane about twice while it lives) ; budget: 0.5', '[{"when": "ally_placed", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
    # Legion. Real pairs: Deepfire Devourer -> Grimes, Voice of Hunger -> Rakoan Shield Mates (crowds of small units pay off big ones). Moment: a base changes owner. Stands on: bases. Jobs: take (the crowd that took the lane is rewarded), hold (bigger units keep it). From the old Rally, kept for good.
    ('Rally', 'attack_gain summon', "When my lane's base becomes yours, I gain +3 stat.", 'C: tokens fill the front cells; partners Bastion and Ascendants hold dots', '', 'C', 'a base changes owner', 'take,hold',
     'the stats the card gives up', '+3 stat each time my lane is taken', 'three in a lane taken twice: +6 each', 'the lane: retaking it means beating bigger units each time',
     'each: stat 3 ; budget: 0.5', '[{"when": "base_mine", "do": "stat", "stat": "def", "n": 3, "to": "me"}]'),
    # Legion. Real pairs: Spirit Harvester -> Jaxi, Derelict Tower -> Annoying Gnat (units that die feed small damage). Moment: a unit dies. Stands on: deaths in the lane. Jobs: hold (killing tokens costs him), remove (the damage finishes hit units).
    ('Volley', 'ping summon', "When an ally in my lane dies, the enemy facing me takes 2 damage.", 'C: tokens that die; partners Rotborn and Devourers give units up', '', 'C', 'a unit dies', 'hold,remove',
     'the stats the card gives up', '2 damage for each ally that dies in its lane', 'three in one lane: each token he kills deals 6', 'defence on his front units, which his whole-lane damage pays for',
     'each: damage 2 ; budget: 0.5', '[{"when": "ally_dies", "do": "damage", "n": 2, "to": "facing"}]'),
    # Bastion. Real pairs: Golden Justicar -> Steadfast Formation, Unlikely Hero -> Shamanic Dance (units that draw attacks grow). Moment: a unit is hit and survives. Stands on: reach and the front row. Jobs: hold (attacks go to the toughest unit), remove (with Brace, every attack on it costs a unit).
    ('Guard', 'stat_gain taunt', "Enemies that can reach me must attack me.", 'D: tough units behind walls; partners Thieves and Growers need their units kept alive', 'NEW RULE: an attack must pick a unit with Guard when the attacker can reach one; how: the attack list leaves out every other target in that lane', 'D', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', 'my other units in reach are not attacked', 'three Guards in two lanes: his melee units must spend their attacks on the toughest units', 'the choice of target: his attacks go where they do least',
     'each: stat 2 ; budget: 0.5', '[{"guard": 1}]'),
    # Bastion. Real pairs: Excelsious -> Dawn's Eye, Ornate Censer -> Prism Pendant (defence that comes back). Moment: round end. Stands on: round end and defence. Jobs: take (walls stand in the front cells), hold (lost defence comes back). From the old Unbroken.
    ('Regrow', 'defence_gain regeneration', "At round end, I heal 2 damage.", 'D: walls and tough units; partners Menders and Ascendants', '', 'D', 'round end', 'take,hold',
     'the stats the card gives up', 'up to 2 lost defence back at each round end', 'three walls lose only what is over 2 each round', 'every hit that did not kill',
     'each: stat 2 ; times: 1 (it has damage to heal at about every second round end) ; budget: 0.625', '[{"when": "round_end", "do": "heal", "n": 2, "to": "me"}]'),
    # Bastion and Growers. Real pairs: Lightchaser -> Divine Bond, Gabrian Commander -> Gabrian Enchantment (defence turned into damage). Moment: a unit attacks or strikes. Stands on: strikes and defence. Jobs: take (a wall can clear the facing cell), remove (tough units kill). From the old Brace.
    ('Brace', 'defence_gain strikes_with_defence', "My strikes use my defence instead of my strength.", 'D and L: tough units; partners Menders (heals) and Ascendants (growth) raise defence', 'NEW RULE: a strike of this unit deals its defence left (summary/06) in place of its strength', 'DL', 'a unit attacks or strikes', 'take,remove',
     'the stats the card gives up', 'a tough unit hits as hard as it is tough', 'three in two lanes: walls of defence 5 kill most cheap units', 'his units facing a wall: it hits back as hard as it stands',
     'each: damage 2 ; budget: 1', '[{"brace": 1}]'),
    # Ascendants. Real pairs: Safeguard -> Unlikely Hero, Watchman -> Immortals (protected units grow). Moment: round end. Stands on: rows and round end. Jobs: hold (grown units step forward and hold), take (late, the biggest units take the front). From the old Nurture.
    ('Nurture', 'damage_reduction permanent_growth', "At round end, if I'm not in your front row, I gain +2 stat.", 'E: back-row units; partners Bastion and Legion hold the front while they grow', '', 'E', 'round end', 'hold,take',
     'a back-row cell, and the stats the card gives up', '+2 stat each round end in rows 2-3', 'three in the back row are +6 each by round 5, then move forward', 'time: each round he leaves them alone they grow',
     'each: stat 2 ; times: 1 (it stands in rows 2-3 at about half the round ends) ; budget: 0.5', '[{"when": "round_end", "if": "back", "do": "stat", "stat": "def", "n": 2, "to": "me"}]'),
    # Ascendants. Real pairs: Watchman -> Immortals, Safeguard -> Unlikely Hero (protected units grow). Moment: a base changes owner. Stands on: bases. Jobs: take (its units grow to take the lane back), remove (bigger units kill). It answers the plan's weak point: the enemy takes two bases early, before the growth pays. A reach keyword (the old Far Reach) was cut: the enemy's back rows were seldom filled at the same depth, so it went off about once a game.
    ('Rise', 'damage_reduction stat_gain', "When my lane's base becomes the enemy's, I gain +3 stat.", 'E: units in lanes taken early; partners Legion and Bastion fight for the same lanes', '', 'E', 'a base changes owner', 'take,remove',
     'the stats the card gives up', '+3 stat each time the lane is lost', 'three in a lane lost twice: +6 each, enough to take it back', 'the lane: each time he takes it, it is harder to keep',
     'each: stat 3 ; budget: 0.5', '[{"when": "base_lost", "do": "stat", "stat": "def", "n": 3, "to": "me"}]'),
    # Ascendants. Real pairs: Penumbra -> Waxen Spike, Xerxa'Reth -> Lux (a kill makes the unit grow). Moment: my unit kills. Stands on: strikes and kills. Jobs: hold (a killer that grows keeps its cell), remove (it kills again). From the old Veteran (its kill half).
    ('Veteran', 'excess_damage stat_gain', "When I kill an enemy, I gain +3 stat.", 'E: grown units; partners Legion and Rotborn strike', '', 'E', 'my unit kills', 'hold,remove',
     'the stats the card gives up', '+3 stat for each kill', 'three that kill once a round each: +9 each by round 5', 'units: each one lost makes the next fight harder',
     'each: stat 3 ; budget: 0.5', '[{"when": "kills", "do": "stat", "stat": "def", "n": 3, "to": "me"}]'),
    # Collision. Real pairs: Draining Wave -> Chaos Elemental, Boulder Thrower -> Flash Wind (damage and pushes). Moment: a unit attacks or strikes. Stands on: rows and cells. Jobs: take (the pushed unit leaves the front cell and its dot), remove (a blocked push hurts). From the old Shove.
    ('Shove', 'damage forced_movement', "When I hit an enemy and it survives, it is pushed one row back; if it can't move, it takes damage equal to my strength.", 'F: every attacker; partners Arcanists and Thieves fill the cells behind', 'NEW RULE: a push moves an enemy one row back in its own camp; the cell must be free and inside the camp', 'F', 'a unit attacks or strikes', 'take,remove',
     'the stats the card gives up', 'the hit enemy leaves its cell, or takes my strength again', 'three pushers in a lane empty his front row in one round', 'his dots: a pushed unit no longer stands in the front cell',
     'each: damage 2 ; budget: 0.5', '[{"when": "struck", "do": "push", "n": "str", "to": "target"}]'),
    # Collision. Real pairs: Mortar-maw -> Teleport, Boulder Thrower -> Desert Twister (moved units strike at once). Moment: a base changes owner. Stands on: bases and supply for attacks. Jobs: hold (a lost lane does not stay lost), remove (the free attack hits the unit that took it).
    ('Counter', 'attack_now movement', "When my lane's base becomes the enemy's, my next attack costs nothing this round.", 'F: units that push; partners Frostborn and Growers hold the lane', '', 'F', 'a base changes owner', 'hold,remove',
     'the stats the card gives up', 'a free attack when the lane is lost', 'three in one lane: losing it gives three free attacks to take it back', 'the base he just took',
     'each: action 3 ; budget: 1', '[{"when": "base_lost", "do": "free", "to": "me"}]'),
    # Collision. Real pairs: Baccala -> Imperial Marine, Mystic Beast -> Wind Gate (units placed by where they stand move enemies). Moment: a unit is placed. Stands on: rows and the facing cell. Jobs: take (the facing front cell is emptied as it arrives), hold (the placed unit faces an empty cell). The old Rams; a move keyword was cut: units seldom move in real games, so it rarely went off.
    ('Ram', 'forced_movement positional', "When I'm placed, the enemy facing me is pushed one row back; if it can't move, it takes damage equal to my strength.", 'F: units placed into the front; partners Thieves and Growers fill the cells behind his front', 'NEW RULE: a push moves an enemy one row back in its own camp; the cell must be free and inside the camp', 'F', 'a unit is placed', 'take,hold',
     'the stats the card gives up', 'the facing enemy leaves its front cell, or takes my strength', 'three placed in a lane push his front row back in one round', 'his dot in the facing column',
     'each: damage 2 ; budget: 2', '[{"when": "placed", "do": "push", "n": "str", "to": "facing"}]'),
    # Thieves. Real pairs: Keira Metz -> Vigo's Muzzle, Agatha Harkness -> Baron Zemo (playing the enemy's cards). Moment: my unit kills. Stands on: the hand. Jobs: hold (his card fills my hand), remove (a kill pays a card). From the old Theft.
    ('Pickpocket', 'free_play steal', "When I kill an enemy, a copy of its card with no keywords goes to your hand.", 'G: units that kill; partners Reedstalkers and Devourers kill', '', 'G', 'my unit kills', 'hold,remove',
     'the stats the card gives up', 'a copy of each unit I kill', 'three that kill once a round: three of his units in my hand', 'the unit, and it now fights for me',
     'each: draw 1 ; budget: 0.5', '[{"when": "kills", "do": "copy", "to": "target"}]'),
    # Thieves. Real pairs: Fulmar -> Tears of Siren, Agatha Harkness -> Electro (cards played for free). Moment: a base changes owner. Stands on: bases and carry-over. Jobs: take (supply to place the next unit), hold (it pays for the cards that keep the lane). From the old Fence and Tribute: supply as loot.
    ('Loot', 'free_play summon', "When my lane's base becomes yours, you gain 2 carry-over, up to 5.", 'G: units that take a lane from inside; partners Collision and Growers take lanes too', '', 'G', 'a base changes owner', 'take,hold',
     'the stats the card gives up', '2 carry-over each time my lane is taken', 'three in a lane taken twice: carry-over full for the next round', 'the lane, and the supply it would cost me to take it back',
     'each: carry 2 ; budget: 2', '[{"when": "base_mine", "do": "carry", "n": 2, "to": "owner"}]'),
    # Thieves. Real pairs: Golyat -> Glustyworp, Luna Snow -> Soul Shot (units in his camp, then deaths). Moment: a unit dies. Stands on: the enemy's hand and the facing cell. Jobs: take (the facing cell is empty after it dies), remove (his unit leaves the board).
    ('Sabotage', 'board_clog destroy', "When I die, the enemy facing me goes back to its owner's hand.", 'G: cheap units in the front; partners Devourers and Reedstalkers', '', 'G', 'a unit dies', 'take,remove',
     'the stats the card gives up', 'the facing unit leaves the board when I die', 'three in a lane: each one he kills sends a unit back', 'the supply he paid for the unit, paid again',
     'each: return 3 ; budget: 1', '[{"when": "dies", "do": "back", "to": "facing"}]'),
    # Rotborn. Real pairs: Circle of Desiccation -> Grimes, Doomsday -> Rakoan Shield Mates (deaths put units into play). Moment: a unit dies. Stands on: dots and cells. Jobs: hold (the dot is not lost), take (a cell stays filled). From the old Remains.
    ('Remains', 'destroy summon', "When I die, a 1|1 with no keywords is put in each of my cells.", 'H and G: units that die; partners Devourers and Frostborn', '', 'H', 'a unit dies', 'hold,take',
     'the stats the card gives up', 'a 1|1 in each cell I covered', 'three dying fronts leave three 1|1s on the dots', 'the kill: the dot stays filled',
     'each: unit 2 ; times: 1 (its units stand in the front row, where most deaths happen) ; budget: 2', '[{"when": "dies", "do": "token", "each": 1, "to": "me"}]'),
    # Rotborn. Real pairs: Crossbones -> Mana Deathgrip, Doomsday -> Rakoan Reveller (kills give resources). Moment: my unit kills. Stands on: supply per lane. Jobs: remove (kills), take (more supply for the lane it attacks).
    ('Tithe', 'destroy resource_gain', "When I kill an enemy, my lane gains 1 supply, up to 12.", 'H: units that kill; partners Frostborn and Menders', '', 'H', 'my unit kills', 'take,remove',
     'the stats the card gives up', '1 supply for each kill', 'three killers: about one supply a round in their lane', 'the unit, and the lane spends ahead of him',
     'each: supply 1 ; budget: 0.5', '[{"when": "kills", "do": "supply", "n": 1, "to": "owner"}]'),
    # Rotborn. Real pairs: Soul Grimwar -> Obliterate, Bone Collector -> Death Walker (deaths grow a unit). Moment: round end. Stands on: deaths in the lane and round end. Jobs: hold (it grows from what died), remove (it hits harder).
    ('Fester', 'permanent_growth sacrifice', "At round end, I gain +1 stat for each ally of mine that died in my lane this round.", 'H: units that die and leave Remains; partners Devourers and Ascendants', '', 'H', 'round end', 'hold,remove',
     'the stats the card gives up', '+1 stat for each ally that died in its lane', 'three in a lane where two die each round: +2 each round', 'the trade: every unit he kills makes the rest bigger',
     'each: stat 1 ; times: 4 (in a deck that gives units up, allies die in its lane most rounds) ; budget: 2', '[{"when": "round_end", "do": "stat", "stat": "def", "n": "deaths", "to": "me"}]'),
    # Reedstalkers. Real pairs: Sunriser -> Lionize, Corpse Explosion -> Glass Knife (attacks that hit many). Moment: a unit attacks or strikes. Stands on: reach. Jobs: take (the facing front is worn down), remove (small damage on all he has there).
    ('Splash', 'aoe_damage multi_attack', "When I attack, each enemy I can reach takes 1 damage.", 'I and J: attackers; partners Collision and Thieves bring units into reach', '', 'I', 'a unit attacks or strikes', 'take,remove',
     'the stats the card gives up', '1 damage on every enemy in reach with each attack', 'three attackers in the middle cell: 3 damage on each of his front units a round', 'defence on many units, so one more hit kills them together',
     'each: damage 2 ; budget: 1', '[{"when": "attacks", "do": "damage", "n": 1, "to": "reach"}]'),
    # Reedstalkers. Real pairs: Kambi -> Sunset Wanderers, Arena Bookie -> Stress Testing (discard and draw). Moment: a unit dies. Stands on: the hand and the discard pile. Jobs: take (it finds the damage card), hold (a dead unit still pays).
    ('Sift', 'discard draw', "When I die, draw 1, then discard your cheapest card.", 'I: cheap units in the front; partners Arcanists and Menders', '', 'I', 'a unit dies', 'take,hold',
     'the stats the card gives up', 'a better card in hand when I die', 'three dying units swap three weak cards for new ones', 'the gain of the kill: it costs him a card of mine',
     'each: draw 0.5 ; budget: 0.5', '[{"when": "dies", "do": "draw", "n": 1, "to": "owner"}, {"when": "dies", "do": "discard", "to": "owner"}]'),
    # Reedstalkers. Real pairs: Flaming Stampede -> Gnasher, Groundshaker -> Earthfire Shaker (damage on many, then more damage). Moment: a base changes owner. Stands on: bases and reach. Jobs: hold (taking its lane costs him), remove (the units that took it are hurt).
    ('Backlash', 'aoe_damage damage', "When my lane's base becomes the enemy's, each enemy I can reach takes 1 damage.", 'I: units in the front row; partners Thieves and Devourers', '', 'I', 'a base changes owner', 'hold,remove',
     'the stats the card gives up', '1 damage on every enemy in reach when the lane is lost', 'three in a lane: losing it deals 3 to each unit in reach', 'defence on the units that just took the lane',
     'each: damage 2 ; budget: 0.5', '[{"when": "base_lost", "do": "damage", "n": 1, "to": "reach"}]'),
    # Frostborn. Real pairs: Salamandra Hideout -> Salamandra Lackey, Agatha Harkness -> Electro (resources make cards played). Moment: carry-over is gained. Stands on: carry-over. Jobs: hold (saving supply for big units makes the units on the board bigger), take (they grow into dot holders). From the old Interest.
    ('Interest', 'free_play resource_gain', "When your carry-over gains supply, I gain +1 stat.", 'J: lanes that save supply for big units; partners Ascendants and Rotborn', '', 'J', 'carry-over is gained', 'hold,take',
     'the stats the card gives up, and supply left unspent', '+1 stat each time carry-over gains', 'three units grow +1 at most round ends', 'time: saving for big units no longer leaves the board weak',
     'each: stat 1 ; budget: 0.5', '[{"when": "carry", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
    # Frostborn. Real pairs: Earthfire Shaker -> Yakkapult, Yennefer of Vengerberg -> Dire Bear (damage on many kills). Moment: a unit is placed. Stands on: reach and strikes. Jobs: take (a big unit clears the cells it arrives facing), remove (the storm of the plan's answer).
    ('Storm', 'aoe_damage cant_attack', "When I'm placed, I strike each enemy I can reach.", 'J: big units; partners Legion and Collision', '', 'J', 'a unit is placed', 'take,remove',
     'the stats the card gives up', 'a strike on every enemy in reach when placed', 'three big units placed late clear the facing cells of three lanes', 'his small units rushing the lane',
     'each: damage 4 ; budget: 2', '[{"when": "placed", "do": "damage", "n": "str", "to": "reach"}]'),
    # Frostborn. Real pairs: Bonereaper -> Stygian Observer, Flash Salmon -> Dream Keeper (drawing makes cards stronger). Moment: a card is drawn. Stands on: draws. Jobs: hold (units grow while it digs for the big cards), remove (they hit harder).
    ('Ponder', 'cant_attack in_hand_buff', "When one of your cards makes you draw, I gain +3 stat.", 'J: cards that draw; partners Arcanists and Menders draw', '', 'J', 'a card is drawn', 'hold,remove',
     'the stats the card gives up', '+3 stat for each draw a card of mine makes', 'three units grow +3 with each draw spell', 'time: digging for its big cards no longer leaves the board weak',
     'each: stat 3 ; budget: 0.5', '[{"when": "drawn", "do": "stat", "stat": "def", "n": 3, "to": "me"}]'),
    # Devourers. Real pairs: Darkfire Sacrifice -> Azure Horn Shaman, Shaytan Assassin -> Verduran Emissary (giving up units grows another). Moment: a base changes owner. Stands on: rows (the ally behind) and bases. Jobs: take (the eater becomes the biggest unit as the lane is won), remove (it kills). A unit used up scales with what it used. Eating at every round end lost in every test: the eaten units were the lane's supply.
    ('Devour', 'sacrifice stat_gain', "When my lane's base becomes yours, the ally behind me dies and I gain its strength and defence.", 'K: cheap units placed behind; partners Legion and Rotborn put units into play', '', 'K', 'a base changes owner', 'take,remove',
     'the ally behind it when the lane is taken, and the stats the card gives up', 'the strength and defence of the ally eaten', 'three eaters in a lane taken twice eat six cheap units and hold it with three huge ones', 'his front: it faces the biggest unit on the board',
     'each: stat 4 ; budget: 1', '[{"when": "base_mine", "do": "eat", "both": 1, "to": "behind"}]'),
    # Devourers. Real pairs: Plasma Storm -> Azure Horn Shaman, Doomsday -> Earthfire Shaker (deaths grow a unit). Moment: a unit dies. Stands on: deaths in the lane. Jobs: hold (the units left grow), remove (they hit harder).
    ('Feast', 'board_wipe stat_gain', "When an ally in my lane dies, I gain +2 stat.", 'K: units given up; partners Legion and Rotborn', '', 'K', 'a unit dies', 'hold,remove',
     'the stats the card gives up', '+2 stat for each ally that dies in its lane', 'three in a lane where two die a round: +4 each a round', 'the trade: each unit he kills makes the rest bigger',
     'each: stat 2 ; budget: 0.5', '[{"when": "ally_dies", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
    # Devourers. Real pairs: Excelsious -> Life Coil, Gabrian Noble -> Illusion of Grandeur (units beside each other grow). Moment: a unit is placed. Stands on: the row. Jobs: take (placed into a full row, it arrives big), hold (it holds the dot).
    ('Throng', 'positional stat_multiply', "When I'm placed, I gain +2 stat for each ally beside me in my row.", 'K: cheap units in one row; partners Legion and Thieves', '', 'K', 'a unit is placed', 'take,hold',
     'the stats the card gives up', '+2 stat for each ally beside it', 'three placed into rows of three: +4 each', 'his facing unit: it meets a bigger one',
     'each: stat 2 ; budget: 0.5', '[{"when": "placed", "do": "stat", "stat": "def", "n": "beside", "x": 2, "to": "me"}]'),
    # Growers. Real pairs: Lady Locke -> Golden Justicar, Unlikely Hero -> Shamanic Dance (units that draw attacks grow). Moment: a unit is hit and survives. Stands on: defence and strikes. Jobs: hold (it outlasts the attacks), remove (it hits back harder).
    ('Swell', 'attack_gain taunt', "When I'm hit and survive, I gain +2 stat.", 'L: big rooted units; partners Bastion (Guard) and Ascendants', '', 'L', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', '+2 stat for each hit I survive', 'three big units hit twice a round: +4 each a round', 'every attack that did not kill makes it bigger',
     'each: stat 2 ; budget: 0.5', '[{"when": "hit", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
    # Growers. Real pairs: Phantasm -> Blood Baronette, Spirit of Rebirth -> Illusion of Grandeur (cards made stronger before they are played). Moment: round end. Stands on: the hand and round end. Jobs: take (a card held arrives big), hold (the big unit holds the dot).
    ('Ripen', 'in_hand_buff stat_multiply', "At round end, if I'm in your hand, I gain +1 stat.", 'L: big cards kept in hand; partners Frostborn (saving supply) and Thieves', 'NEW RULE: a card in hand keeps what it gained when it is placed', 'L', 'round end', 'take,hold',
     'the stats the card gives up, and the time it waits in hand', '+1 stat for each round end it waits in hand', 'three big cards held three rounds: +3 each when placed', 'tempo: the later it comes, the bigger it is',
     'each: stat 1 ; times: 2 (a card waits in hand about two rounds) ; budget: 0.75', '[{"when": "hand_round_end", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
TEST = {
    'Channel': {"add": [["firebolt", 3], ["focus", 3], ["old_ward", 3]]},
    'Attunement': {"add": [["study", 3], ["firebolt", 3], ["focus", 3], ["old_ward", 3]]},
    'Twin': {"add": [["firebolt", 3], ["focus", 3], ["old_ward", 3]]},
    'Pickpocket': {"add": [["firebolt", 3], ["focus", 3]]},
    'Mend': {"also": [{"tough": 1}]},
    'Thorns': {"also": [{"tough": 1}]},
    'Bloom': {"add": [["youth", 3]], "also": [{"tough": 1}, {"when": "round_end", "do": "heal", "n": 1, "to": "me"}]},
    'Guard': {"costs": [5, 6], "also": [{"tough": 1}]},
    'Regrow': {"also": [{"tough": 1}]},
    'Brace': {"also": [{"tough": 1}]},
    'Nurture': {"costs": [2, 3]},
    'Shove': {"also": [{"tough": 1}]},
    'Sift': {"costs": [2, 3], "add": [["firebolt", 3], ["focus", 3], ["old_ward", 3]]},
    'Fester': {"add": [["carrion", 3], ["marigold", 3]]},
    'Ponder': {"add": [["study", 3], ["marigold", 3]]},
    'Devour': {"place": "front", "costs": [5, 6]},
    'Feast': {"add": [["carrion", 3]]},
    'Swell': {"also": [{"tough": 1}]},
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
