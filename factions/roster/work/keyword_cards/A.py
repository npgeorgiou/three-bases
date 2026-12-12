"""Holds the ground: the cards of its keywords (step 8.5). Read by ../keyword_cards_make.py."""
IN_HAND = 'NEW RULE: a card in hand changes (gains defence)'
# name, cost, size, text, when, what, whom, point, src, rule
add('Rooted', [
    ('Terrace Seedling', 1, C1, 'Rooted.', '', '', '', 'Holds a front dot from round 1 and outgrows the cheap units sent at it.', 'faeria: Devouring Plant', ''),
    ('Thornhedge', 2, C2, 'Rooted. When I survive a strike, the striker takes damage equal to half my defence, rounded down.', 'struck and survive', 'damage', 'the striker', 'The longer it grows, the more each attack on it costs: strike it early or leave it.', 'faeria: Wild Avenger', ''),
    ('Graft Keeper', 2, C1, 'Rooted. Place: an ally with Rooted around me gains defence equal to my supply.', 'place', 'defence', 'ally with Rooted around me', 'Saves the wall placed last turn before the enemy can kill it.', 'duelyst: Cosmic Flesh', ''),
    ('Bastion Archer', 3, C1, 'Rooted. Ranged. I have +1 strength for every 3 defence I have.', 'while', 'strength by defence', 'me', 'A back-row gun out of melee reach that hits harder every round it is left alone.', 'duelyst: Divine Bond', ''),
    ('Harvest Warden', 3, C1, 'Rooted. At each round start, if no enemy unit faces me, my lane gains supply equal to half my supply, rounded up (up to 12).', 'round start', 'supply', 'my lane', 'Stand where he has no unit: he must spend to face it, or the lane grows rich.', 'own', ''),
    ('Stone Steward', 3, C2, 'Rooted. Place: if the enemy holds my lane\'s base, I gain defence equal to my supply.', 'place', 'defence', 'me', 'Arrives tough enough to take back a lost lane and stay there.', 'own', ''),
    ('Seed Keeper', 4, C1, 'Rooted. Place: each unit card with Rooted in your hand gains defence equal to half my supply, rounded up.', 'place', 'defence in hand', 'cards with Rooted in hand', 'Play it before your walls: they arrive tougher.', 'faeria: Court Jester', IN_HAND),
    ('Living Wall', 4, C3, 'Rooted. Enemy cards can\'t move the allies in my row or return them to hand.', 'while', 'protection from moves', 'allies in my row', 'Anchors a whole row against pushes and sends.', 'duelyst: Lady Locke', ''),
    ('Orchard Matron', 5, C4, 'Rooted. When an ally with Rooted in my lane dies, I gain its defence.', 'ally dies', 'defence', 'me', 'The walls left standing take the strength of the fallen ones.', 'own', ''),
    ('Terrace Elder', 5, C1, 'Rooted. At each round start, every other ally with Rooted around me gains defence equal to half my supply, rounded up.', 'round start', 'defence', 'allies with Rooted around me', 'The centre of a block of walls: every wall beside it grows twice.', 'own', ''),
    ('Granite Ox', 6, C4, 'Rooted. Place: I gain +0|+2 for each other ally with Rooted in my lane.', 'place', 'defence by count', 'me', 'Cashes in the walls the cheaper cards planted.', 'own', ''),
    ('Wall Breaker', 6, C3, 'Rooted. I strike with my defence instead of my strength.', 'while', 'strike with defence', 'me', 'A wall that grew for rounds hits with all of it.', 'gwent: Living Armor', ''),
])
add('Guard', [
    ('Field Sentinel', 1, C1, 'Guard.', '', '', '', 'In round 1 it keeps the first attacks off the dot units beside it.', 'faeria: Shamanic Dance', ''),
    ('Bell Ringer', 1, C1, 'Guard. Immobile.', '', '', '', 'A cheap tough unit that never leaves its cell and takes the hits meant for the others.', 'duelyst: Golden Justicar', ''),
    ('Hedge Shield', 2, C1, 'Guard. When I survive a strike, I gain defence equal to half the damage, rounded up.', 'struck and survive', 'defence', 'me', 'Draws every hit in the lane and outlasts them.', 'faeria: Wild Avenger', ''),
    ('Watch Tower', 2, C1, 'Guard. Ranged.', '', '', '', 'In the back row it takes the enemy guns\' shots and shoots back.', 'own', ''),
    ('Riposte Warden', 3, C1, 'Guard. When I survive a strike, I strike the striker.', 'struck and survive', 'strike', 'the striker', 'Every hit it takes for the others costs the enemy a hit back.', 'runeterra: Riposte', ''),
    ('Shield Bearer', 3, C2, 'Guard. Place: every ally around me restores all its lost shields.', 'place', 'heal', 'allies around me', 'Comes after the hits: heals the front and takes the next ones.', 'duelyst: Circle of Life', ''),
    ('Rampart Ox', 4, C4, 'Guard. I have +1 strength for each enemy unit that could strike me.', 'while', 'strength by count', 'me', 'The more he masses against it, the harder it hits back.', 'own', ''),
    ('Gate Heir', 4, C1, 'Guard. When I die, the cheapest unit card with Guard in your hand gains defence equal to my supply.', 'death', 'defence in hand', 'cheapest card with Guard in hand', 'Each guard that falls makes the next one tougher.', 'faeria: Monkey Genius', IN_HAND),
    ('Phalanx Elder', 5, C2, 'Guard. Allies with Guard around me have +2 defence.', 'while', 'defence', 'allies with Guard around me', 'Two guards side by side hold a whole front row.', 'gwent: Necromancer\'s Tome', ''),
    ('Gate Chorus', 5, C3, 'Guard. When I die, every ally in my lane restores all its lost shields.', 'death', 'heal', 'allies in my lane', 'When the guard finally falls, the units it covered are whole again.', 'runeterra: Garen', ''),
    ('Iron Abbot', 6, C4, 'Guard. Place: every other ally in my lane gains +0|+1 for each enemy unit that could strike me.', 'place', 'defence by count', 'allies in my lane', 'Pays off a lane the enemy has crowded.', 'own', ''),
    ('Terrace Bulwark', 6, C4, 'Guard. When I survive a strike, every other ally in my lane gains +1 strength.', 'struck and survive', 'strength', 'allies in my lane', 'Each hit it takes for the lane arms the units behind it.', 'faeria: Unlikely Hero', ''),
])
add('Rally', [
    ('Row Hand', 1, C1, 'Rally.', '', '', '', 'The cheap first piece of a front row.', 'gwent: Lyrian Scytheman', ''),
    ('Field Herald', 1, C1, 'Rally. When an ally is placed in my row, it gains +1|+0.', 'ally placed', 'strength', 'that ally', 'Place it first: every later unit of the row arrives stronger.', 'own', ''),
    ('Furrow Caller', 2, C1, 'Rally. Place: put a unit card with Rally from your deck into your hand.', 'place', 'search deck', 'card with Rally', 'Finds the next piece of the row.', 'duelyst: Nekomata', ''),
    ('Harvest Drummer', 2, C1, 'Rally. When an ally in my row dies, every other ally in my row gains +1|+1.', 'ally dies', 'stat gain', 'allies in my row', 'A row that grows when the enemy breaks into it.', 'gwent: Uprising', ''),
    ('Terrace Standard', 3, C1, 'Rally. While my row is full, allies in my row have +1 defence.', 'while', 'defence', 'allies in my row', 'Fill the row and every unit in it holds longer.', 'own', ''),
    ('Twin Flail', 3, C1, 'Rally. While my row is full, my attacks strike twice.', 'while', 'strike twice', 'me', 'Fill the row and it kills two units a round.', 'own', ''),
    ('Shieldwall Sergeant', 4, C2, 'Rally. Place: every ally in my row that is Immobile gains +0|+2.', 'place', 'defence', 'Immobile allies in my row', 'Joins the Rooted walls: the row that can\'t move gets tougher still.', 'faeria: Shamanic Dance', ''),
    ('Reaping Line', 4, C3, 'Rally. When I attack, every other ally in my row that could strike the same enemy unit strikes it too.', 'attack', 'strike', 'allies in my row', 'A full row kills a big unit in one action.', 'runeterra: Garen\'s Judgment', ''),
    ('Gleaner Captain', 5, C1, 'Rally. Place: if every cell of my row is taken, draw a card.', 'place', 'draw', 'you', 'Rewards finishing the row before it arrives.', 'own', ''),
    ('Terrace Marshal', 5, C2, 'Rally. When an enemy unit is placed facing my row, I strike it.', 'enemy placed', 'strike', 'that enemy unit', 'Makes it costly to cancel the row\'s dots.', 'own', ''),
    ('Banner Bull', 6, C4, 'Rally. I have +1|+1 for each other ally in my lane.', 'while', 'stats by count', 'me', 'The finish of a full lane.', 'own', ''),
    ('Harvest King', 6, C3, 'Rally. Place: every other ally in my row strikes the enemy unit facing it.', 'place', 'strike', 'allies in my row', 'The whole row hits at once the turn it is finished.', 'runeterra: Garen\'s Judgment', ''),
])
add('Mend', [
    ('Healing Moss', 1, C1, 'Mend.', '', '', '', 'A front unit the enemy must kill in one round or start again.', 'duelyst: Suntide Maiden', ''),
    ('Sap Drinker', 2, C1, 'Mend. Each time I restore lost shields, I gain strength equal to half the shields restored, rounded up.', 'heal', 'strength', 'me', 'Hurt it but leave it alive, and it comes back stronger.', 'duelyst: Excelsious', ''),
    ('Wound Dresser', 2, C1, 'Mend. Place: an ally around me restores all its lost shields.', 'place', 'heal', 'ally around me', 'Saves the hurt front unit before he finishes it.', 'duelyst: Circle of Life', ''),
    ('Bark Hide', 3, C2, 'Mend. While I have lost shields, I have +2 strength.', 'while', 'strength when hurt', 'me', 'Hurt but alive, it hits back before it heals.', 'faeria: Unlikely Hero', ''),
    ('Terrace Leech', 3, C1, 'Mend. When I strike, I restore lost shields equal to half the damage I deal, rounded up.', 'strike', 'heal', 'me', 'Attacking keeps it whole between round starts.', 'runeterra: Vladimir', ''),
    ('Moss Wall', 3, C3, 'Mend. Immobile.', '', '', '', 'A wide cheap wall that must be killed in one round.', 'duelyst: Moebius', ''),
    ('Herbalist', 4, C1, 'Mend. When an ally with Mend in my lane restores lost shields, it gains +1 strength.', 'heal', 'strength', 'allies with Mend in my lane', 'Every healing wall in the lane hits harder each round.', 'duelyst: Excelsious', ''),
    ('Burden Ox', 4, C2, 'Guard. Mend.', '', '', '', 'Takes the lane\'s hits all round and is whole at the next round start: neither keyword alone does that.', 'own', ''),
    ('Dew Priest', 5, C1, 'Mend. Place: every ally in my lane restores all its lost shields.', 'place', 'heal', 'allies in my lane', 'Undoes a round of the enemy\'s hits in one action.', 'runeterra: Garen', ''),
    ('Feast Table', 5, C3, 'Mend. Each time I restore lost shields, every other ally in my row gains +0|+1.', 'heal', 'defence', 'allies in my row', 'A hurt table feeds the row beside it.', 'own', ''),
    ('Great Sap Tree', 6, C4, 'Mend. Each time I restore lost shields, every enemy unit I could strike takes damage equal to the shields restored.', 'heal', 'damage', 'enemies in reach', 'The more he hurt it, the harder it answers at round start.', 'duelyst: Excelsious', ''),
    ('Elder Sapling', 6, C3, 'Mend. At each round start, every other ally in my lane restores all its lost shields.', 'round start', 'heal', 'allies in my lane', 'The finish of a lane that can\'t be worn down.', 'runeterra: Garen', ''),
])
