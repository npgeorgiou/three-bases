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
    # E Ascendants -------------------------------------------------------------------------------------------------
    # Scarred. From: Inscryption Swapper / Gwent Berserk ("when I'm hit and survive ...") and E's old Veteran (+1|+1 when
    # I survive damage); changed: one stat, +2 (the moment comes less than once a round), and only on surviving. Trigger:
    # I'm hit and survive. Stands on: strikes and fixed damage, defence. Jobs: take (a scarred unit grows big enough to
    # step into the front), hold (a front holder that is chipped gets tougher). Real pairs: Safeguard -> Unlikely Hero
    # (faeria), Watchman -> Immortals (gwent), Lord Eldred -> Deathless Knight (runeterra). FIT: "units grow"; its kernel
    # damage_reduction and shield are what make a hit leave the unit alive. PLAY: early, a cost-2 1|4 in front is hit for
    # 2 by his cost-2 unit and becomes 1|6 with 2 damage: his hit gained him nothing. Late, his big units kill it in one
    # hit, so it pays nothing: it is a front-row toughness keyword, not an engine. His best answer: hit it only with
    # enough to kill, or not at all (then it is a plain unit that paid stats). 2x2 (cost 6): survives most hits and grows
    # +2 each, but each hit still costs it more than 2 unless the hitter has 1-2 strength. Three copies over three
    # rounds: grows only when HE chooses to hit without killing, so at most a few times; never by my own actions. On the
    # costs it is given (2-6, units that stand in the front). Three on cost-1 units (1|2): a 1-strength hit gives +2, so
    # he never hits them with 1; nothing runs away. HOW OFTEN: TIMES "a unit is hit and survives" 0.5 (report: the
    # enemy's units hit and survive 7.84 a game in fifteen, 4.39 in plain).
    ('Scarred', 'damage_reduction permanent_growth', "When I'm hit and survive, I gain +2 stat.",
     'tough units and shields make hits leave it alive: Bastion and Menders defence spells help it survive',
     '', 'E', 'a unit is hit and survives', 'take,hold',
     '+2 stat a time costs a cost-4 unit its budget in stats', 'the unit grows when the enemy chips it and leaves it alive',
     'each grows only when the enemy hits it and fails to kill: a few times over three rounds, never by my own actions',
     'his small hits stop paying: a chip that does not kill makes the unit stronger',
     'each: stat 2 ; budget: 0.5', '[{"when": "hit", "do": "stat", "stat": "def", "n": 2, "to": "me"}]'),
    # Overreach. From: Runeterra Overwhelm / Magic Trample / Monster Train Trample (keyword-index: damage beyond what kills
    # goes to the enemy behind) and E's answer "a grown unit strikes it, the rest goes into the unit behind"; changed:
    # only the enemy behind it in its column, and only what is left of a strike that killed. Trigger: my strike kills an
    # enemy. Stands on: strikes, rows and columns, the back row that melee can't reach. Jobs: remove (clears the front
    # unit and hurts the one behind it), take (a cleared column gives my dot). Real pairs: Penumbra -> Waxen Spike
    # (monster_train), Xerxa'Reth, The Undertitan -> Lux: Illuminated (runeterra). FIT: "step into the front row when they are big";
    # its kernel stat_gain and attack_gain make strength far above the defence it kills. PLAY: early, a cost-2 2|3 kills
    # a 1|1 and 1 damage goes behind: nearly nothing. Late, a grown 7-strength unit kills a 3-defence holder and 4 goes
    # into the unit behind it. His best answer: leave the cell behind his front empty, or put his toughest unit in
    # front. 2x2: strikes one target, so the same. Three copies over three rounds: each attack still costs supply and
    # passes on only what its own strike left over; it never adds damage. Costs 2-6. Three on cost-1 units: 1 strength
    # leaves nothing over. HOW OFTEN: TIMES "my unit kills" 0.5 (report: the enemy's units die 9.31 a game in plain, 8.64
    # in fifteen).
    ('Overreach', 'excess_damage stat_gain', 'When my strike kills an enemy, the rest of my strike goes on to the enemy behind it.',
     'every strength gain makes it go off: Legion and Devourers strength spells, any faction\'s growth',
     '', 'E', 'my unit kills', 'take,remove',
     'its budget in stats', 'the strength left over from a kill hits the unit behind',
     'each passes on only what its own strike leaves over: a big unit clears a column in a few attacks, a small one gains nothing',
     'his back row is no longer safe behind a front unit that dies',
     'each: damage 2 ; budget: 0.5', '[{"when": "kills", "do": "damage", "n": "excess", "to": "behind_target"}]'),
    # Blessed. From: Runeterra Fated / Magic Heroic ("when one of your spells targets me") and Runeterra Barrier /
    # Inscryption Armored (a guard that stops the next hit); changed: the spell gives no stat, it gives the guard, one at
    # a time. Trigger: a spell of mine targets my unit. Stands on: spells, strikes and damage. Jobs: hold (a guarded front
    # holder survives his strongest hit), remove (a guarded back-row Ranged unit keeps shooting). Real pairs: Halo
    # Bulwark -> Sol Pontiff (duelyst), Ulani -> Verduran Emissary (faeria), Cintrian Artificer -> Immortals (gwent).
    # FIT: "grow while protected"; its kernel stat_gain (growth spells aimed at its own units) sets it off, its kernel
    # shield is the effect. PLAY: early, a cost-1 Focus on a cost-2 unit gives +1 and a guard: his 2-strength unit's
    # attack is wasted. Late, a guard stops a 7-strength hit: it is worth most against big units. His best answer: a
    # cheap hit first to break the guard, then the real one (two actions). 2x2: one guard for the whole unit. Three
    # copies over three rounds: one guard each at most, renewed only by another spell of mine (a card and supply each
    # time); it never adds up. Costs 2-6. Three on cost-1 units: three spells give three guards, each stops one hit:
    # nothing runs away. HOW OFTEN: TIMES "a spell of mine targets my unit" 0.3 (report: spells cast 5.12 a game in
    # fifteen; spells on my own units are not counted apart: to be measured in real games).
    ('Blessed', 'shield stat_gain', 'When one of your spells targets me, I gain a guard, if I have none, that stops the next hit on me.',
     'any faction\'s spells aimed at its own units: Arcanists, Menders and Bastion spells set it off',
     'NEW RULE: a guard stops the whole next hit (strike or damage) on the unit and is then gone; a unit has one at most',
     'E', 'a spell of mine targets my unit', 'hold,remove',
     'its budget in stats', 'a guard that stops one whole hit',
     'each holds one guard at most; a new one needs another spell of mine: the enemy loses one action per guard',
     'his next hit on the blessed unit is wasted, whatever its size',
     'each: stat 3 ; budget: 0.5', '[{"when": "spell_target", "do": "shield", "to": "me"}]'),
    # F Collision -----------------------------------------------------------------------------------------------------
    # Shove. From: F's old Shove and Collision (push one cell; a unit pushed into a taken cell stays and both take damage)
    # and Inscryption Hefty (units in the way are pushed); changed: only when my strike leaves it alive, only one row back
    # in its own camp, 1 damage to both on a collision. Trigger: I strike an enemy and it survives. Stands on: the front
    # row and its dots, rows, strikes. Jobs: take (a pushed front unit leaves its dot), remove (a pushed melee unit in
    # row 2 reaches nothing; a crowded camp takes collision damage). Real pairs: Draining Wave -> Chaos Elemental
    # (duelyst), Boulder Thrower -> Flash Wind (faeria), Arachnoid Injector -> Arachnoid (into_the_breach). FIT: "pushes
    # enemies out of the front row and into each other, where they take damage"; its kernel forced_movement and damage
    # are the effect, its kernel damage makes the strike. PLAY: early, a cost-2 2|3 hits his 1|4 front unit: it goes to
    # row 2, my dot counts, he pays its cost again to come back. Late, his camp holds 5-6 units, so most pushes collide:
    # 1 damage to two of his units. His best answer: units with a free cell behind them taken (then it only collides),
    # or kill the pusher. 2x2 target: needs both cells behind free, else both take 1. Three copies over three rounds: one
    # push per attack, each attack paid in supply; he moves back or places a new front unit. Costs 2-4 (its plan: cheap
    # pushers). Three on cost-1 units: three 1-supply pushes a round; each is undone by his move (paid) or by a new unit
    # in the free cell, and the pusher in front dies easily: no lock. HOW OFTEN: "times: 0.5" (report: of 13.67 attacks a
    # game, units are hit and survive 7.84: about half of strikes leave the enemy alive).
    ('Shove', 'damage forced_movement', 'When I strike an enemy and it survives, it is pushed one row back; if a unit of his stands there, both take 1 damage.',
     'every strike that does not kill sets it off: Legion and Frostborn tough melee units carry it a little',
     'NEW RULE: a push moves an enemy one row back in its own camp; if a unit of his stands there, neither moves and both take the damage',
     'F', 'a unit attacks or strikes', 'take,remove',
     'its budget in stats', 'his front unit leaves its dot and must pay to come back, or two of his units take 1',
     'one push per paid attack each; he undoes each with a paid move or a new unit',
     'the dot of the pushed unit, and the supply to move it back',
     'each: damage 2 + action 2 ; times: 0.5 (report: 7.84 of 13.67 attacks a game leave the enemy alive) ; budget: 1',
     '[{"when": "struck", "do": "collide", "n": 1, "to": "target"}]'),
    # Step Up. From: Inscryption Corpse Eater (when an ally in my lane dies, I go into its cell) and Inscryption Guardian
    # (I move into a free front cell for free); changed: only the ally right in front of me, and I move one cell, from
    # the board, no choice. Trigger: the ally in front of me dies. Stands on: front cells and dots, rows. Jobs: hold (the
    # dot stays filled), remove (the unit behind is now in melee reach of his front). Real pairs: Flaming Stampede ->
    # Grimes (duelyst), Doomsday -> Thyrian Globe (faeria), Hammer -> Bomb Latcher (inscryption). FIT: "pushes enemies
    # out of the front row": Collision takes bases without killing, so it must keep its own front filled; its kernel
    # friendly_fire (its collision spells hit its own side too) and positional make front deaths and the cell behind
    # matter. PLAY: early, a cost-3 unit behind a cost-2 front unit that dies steps in: the dot stays mine with no supply
    # spent. Late, his kill on my front no longer takes the dot: he needs two kills. His best answer: kill the unit behind
    # first with a Ranged unit or a spell (melee can't reach it), then the front. 2x2: steps one row when the ally in front of either cell dies and both cells in front are
    # free. Three copies over three rounds: three rows deep at most in one column; each step needs a death of mine.
    # Costs 3-6 (it stands behind an ally; cheap units must open the front). Three on cost-1 units: each saves one
    # 1-supply move: nothing runs away. HOW OFTEN: TIMES "a unit dies" 0.5 (report: units die 9.29 actions a game).
    ('Step Up', 'friendly_fire positional', 'When the ally in front of me dies, I move into its cell.',
     'every death of a front unit sets it off: units Bastion and Legion lose in the front',
     '', 'F', 'a unit dies', 'hold,remove',
     'its budget in stats', 'a free move into the front: the dot stays filled',
     'a column three deep refills its front twice; each step needs one of my units to die',
     'killing my front unit no longer frees the dot',
     'each: action 3 ; budget: 1', '[{"when": "front_dies", "do": "step_in", "to": "me"}]'),
    # Barge. From: F's old Wanderers mechanism Outrider (my units move to another lane's camp) and Faeria Jump (to any free
    # cell of my camp in one move); changed: only to the lane beside mine and only to the same cell, so a front pusher
    # arrives as a front pusher. Trigger: I move. Stands on: lanes, moves paid in supply, the 3x3 camp. Jobs: take (a
    # pusher arrives where a base can be taken), hold (it arrives where a base is being lost), remove (it brings its push
    # to the enemy that matters). Real pairs: Chaos Elemental -> Glacial Fissure (duelyst), Mystic Beast -> Wind Gate
    # (faeria), Baccala -> Imperial Marine (gwent). FIT: the Ram Crews' engines ride barges to the valley where the
    # fight is; its kernel movement (my units move) and positional are the trigger. PLAY: early, a cost-2 front unit
    # pays 2 to go to the lane beside where his front is empty: it takes a dot there. Late, every lane has supply, so it
    # goes where a base is lost; its old lane loses its supply next round. His best answer: fill the cell facing where it
    # would land, or take the lane it left. 2x2: needs the same 4 cells free in the lane beside. Three copies over three
    # rounds: three units that can each change lane once a round, each move paid. Costs 2-6. Three on cost-1 units: three
    # 1-supply lane changes a round; they give 1 supply where they stand: nothing runs away. HOW OFTEN: "times: 0.2" from
    # TIMES "a unit moves" (report: units move 4.13 a game in plain, 6.97 in fifteen; to be measured in real games).
    ('Barge', 'movement positional', 'My move can take me to the same cell in the camp of a lane beside mine.',
     'any move sets it off: Ascendants and Reedstalkers units that move carry it a little',
     "NEW RULE: the move is paid from the lane it leaves; the unit stands in the same row and column of the lane beside",
     'F', 'a unit moves', 'take,hold,remove',
     'its budget in stats', 'a unit that goes where the base is decided',
     'three units that change lane where needed, each move paid',
     'he can no longer leave a lane empty because I have no unit there',
     'each: action 3 ; times: 0.2 (TIMES a unit moves, report: units move 4.13 to 6.97 a game, to be measured in real games) ; budget: 0.5',
     '[{"barge": 1}]'),
    # G Thieves -------------------------------------------------------------------------------------------------------
    # Pickpocket. From: G's old Theft (take a card from the enemy's hand and play it) and Runeterra Nab; Magic Miracle
    # (a keyword at the draw); changed: it acts on a draw my cards make, takes his card instead of my draw (so I gain no
    # extra card), and does not add up with copies. Trigger: a card of mine makes me draw. Stands on: the hand, draws.
    # Jobs: hold (he loses the card that would retake the base), remove (I play his removal or unit). Real pairs: Keira
    # Metz -> Vigo's Muzzle (gwent), Agatha Harkness -> Baron Zemo (marvel_snap). FIT: "plays with the enemy's hand";
    # its kernel steal and information (cards that look at and pick cards) make the draws. PLAY: early, a cost-1 draw
    # spell takes his best card (seen in his hand) instead: he loses a 4-cost card in round 2. Late, his hand holds 2-3
    # cards, so each draw strips him. His best answer: play his good cards early and kill the thief (it works only while
    # it lives). 2x2: the same, one per draw. Three copies over three rounds: no more than one: each draw is replaced once,
    # however many thieves stand; it gives me no extra card, so no deck runs out and no card is free. Costs 2-4. Three on
    # cost-1 units: the same as one. HOW OFTEN: TIMES "a card is drawn" 1 (report: a card is drawn by a card 1.35 a game
    # in fifteen; Thieves draw more: to be measured in real games).
    ('Pickpocket', 'free_play steal', "When one of your cards makes you draw, you take a card of your choice from the enemy's hand instead; if his hand is empty, you draw.",
     'every draw by a card sets it off: Arcanists and Reedstalkers draws carry it a little',
     "NEW RULE: you see his hand when you choose; the card becomes yours and goes to your discard pile when played",
     'G', 'a card is drawn', 'hold,remove',
     'its budget in stats', 'his best card instead of my top card',
     'one card a draw whatever the copies: over three rounds he loses the cards my draws took, I gain none extra',
     'the card he kept for retaking the base',
     'each: draw 1 ; budget: 1', '[{"theft": 1}]'),
    # Nab. From: Runeterra Nab (when I kill an enemy, a card of its owner goes to your hand) and G's old Theft;
    # changed: the card is a copy of the unit I killed, with no keywords. Trigger: I kill. Stands on: the hand, units
    # and their costs. Jobs: remove (kills), take (his own unit comes back into my lanes). Real pairs: Viper Witcher ->
    # Torres var Emreis (gwent), Catalogue of Regrets -> Sentinel's Hoard (runeterra). FIT: "plays with the enemy's
    # units"; its kernel copy and steal are the effect. Not a card for every unit played: only for a kill. PLAY: early,
    # a cost-2 unit kills his cost-2 unit and I hold its copy to play for 2. Late, killing his 5-cost unit gives me a
    # 5-cost card, paid in full when played. His best answer: trade with cheap units or kill with spells first. 2x2: one
    # card a kill. Three copies over three rounds: one card per kill, each kill costs an attack; the copy still costs its
    # cost. Costs 2-4 (Thieves' small bodies kill seldom). Three on cost-1 units: 1 strength kills little. HOW OFTEN:
    # TIMES "my unit kills" 0.5 (report: the enemy's units die 9.31 a game in plain).
    ('Nab', 'copy free_play', 'When I kill an enemy, a copy of its card with no keywords goes to your hand.',
     'every kill sets it off: Devourers and Legion killers carry it a little',
     '', 'G', 'my unit kills', 'take,remove',
     'its budget in stats', 'a card of the unit it killed',
     'one card per kill, each paid in full when played: a few over three rounds',
     'his unit, and its card turns against him',
     'each: unit 3 ; budget: 1', '[{"when": "kills", "do": "copy", "to": "target"}]'),
    # Claim. From: G's old Dot Brokers (Anchor: the dot in my column can't be cancelled) and Marvel Snap Professor X (no
    # cards can be played at a location); changed: one cell only, the enemy front cell facing me, and only while I stand
    # in my front row; units may still move there. Trigger: a unit is placed (his placing there is refused). Stands on:
    # dots and front cells, where units can be placed. Jobs: take (my dot can't be cancelled by a new unit), hold (he
    # can't place a holder facing me). Real pairs: Sabrina Glevissig -> Redanian Secret Service (gwent), Professor X ->
    # Herbie (marvel_snap). FIT: "plays with the enemy's camp"; its kernel placement_rules and board_clog are the effect.
    # PLAY: early, a cost-2 unit facing an empty front cell: he must kill it or move a unit in (paid) to cancel my dot.
    # Late, it blocks one cell of his 9; he moves a unit in for its cost. His best answer: kill it (it stands in the
    # front), or move a unit into the cell. 2x2: blocks the two cells facing its two front cells. Three copies over three
    # rounds: up to three of his front cells in one lane are closed to placing, never to moves; it never adds up. Costs
    # 2-4. Three on cost-1 units: three weak front units that die to one hit each: no lock. HOW OFTEN: "times: 1" from
    # TIMES "a unit is placed" (report: units placed 19.34 a game; how often he wants that cell is to be measured in
    # real games).
    ('Claim', 'placement_rules summon', "While I'm in your front row, the enemy can't place units in the front cell of his camp facing me.",
     'any front unit of mine sets it up: Bastion and Legion holders beside it',
     'NEW RULE: the cell is closed only to placing; units may still move or be pushed there',
     'G', 'a unit is placed', 'take,hold',
     'its budget in stats', 'my dot in that column can only be cancelled by a paid move or by killing me',
     'up to three of his front cells closed to placing; moves still open them',
     'the cell where he would place the unit that cancels my dot',
     'each: supply 1 ; times: 1 (TIMES a unit is placed, to be measured in real games) ; budget: 1', '[{"block": 1}]'),
    # H Rotborn -------------------------------------------------------------------------------------------------------
    # Remains. From: H's old Remains (a dying unit may leave a 0|1 corpse in each cell; corpses hold dots) and Magic
    # Afterlife / Into the Breach Spawner (when I die, a 1|1 in each of my cells); changed: 0|1, no supply, no keywords,
    # so it holds a dot and nothing else. Trigger: I die. Stands on: front cells and dots, unit size. Jobs: hold (the dot
    # stays), take (killing my front costs him an action and no dot). Real pairs: Darkfire Sacrifice -> Grimes
    # (duelyst), Shaytan Assassin -> Rakoan Shield Mates (faeria), Misery -> Mister Sinister (marvel_snap). FIT: "deaths
    # may leave remains that hold dots"; its kernel sacrifice and destroy make my units die. Rotborn wants to die: no
    # reward for a faction that refuses to die. PLAY: early, his cost-2 kills my cost-2 front unit, a 0|1 keeps the dot:
    # he needs a second action. Late, he has many cheap actions, so a 0|1 dies to any hit: worth one action. His best
    # answer: banish, or hit the 0|1 with his weakest unit. 2x2: four 0|1s, two of them in front. Three copies over three
    # rounds: one 0|1 per cell per death, far weaker than the dead unit, never comes back. Costs 2-4. Three on cost-1
    # units: three 0|1s that each cost him one action. HOW OFTEN: TIMES "a unit dies" 0.5 (report: units die 9.29
    # actions a game).
    ('Remains', 'sacrifice summon', 'When I die, a 0|1 with no keywords and no supply is put in each of my cells.',
     'every death sets it off: Devourers and Legion spells that kill their own units carry it a little',
     'NEW RULE: the 0|1 is no card: it gives no supply and goes to no pile',
     'H', 'a unit dies', 'take,hold',
     'its budget in stats', 'a 0|1 in each cell it covered',
     'one 0|1 per cell per death: each costs him one more action',
     'the dot he killed for, and one action',
     'each: unit 1 ; budget: 0.5', '[{"when": "dies", "do": "remains", "to": "me"}]'),
    # Harvest. From: Inscryption Scavenger (an enemy dies: carry-over gains 1), Magic Annihilator, Duelyst Mana Deathgrip
    # (kill gives mana); changed: my lane's supply, 2, only for a kill of mine, up to 12. Trigger: I kill. Stands on:
    # supply per lane. Jobs: remove (it kills), take (the supply places the next unit in that lane). Real pairs:
    # Crossbones -> Mana Deathgrip (duelyst), Doomsday -> Rakoan Reveller (faeria), Adder -> Raccoon (inscryption).
    # FIT: "the enemy starves" while its lanes earn more; its kernel destroy and resource_gain are trigger and effect.
    # PLAY: early, a cost-2 unit pays 2 to attack and kills: 2 back, the attack was free. Late, lanes hold 4-7 supply,
    # 2 more places one more cheap unit. His best answer: units it can't kill in one hit. 2x2 (cost 6): its attack costs 6
    # and gives 2 back. Three copies over three rounds: each kill pays 2; kills need enemies in reach, never more than
    # one per attack; capped at 12. Costs 2-6. Three on cost-1 units: 1 strength seldom kills, and a kill returns 2 for
    # 1: at most a few supply a round. HOW OFTEN: TIMES "my unit kills" 0.5 (report: enemy deaths 9.31 a game).
    ('Harvest', 'destroy resource_gain', 'When I kill an enemy, my lane gains 2 supply, up to 12.',
     'every kill sets it off: Devourers and Legion killers carry it a little',
     '', 'H', 'my unit kills', 'take,remove',
     'its budget in stats', '2 supply in my lane',
     'each kill pays 2, capped at 12: kills, not copies, decide it',
     'his units die and my lane can place again at once',
     'each: supply 2 ; budget: 1', '[{"when": "kills", "do": "supply", "n": 2, "to": "owner"}]'),
    # Devour. From: Magic Exploit / Devour, Gwent Consume (an ally of mine may die; I gain its strength); changed: an
    # adjacent ally, and I gain its strength and defence as it stands (so a 0|1 gives 0|1). Trigger: I'm placed. Stands
    # on: adjacent cells, the camp's 9 cells. Jobs: hold (one big unit on a dot instead of two small ones), remove (the
    # grown unit kills). Real pairs: Soul Grimwar -> Obliterate (duelyst), Bone Collector -> Death Walker (faeria), Muse
    # -> Venom (marvel_snap). FIT: "masses spread through the camp" and give themselves up; its kernel sacrifice and
    # permanent_growth are the effect. PLAY: early, a cost-3 unit placed beside a cost-1 1|2 eats it: +1|+2, one cell
    # freed. Late, it eats a damaged ally: only what is left. His best answer: kill the grown unit (one target instead of
    # two). 2x2: more adjacent cells, still one ally. Three copies over three rounds: each eats one ally once, when
    # placed: stats move, none are made; the eaten ally's supply is lost. Costs 3-6. Three on cost-1 units: each eats a
    # cost-1 ally: two 1-cost bodies become one: nothing runs away. HOW OFTEN: "times: 1" (once per card, when placed:
    # TIMES "a unit is placed").
    ('Devour', 'permanent_growth sacrifice', "When I'm placed, I may kill an ally adjacent to me; I gain its strength and defence.",
     'cheap bodies and their remains beside it: Growers and Devourers small units',
     '', 'H', 'a unit is placed', 'hold,remove',
     'its budget in stats, and the ally it eats with that ally\'s supply', 'the ally\'s strength and defence',
     'each eats once, when placed: stats move from one unit to another, none are made',
     'he faces one unit that needs a big hit instead of two small ones',
     'each: stat 3 ; times: 1 (once per card, when placed) ; budget: 1', '[{"when": "placed", "do": "eat1", "to": "me"}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
TEST = {
    'Scarred': {'also': [{'tough': 1}]},
    'Overreach': {'add': [['focus', 3]]},
    'Blessed': {'add': [['focus', 3], ['old_ward', 3], ['youth', 3]]},
    'Shove': {'costs': [2, 3, 4]},
    'Step Up': {'costs': [3, 4, 5, 6], 'place': 'behind_ally'},
    'Barge': {},
    'Pickpocket': {'add': [['study', 3], ['eh_scout', 3]], 'costs': [2, 3, 4]},
    'Nab': {'costs': [2, 3, 4]},
    'Claim': {'costs': [2, 3, 4], 'place': 'front'},
    'Remains': {'costs': [2, 3, 4]},
    'Harvest': {},
    'Devour': {'add': [['eh_mire_husk', 3]], 'costs': [3, 4, 5, 6]},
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
