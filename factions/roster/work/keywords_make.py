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
    # Arcanists. Started from: Runeterra Recast and Magic Replicate (a spell comes back as a dearer copy) and Kaptain's idea "units that do something when they are the target of spells"; changed: the copy comes when my own unit is targeted, so the caster, not the spell, is the engine. Real pairs: the sources column of keywords.tsv. Moment: a spell of mine targets my unit. Stands on: spells and the hand. Jobs: hold (a shield or heal spell on a caster comes again), remove (a spell that makes the caster strike comes again). Why: Arcanists are spell engines; this makes every spell on a caster count twice, paid twice.
    ('Encore', 'free_play repeat_trigger', "When one of your spells targets me, a copy of that spell that costs 1 more goes to your hand.",
     "A: cheap spells aimed at its casters (shields, heals, spells that make a unit strike); partners that cast spells on their units feed it", '', 'A', 'a spell of mine targets my unit', 'hold,remove',
     'a spell aimed at my own unit, then the copy\'s cost, 1 more than the spell', 'one more cast of the same spell', 'three casters turn each spell aimed at them into a dearer copy: about one extra spell a round, paid for in supply', 'the enemy faces the same shield or strike twice',
     'each: draw 1 ; budget: 0.6', '[{"when": "spell_target", "do": "copy_spell", "more": 1}]'),
    # Arcanists. Started from: Magic Miracle (a drawn card is cheaper) and Kaptain's idea "cards that reduce the cost of other cards"; changed: only cards drawn by my own cards, 1 less. Real pairs: the sources column of keywords.tsv. Moment: a card is drawn. Stands on: draws and costs. Jobs: take (a cheap drawn spell clears a front cell), remove. Why: the faction's draw cards also pay for what they draw.
    ('Study', 'cost_reduction draw', "When one of your cards makes you draw, the card drawn costs 1 less, never below 1.",
     "A: cantrip spells and Place effects that draw; Reedstalkers draw too", '', 'A', 'a card is drawn', 'take,remove',
     'the stats the card gives up', '1 supply saved on each card a card of mine draws', 'three on the board make each drawn card 3 cheaper, never below 1: two draws a round play almost free', 'the enemy faces more spells each round than its supply suggests',
     'each: cheaper 1 ; budget: 1', '[{"when": "drawn", "do": "cheaper", "n": 1, "to": "drawn"}]'),
    # Arcanists. Started from: Into the Breach Burrower (a unit escapes) and Magic Dash (a unit goes back to hand to be played again); changed: going back to hand draws a card. Real pairs: the sources column of keywords.tsv. Moment: a unit returns to hand. Stands on: the hand and Place effects. Jobs: take (the caster is placed again with its Place effect), hold (a caster about to die is saved). Why: Arcanists take their units back; each time pays a card.
    ('Withdraw', 'draw return_from_board', "When I go back to your hand, draw 1.",
     "A: spells and units that send an ally back to hand; Thieves and Frostborn send enemies back, which sets off the enemy's own copies", '', 'A', 'a unit returns to hand', 'take,hold',
     'the stats the card gives up, and the action that sent it back', 'one card each time it goes back', 'three casters sent back over three rounds draw three cards: the hand never runs dry', 'the enemy\'s kill is lost: the unit leaves before it dies and pays a card',
     'each: draw 1 ; times: 0.3 (the faction\'s own cards send its units back) ; budget: 0.5', '[{"when": "returned", "do": "draw", "n": 1}]'),
    # Menders. Started from: Monster Train Rejuvenate (acts when healed) and Runeterra Fated (grows when an ally card acts on it); changed: grows when healed. Real pairs: the sources column of keywords.tsv. Moment: a unit is healed. Stands on: damage and healing. Jobs: hold (a healed front unit outgrows the hits), remove (it strikes harder). Why: Menders heal every round; this turns each heal into a lasting gain. The faction's one stat keyword.
    ('Flourish', 'heal permanent_growth', "When I'm healed, I gain +1 stat.",
     "B: healers in rows 2-3 and heal spells; Frostborn heals its units too", '', 'B', 'a unit is healed', 'hold,remove',
     'the stats the card gives up, and a heal spent on it', '+1 stat for each heal', 'three front units healed once a round each gain +3 by round 3', 'the enemy\'s damage is undone and the unit is bigger than before',
     'each: stat 1 ; times: 1.5 (Menders heal their front units about every round) ; budget: 0.75', '[{"when": "healed", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
    # Menders. Started from: Runeterra Lifesteal and Stormbound Drain (damage dealt heals); changed: it heals the ally behind me, not the player. Real pairs: the sources column of keywords.tsv. Moment: a unit attacks or strikes. Stands on: strikes, rows. Jobs: take (my strike clears the facing cell), remove. Why: every strike also mends the line behind.
    ('Lifebond', 'cheat_death ping', "Damage I deal heals the ally behind me that much.",
     "B: strikers in the front row with healers behind; Collision's push damage can heal too", '', 'B', 'a unit attacks or strikes', 'take,remove',
     'the stats the card gives up', 'a heal on the ally behind me for each strike', 'three front strikers keep three back allies full over three rounds', 'damage done to my back allies is undone',
     'each: stat 2 ; budget: 1', '[{"when": "struck", "do": "heal", "n": "dealt", "to": "behind"}]'),
    # Menders. Started from: Kaptain's idea "units that when they die create another unit in hand, like a babushka" and Inscryption Ant Spawner (a small card to hand); changed: a fixed small card, so it never gives back more than was paid. Real pairs: the sources column of keywords.tsv. Moment: a unit dies. Stands on: the hand and front cells. Jobs: take (a cheap body refills the front cell), hold. Why: Menders refuse to lose their front; each death leaves a cheap body for it.
    ('Keepsake', 'resource_gain revive', "When I die, a 1|2 card with no keywords that costs 1 goes to your hand.",
     "B: front units that die; Devourers kill their own units", '', 'B', 'a unit dies', 'take,hold',
     'the stats the card gives up', 'a cost-1 card in hand', 'three deaths give three cheap bodies: each refills a front cell for 1', 'killing my front costs the enemy an action, and the cell is filled again for 1',
     'each: unit 1 ; budget: 0.5', '[{"when": "dies", "do": "card", "str": 1, "def": 2, "cost": 1}]'),
    # Legion. Started from: Magic Rally and Monster Train Rally (acts when an ally enters); changed: the unit itself grows. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: cells of the camp and placing. Jobs: hold, remove (the grown unit strikes harder). Why: Legion places many cheap bodies; each makes its captain bigger. The faction's one stat keyword.
    ('Ranks', 'buff summon', "When an ally is placed in my lane, I gain +1 stat.",
     "C: cheap units and cards that put 1|1s on the board; Thieves and Rotborn put units into cells too", '', 'C', 'a unit is placed', 'hold,remove',
     'the stats the card gives up', '+1 stat for each ally placed in its lane', 'three in one lane each gain about +2 a round from the faction\'s cheap units', 'a captain the enemy can\'t kill with small hits',
     'each: stat 1 ; times: 2 (Legion places about two allies in a lane while one unit lives) ; budget: 1', '[{"when": "ally_placed", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
    # Legion. Started from: Runeterra Tough and Magic Absorb (each hit deals 1 less) and Gwent Crew (a bonus between allies); changed: it works only while an ally stands beside me. Real pairs: the sources column of keywords.tsv. Moment: always. Stands on: rows, front cells, hits. Jobs: take (a full front row survives to hold its dots), hold. Why: a crowd in a row is hard to kill; small hits do nothing to it.
    ('Shieldwall', 'damage_reduction summon', "While an ally is beside me in my row, each hit on me deals 1 less.",
     "C: tokens beside the front units; any faction that fills a row", '', 'C', 'always', 'take,hold',
     'the stats the card gives up, and an ally beside it', '1 damage less on every hit', 'three in a full front row ignore every 1-damage hit and take one less from each strike', 'the enemy\'s small hits and splash damage',
     'each: stat 1 ; times: 2 (front units are hit about twice while they live) ; budget: 1', '[{"when": "always", "do": "armor_beside", "n": 1}]'),
    # Legion. Started from: Runeterra Scout and Duelyst Celerity (another attack); changed: the extra attack comes with each kill and costs nothing, as mistakes-to-avoid asks. Real pairs: the sources column of keywords.tsv. Moment: my unit kills. Stands on: attacks and front cells. Jobs: take (a kill and a second kill clear the facing front), remove. Why: a buffed crowd member that kills goes on through the line.
    ('Onslaught', 'attack_gain attack_now', "When I kill an enemy, I may attack again for free.",
     "C: whole-lane bonuses that make units big enough to kill; Devourers multiply strength", '', 'C', 'my unit kills', 'take,remove',
     'the stats the card gives up', 'a free attack after each kill', 'three in one lane can clear the enemy front in one round once they are big', 'a second front unit, killed with no supply spent',
     'each: action 2 ; budget: 1', '[{"when": "kills", "do": "reattack", "to": "me"}]'),
    # Bastion. Started from: Faeria Taunt and Duelyst Provoke (enemies must attack this unit); changed: no "can't move away" (units rarely move). Real pairs: the sources column of keywords.tsv. Moment: always. Stands on: reach and attacks. Jobs: take (my weaker front units live to hold their dots), hold. Why: Bastion holds with walls that pull every attack onto the toughest unit.
    ('Bulwark', 'stat_gain taunt', "Enemies that can reach me must attack me.",
     "D: tough front units; Growers carries big rooted units", '', 'D', 'always', 'take,hold',
     'the stats the card gives up', 'attacks go to me, not my weaker allies', 'three in the front row: the enemy must attack them before anything else', 'the enemy picks no target: his strikes hit the toughest unit',
     'each: stat 2 ; times: 1 (it takes about one attack an ally would have taken) ; budget: 1', '[{"when": "always", "do": "taunt"}]'),
    # Bastion. Started from: Kaptain's idea "units that are mirroring back the damage they get" and Slay the Spire Thorns; changed: the whole hit goes back, only when I survive it. Real pairs: the sources column of keywords.tsv. Moment: a unit is hit and survives. Stands on: hits and defence. Jobs: hold, remove (attackers die on my walls). Why: "trying hurts": every attack on a wall costs the attacker the same.
    ('Mirror', 'defence_gain strikes_with_defence', "When I'm hit and survive, the unit that hit me takes the same damage.",
     "D: tough units and Bulwark that pull hits onto them; Growers' big defence", '', 'D', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', 'the damage of each hit back on its source', 'three tough front units turn each attack into a trade the enemy loses', 'his attackers lose what they dealt',
     'each: damage 2 ; times: 1 (Bastion\'s units are tough and pull attacks onto them) ; budget: 1', '[{"when": "hit", "do": "damage", "n": "taken", "to": "source"}]'),
    # Bastion. Started from: Duelyst Stunned (the next action is lost) and Bastion's old Toll (enemy actions in my lane cost more); changed: only the enemy placed facing me, and only his next attack. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: supply and attacks. Jobs: take, hold, remove (the enemy that comes to retake a cell is slowed). NEW RULE: an attack's cost is the unit's supply; this adds 2 once. Why: holding means making the enemy pay to come back.
    ('Toll', 'cant_attack defence_gain', "When an enemy is placed in a cell facing me, its next attack costs 2 more.",
     "D: walls in the front cells; Frostborn freezes the same units", "NEW RULE: an enemy's next attack can cost more than its supply; the mark is shown on it and goes after that attack", 'D', 'a unit is placed', 'take,hold,remove',
     'the stats the card gives up', '2 supply the enemy pays on his next attack', 'three walls make every unit he puts in front of them pay 2 more to strike', 'supply in that lane, so a unit fewer or an attack later',
     'each: supply 2 ; times: 0.5 (an enemy is placed facing a unit about every other round) ; budget: 1', '[{"when": "enemy_placed_facing", "do": "toll", "n": 2}]'),
    # Ascendants. Started from: Faeria Corrupt (a reward for walking forward) and Ascendants' old step into the front row; changed: any move to another cell, a gain of 2 since moves are rare. Real pairs: the sources column of keywords.tsv. Moment: a unit moves. Stands on: moves and rows. Jobs: take (the grown unit walks into the front), hold. Why: Ascendants grow behind and step forward; each step makes them bigger. The faction's one stat keyword.
    ('Ascend', 'movement stat_gain', "When I move to another cell, I gain +2 stat.",
     "E: cards that move units forward; Collision moves units too", '', 'E', 'a unit moves', 'take,hold',
     'the stats the card gives up, and the supply of the move', '+2 stat for each move', 'three units moving once each a round gain +6 each over three rounds', 'a unit he could kill behind becomes one he can\'t in front',
     'each: stat 2 ; times: 1 (Ascendants move their grown units forward and their cards move units) ; budget: 1', '[{"when": "moves", "do": "stat", "stat": "str", "n": 2, "to": "me"}]'),
    # Ascendants. Started from: Runeterra Overwhelm, Magic and Monster Train Trample (damage beyond the kill goes on); changed: it goes to the enemy behind in his column, not the player. Real pairs: the sources column of keywords.tsv. Moment: my unit kills. Stands on: columns and rows. Jobs: take, remove (the back row is reached through the front). Why: a huge unit is worth its size only if the extra strength does something.
    ('Overrun', 'excess_damage stat_gain', "When I kill an enemy, the damage beyond what killed it goes to the enemy behind it in its column.",
     "E: big grown units; Legion and Devourers make big strikers", '', 'E', 'my unit kills', 'take,remove',
     'the stats the card gives up', 'the extra damage hits the unit behind', 'three huge front units each kill a front unit and wound the one behind', 'his back row, which is otherwise safe from melee',
     'each: damage 2 ; budget: 0.5', '[{"when": "kills", "do": "damage", "n": "excess", "to": "behind_target"}]'),
    # Ascendants. Started from: Into the Breach Burrower (hides when hurt) and Magic Regenerate; changed: the hurt unit steps one row back for free, into the rows where it grows. Real pairs: the sources column of keywords.tsv. Moment: a unit is hit and survives. Stands on: rows and moves. Jobs: hold (a growing unit is saved), remove (it comes back bigger). Why: the faction protects its growing units in the back rows.
    ('Retreat', 'damage_reduction permanent_growth', "When I'm hit and survive, I move one row back for free, if that cell is free.",
     "E: units that grow in rows 2-3; Bastion's walls fill the front it leaves", '', 'E', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up, and the front cell it leaves', 'a free move out of reach', 'three units each slip back once: the enemy\'s hits never finish them', 'his finishing blow: melee units can\'t follow',
     'each: action 2 ; times: 0.5 (a unit is hit and survives about every other round) ; budget: 1', '[{"when": "hit", "do": "step_back"}]'),
    # Collision. Started from: Collision's old Shove and Collision mechanisms (push, and damage when pushed into a unit) and Stormbound Push; changed: one row, both take 1 when the cell is taken. Real pairs: the sources column of keywords.tsv. Moment: a unit is hit and survives. Stands on: rows, front cells, dots. Jobs: take (a pushed enemy leaves its front cell and its dot), remove. Why: Collision takes bases without killing.
    ('Knockback', 'damage forced_movement', "When I hit an enemy and it survives, it is pushed one row back; if that cell is taken, both units take 1 damage.",
     "F: strikers in the front row; Ascendants and Bastion push too", '', 'F', 'a unit is hit and survives', 'take,remove',
     'the stats the card gives up', 'a push off the front cell, or 1 damage to two units', 'three front strikers empty the enemy\'s front cells each round', 'his dot in that cell, and an action to come back',
     'each: damage 2 ; times: 1 (Collision hits survive often: it pushes rather than kills) ; budget: 1', '[{"when": "struck_survives", "do": "push", "n": 1, "to": "target", "bump": 1}]'),
    # Collision. Started from: Inscryption Rampager (swaps cells with the unit in its way) and Legion's old Fall Back; changed: a move into an ally's cell swaps the two. Real pairs: the sources column of keywords.tsv. Moment: always. Stands on: cells and moves. Jobs: take (a fresh unit steps into the front cell), hold (a hurt front unit steps back). NEW RULE: a move into an ally's cell swaps the two units. Why: Collision's lines shift in one action.
    ('Swap', 'movement swap', "I may move into a cell where an ally stands; we swap cells.",
     "F: units that move; Devourers and Ascendants move units into place", "NEW RULE: a move into a cell taken by an ally swaps the two units; it costs my move, the ally moves for free", 'F', 'always', 'take,hold',
     'the stats the card gives up, and the supply of the move', 'two units placed again for one move', 'three swappers rotate hurt front units out and fresh ones in each round', 'his kill on a hurt front unit',
     'each: action 2 ; times: 0.5 (units move about once in two rounds) ; budget: 1', '[{"when": "always", "do": "swap_move"}]'),
    # Collision. Started from: Kaptain's idea "units that drag the opponent to the first cell if possible, and strike it" and Runeterra Challenger; changed: the pull is from the back of my column into the free front cell facing me. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: columns and rows. Jobs: hold, remove (back-row units are pulled into reach). Why: Collision moves enemies where it wants them.
    ('Hook', 'forced_movement positional', "When I'm placed, the enemy furthest back in my column is pulled into the front cell facing me, if it is free, and I strike it.",
     "F: front units; Thieves and Bastion place units in front cells too", '', 'F', 'a unit is placed', 'hold,remove',
     'the stats the card gives up', 'a back-row enemy pulled into reach and struck', 'three hooks drag three back-row guns forward over three rounds', 'his back row: its guns come into my reach',
     'each: damage 3 ; budget: 1.5', '[{"when": "placed", "do": "pull_strike"}]'),
    # Thieves. Started from: Kaptain's idea "units that summon the lowest cost unit in the opponent's hand" and Thieves' old Foresight and Theft; changed: a copy, chosen by me, of cost up to my strength. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: the enemy's hand. Jobs: take (his own card fills my cell), hold. Why: Thieves play with the enemy's cards.
    ('Pilfer', 'free_play steal', "When I'm placed, look at the enemy's hand: a copy of one of his cards that costs no more than my strength goes to your hand.",
     "G: units with strength; Arcanists copy cards too", '', 'G', 'a unit is placed', 'take,hold',
     'the stats the card gives up', 'a copy of his card', 'three thieves take three of his cards and see his hand three times', 'the surprise of his hand, and his best cheap card is mine too',
     'each: draw 1 ; budget: 2', '[{"when": "placed", "do": "copy_enemy_hand", "max": "str"}]'),
    # Thieves. Started from: Thieves' old Infiltrate and Gwent Spying (a unit placed on the enemy side); changed: it helps me from his back row, cancelling nothing. Real pairs: the sources column of keywords.tsv. Moment: always. Stands on: the camps and their cells. Jobs: take (his back row is filled, so his units can't stand there), remove (my unit reaches his back row). NEW RULE. Why: Thieves take bases from inside.
    ('Infiltrate', 'placement_rules summon', "I may be placed in a free back-row cell of the enemy camp in my lane.",
     "G: cheap units; Collision moves enemies out of those cells", "NEW RULE: a unit placed in the enemy camp is mine, reaches what it touches there, gives its supply to my lane and holds no dot", 'G', 'always', 'take,remove',
     'the stats the card gives up', 'a cell in his camp', 'three infiltrators fill his back row: his Ranged units have nowhere to stand', 'his back cells, and the safety of his back row',
     'each: action 2 ; times: 1 (once per card) ; budget: 1', '[{"when": "always", "do": "place_enemy_back"}]'),
    # Thieves. Started from: Runeterra Trap and Slay the Spire Void (a card in the enemy's deck that costs him when drawn); changed: each of his lanes loses 1. Real pairs: the sources column of keywords.tsv. Moment: my unit kills. Stands on: the enemy's deck and supply. Jobs: hold, remove (a dead unit leaves a cost behind). NEW RULE. Why: Thieves fill the enemy's deck with burdens; it must cost him when drawn.
    ('Burden', 'free_play junk_cards', "When I kill an enemy, a Burden is shuffled into its owner's deck: when he draws it, each of his lanes loses 1 supply.",
     "G: strikers; Arcanists' spells kill too", "NEW RULE: a Burden is a card that is never played; when drawn, each of its owner's lanes loses 1 supply, then it goes to his discard pile", 'G', 'my unit kills', 'hold,remove',
     'the stats the card gives up', '3 supply taken from him when he draws it', 'three killers shuffle three Burdens: he loses 3 supply in three of his rounds', 'supply in every lane, the round he draws it',
     'each: supply 3 ; budget: 1.5', '[{"when": "kills", "do": "burden", "n": 1}]'),
    # Rotborn. Started from: Rotborn's old Remains (a dying unit leaves a 0|1 in each of its cells) and Magic Afterlife; changed: nothing. Real pairs: the sources column of keywords.tsv. Moment: a unit dies. Stands on: cells and dots. Jobs: take, hold (the dot stays). Why: killing Rotborn's front costs the enemy actions but no base.
    ('Remnant', 'destroy summon', "When I die, a 0|1 with no keywords is put in each of my cells.",
     "H: units that die in the front row; Thieves' units die often", '', 'H', 'a unit dies', 'take,hold',
     'the stats the card gives up', 'a 0|1 on each of my cells', 'three front deaths leave three dot holders the enemy must kill again', 'an action for each cell he wants back',
     'each: unit 1 ; budget: 0.5', '[{"when": "dies", "do": "token", "each": true, "str": 0, "def": 1}]'),
    # Rotborn. Started from: Rotborn's old Blight (lowers the enemy lane's supply) and Magic Annihilator; changed: when I kill, his supply in my lane falls by 2. Real pairs: the sources column of keywords.tsv. Moment: my unit kills. Stands on: supply per lane. Jobs: hold (he can't pay to retake), remove. Why: "the enemy starves".
    ('Blight', 'destroy resource_gain', "When I kill an enemy, the enemy's supply in my lane falls by 2, never below 0.",
     "H: strikers; Reedstalkers kill whole lanes", '', 'H', 'my unit kills', 'hold,remove',
     'the stats the card gives up', '2 of his supply in that lane', 'three killers drain the lane: he can\'t pay to come back', 'supply in that lane, so his next unit waits',
     'each: supply 2 ; budget: 1', '[{"when": "kills", "do": "enemy_supply", "n": -2}]'),
    # Rotborn. Started from: Kaptain's idea "units that on summon deal damage to friend and enemy"; changed: the ally behind me and the enemy facing me, by my strength. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: rows, columns, deaths. Jobs: take, remove. Why: Rotborn spends its own units; an ally that dies leaves its Remnant.
    ('Rupture', 'damage sacrifice', "When I'm placed, the ally behind me and the enemy facing me each take damage equal to my strength.",
     "H: units behind that leave a Remnant when they die; Devourers kill their own", '', 'H', 'a unit is placed', 'take,remove',
     'the stats the card gives up, and damage to my own ally', 'damage to the enemy facing me', 'three ruptures clear three facing cells and turn three allies into Remnants', 'his front unit, at once',
     'each: damage 3 ; budget: 1.5', '[{"when": "placed", "do": "damage", "n": "str", "to": "facing"}, {"when": "placed", "do": "damage", "n": "str", "to": "behind"}]'),
    # Reedstalkers. Started from: Magic Madness and Monster Train Offering (a discarded card is played); changed: only when my own card discards it, for 2 less. Real pairs: the sources column of keywords.tsv. Moment: a card is discarded. Stands on: the hand. Jobs: take, hold (a body comes in for little). NEW RULE. Why: Reedstalkers discard every round; the discarded card is not lost.
    ('Ambush', 'discard draw', "When one of your cards discards me, you may place me at once for 2 less, never below 1.",
     "I: cards that discard; Menders discard too", "NEW RULE: placing a unit at once, in the same action as the card that discarded it", 'I', 'a card is discarded', 'take,hold',
     'the stats the card gives up, and the card that discards it', 'a unit placed for 2 less, in the same action', 'three discards a round each put a cheap unit in a free cell', 'his answer: two cards arrive in one action',
     'each: cheaper 2 ; times: 1 (Reedstalkers discard about once a round) ; budget: 1', '[{"when": "discarded", "do": "place_cheaper", "n": 2}]'),
    # Reedstalkers. Started from: Gwent Bleeding, Runeterra Gloom and Magic Wither (lasting loss); changed: -1 strength for good on each hit that doesn't kill. Real pairs: the sources column of keywords.tsv. Moment: a unit is hit and survives. Stands on: strikes. Jobs: hold (weakened enemies can't retake), remove. Why: Reedstalkers wear down a whole lane with small hits.
    ('Venom', 'damage damage_over_time', "When I hit an enemy and it survives, it has -1 strength for good.",
     "I: units and spells that hit many enemies; Collision's pushes", '', 'I', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', '1 strength off the enemy for good', 'three units that hit each round strip a whole lane\'s strength by round 3', 'strength, for the rest of the game',
     'each: damage 1 ; times: 1 (Reedstalkers hit every enemy of a lane with small hits) ; budget: 0.5', '[{"when": "struck_survives", "do": "stat", "stat": "str", "n": -1, "to": "target"}]'),
    # Reedstalkers. Started from: Inscryption Bifurcated Strike and Kaptain's idea "units that on hit also damage all their adjacent enemies"; changed: 1 damage to the enemies beside my target in its row. Real pairs: the sources column of keywords.tsv. Moment: a unit attacks or strikes. Stands on: rows. Jobs: take, remove (a whole row is worn down). Why: Reedstalkers hit every enemy of a lane.
    ('Sweep', 'aoe_damage damage', "When I attack, the enemies beside my target in its row take 1 damage.",
     "I: units that attack often; Frostborn hits many units", '', 'I', 'a unit attacks or strikes', 'take,remove',
     'the stats the card gives up', '1 damage to up to two more enemies', 'three sweepers hit each enemy of a front row about three times a round', 'his small units, and defence on the rest',
     'each: damage 2 ; budget: 1', '[{"when": "attacks", "do": "damage", "n": 1, "to": "beside_target"}]'),
    # Frostborn. Started from: Runeterra Frostbite and Into the Breach Frozen (no strength until hit); changed: on Place, the enemy facing me, until it is hit. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: strength and facing. Jobs: hold, remove (a frozen front unit is struck down for free). Why: Frostborn freezes enemies so they deal no damage.
    ('Chill', 'aoe_damage cant_attack', "When I'm placed, the enemy facing me has strength 0 until it is hit.",
     "J: units placed facing enemies; Bastion's walls", '', 'J', 'a unit is placed', 'hold,remove',
     'the stats the card gives up', 'the facing enemy deals nothing until it is hit', 'three chills freeze three front enemies: they hold dots but can\'t strike', 'his strength, until he spends a hit to free it',
     'each: damage 3 ; budget: 1.5', '[{"when": "placed", "do": "freeze", "to": "facing"}]'),
    # Frostborn. Started from: Kaptain's idea "an expensive but weak unit that gains +1|+1, in hand or in play" and Gwent Patience; changed: in hand, each draw. Real pairs: the sources column of keywords.tsv. Moment: a card is drawn. Stands on: the hand. Jobs: take, remove (a big unit lands bigger). NEW RULE. Why: Frostborn waits for its giants and makes them stronger in hand. The faction's one stat keyword.
    ('Patience', 'cant_attack in_hand_buff', "When you draw a card while I'm in your hand, I gain +1 stat.",
     "J: big units kept in hand; Growers and Arcanists draw", "NEW RULE: a card in hand that grows; its gains stay when it is placed", 'J', 'a card is drawn', 'take,remove',
     'the stats the card gives up, and the time it waits in hand', '+1 stat for each card drawn while it waits', 'three in hand each gain +1 a round: placed in round 4 with +3', 'a giant arrives bigger than its cost',
     'each: stat 1 ; times: 2 (a big unit waits about two draws in hand) ; budget: 1', '[{"when": "hand_drawn", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
    # Frostborn. Started from: Kaptain's idea "a unit that gives you supply when you summon it" and Frostborn's old Treasury (units that give more supply); changed: the supply comes when it dies, up to 12. Real pairs: the sources column of keywords.tsv. Moment: a unit dies. Stands on: supply per lane. Jobs: take (the lane pays for the next giant), hold. Why: Frostborn's cheap units pay for its expensive ones.
    ('Cache', 'aoe_damage base_resource_gain', "When I die, my lane gains 2 supply, up to 12.",
     "J: cheap front units; Rotborn and Devourers kill their own", '', 'J', 'a unit dies', 'take,hold',
     'the stats the card gives up', '2 supply in its lane', 'three deaths pay 6 supply: a giant placed a round early', 'his kill gives me supply',
     'each: supply 2 ; budget: 1', '[{"when": "dies", "do": "supply", "n": 2}]'),
    # Devourers. Started from: Magic Exploit and Devour, and Gwent Consume (an ally dies on entry, the unit grows); changed: one ally beside me in my row, I gain its strength. Real pairs: the sources column of keywords.tsv. Moment: a unit is placed. Stands on: rows. Jobs: take (one huge unit takes the cell), hold. Why: Devourers eat their small units to make the big ones.
    ('Consume', 'positional stat_multiply', "When I'm placed, an ally beside me in my row may die; if it does, I gain its strength.",
     "K: cheap units in the row; Legion and Rotborn put many small units down", '', 'K', 'a unit is placed', 'take,hold',
     'the stats the card gives up, and the ally that dies', 'the dead ally\'s strength', 'three consumers eat three small units: three huge front units', 'a front unit he can\'t kill with one hit',
     'each: stat 3 ; budget: 1.5', '[{"when": "placed", "do": "eat", "to": "beside"}]'),
    # Devourers. Started from: Duelyst Deathwatch and Monster Train Harvest (acts when a unit dies); changed: allies in my row, +1 stat. Real pairs: the sources column of keywords.tsv. Moment: a unit dies. Stands on: rows and deaths. Jobs: hold, remove. Why: each sacrifice makes the rest stronger. The faction's one stat keyword.
    ('Pyre', 'board_wipe stat_gain', "When an ally in my row dies, I gain +1 stat.",
     "K: allies that die in my row; Rotborn's Rupture, Legion's tokens", '', 'K', 'a unit dies', 'hold,remove',
     'the stats the card gives up', '+1 stat for each ally of my row that dies', 'three in a row grow from each other\'s deaths and the faction\'s sacrifices', 'his kills in my row make my row bigger',
     'each: stat 1 ; times: 2 (Devourers kill their own row allies often) ; budget: 1', '[{"when": "ally_dies_row", "do": "stat", "stat": "str", "n": 1, "to": "me"}]'),
    # Devourers. Started from: Runeterra Obliterate, Magic Exile and Gwent Banish (removed without dying); changed: only what I kill. Real pairs: the sources column of keywords.tsv. Moment: my unit kills. Stands on: deaths and Death effects. Jobs: take, remove (nothing is left behind). NEW RULE. Why: Devourers banish what stands in front of them.
    ('Banish', 'banish positional', "When I kill an enemy, it is banished: its Death effects don't happen.",
     "K: big front strikers; Frostborn and Ascendants kill with big units", "NEW RULE: banished: a unit leaves the board without dying, so nothing that happens at a death happens", 'K', 'my unit kills', 'take,remove',
     'the stats the card gives up', 'his Death effects are lost', 'three banishers kill without leaving Remnants or cards behind', 'what his dying units would leave behind',
     'each: kill 1 ; budget: 0.5', '[{"when": "kills", "do": "banish"}]'),
    # Growers. Started from: Into the Breach Frozen and Monster Train Dazed (can't attack until hit) and Kaptain's idea "units that do stuff when they survive damage"; changed: the unit that hit me can't attack until it is hit. Real pairs: the sources column of keywords.tsv. Moment: a unit is hit and survives. Stands on: attacks. Jobs: hold, remove (a rooted attacker is struck down freely). Why: Growers root the enemies that face them.
    ('Entangle', 'defence_gain immobilize', "When I'm hit and survive, the unit that hit me can't attack until it is hit.",
     "L: big tough units; Bastion's Bulwark pulls hits onto them", '', 'L', 'a unit is hit and survives', 'hold,remove',
     'the stats the card gives up', 'its attacker can\'t attack again until it is hit', 'three tough front units stop three attackers until they are struck', 'his attackers, until he spends a hit on his own unit or mine strikes it',
     'each: action 2 ; times: 0.5 (a unit is hit and survives about every other round) ; budget: 1', '[{"when": "hit", "do": "freeze", "to": "source"}]'),
    # Growers. Started from: Magic Heroic and Runeterra Fated (grow when targeted by my spell); changed: +2 stat, since the moment is rare. Real pairs: the sources column of keywords.tsv. Moment: a spell of mine targets my unit. Stands on: spells. Jobs: take, hold. Why: Growers grow their units with spells; each spell also grows the target. The faction's one stat keyword.
    ('Tend', 'attack_gain strikes_with_defence', "When one of your spells targets me, I gain +2 stat.",
     "L: spells that grow and protect; Arcanists' spells", '', 'L', 'a spell of mine targets my unit', 'take,hold',
     'the stats the card gives up, and a spell aimed at it', '+2 stat for each spell on it', 'three units each targeted once a round gain +6 over three rounds', 'his answers: the unit outgrows them',
     'each: stat 2 ; times: 1 (Growers aim about one spell a round at their units) ; budget: 1', '[{"when": "spell_target", "do": "stat", "stat": "def", "n": 2, "to": "me"}]'),
    # Growers. Started from: Kaptain's ideas "cards that reduce the cost of other cards" and "a faction enhancing cards", and Magic Affinity; changed: when I die, every unit card in hand costs 1 less. Real pairs: the sources column of keywords.tsv. Moment: a unit dies. Stands on: the hand and costs. Jobs: take, remove (big units come sooner). Why: Growers improve their cards in hand.
    ('Seedfall', 'high_cost in_hand_buff', "When I die, each unit card in your hand costs 1 less, never below 1.",
     "L: units that die in the front; Frostborn keeps big units in hand", '', 'L', 'a unit dies', 'take,remove',
     'the stats the card gives up', '1 supply off each unit card in hand', 'three deaths make the big units in hand 3 cheaper', 'his kill brings my next big unit sooner',
     'each: cheaper 2 ; budget: 1', '[{"when": "dies", "do": "hand_cheaper", "n": 1}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
TEST = {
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
