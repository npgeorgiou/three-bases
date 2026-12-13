"""Step 8.3: the keyword pool. Each keyword: name, its home faction, its moment, the jobs of the home faction's plan it does, the synergy it grows from (two concepts), its rule in the game's words,
what it needs and which faction makes it, and NEW RULE when the game lacks a rule. Its signature factions (many cards)
are the factions that have the synergy (synergies.tsv); it is carried a little (a few cards) by every other faction that
has one of its two concepts while the other is among the TOP concepts of its list (lists/, concepts seen in 2+ games,
highest score first). Sources are its real card pairs from synergy_cards.tsv (one per game, up to 4). Change a keyword here, then run this script (writes ../keywords.tsv) and keyword_check.py."""
import csv, collections, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
# keyword, synergy (2 concepts), rule, how factions feed it, NEW RULE, home factions (each chose it as one of its 3), moment, jobs of the home factions' plans (plans.tsv),
# what it pays, what it gets (never more than it pays), what three copies do over three rounds, what the enemy loses that matters;
# the line above each names its real card pairs, the game's thing it stands on, why it was chosen and how it plays.
K = [
    # A. Rooted. Moment: round end. Game thing: dots and front cells, Immobile. Jobs: hold (a guard in a front cell gets harder to remove each round), remove (its defence feeds Bulwark's strikes). Why: A's hold synergy; rooting is its price.
    # Play: R2 a cost-2 guard roots in front-middle, +1 defence at round end, so his cost-2 attacker no longer kills it. R5 three lanes of supply: Immobile costs nothing then, +1 a round is small but adds up. Best answer: banish or a big single hit; or he takes the lane it is not in. 2x2: gains it once, covers 2 front cells.
    ("Rooted", "defence_gain immobilize", "Immobile. At round end, I gain +1 stat.", "A's spells and units that add defence; partners B and L keep units on the front cells it guards", "", "A", "round end", "hold,remove",
     "it can never move, and the stats it pays for", "+1 stat a round", "three guards gain 9 defence in three rounds, one round at a time, and never leave their cells", "his small attackers stop being enough to clear the front cells of that lane"),
    # A. Bulwark. Moment: a unit attacks or strikes. Game thing: strikes and fixed damage. Jobs: take (kills the unit cancelling its dot), remove. Why: A's remove synergy; the defence A stacks becomes damage, so A has a way to kill.
    # Play: R2 a 1|4 Bulwark in front-middle strikes for 4 and kills his cost-2 unit. R5 a 0|9 Bulwark with Rooted strikes for 9 but pays its supply to attack each time. Best answer: he keeps units out of its reach (back rows, Ranged). 2x2: reaches more cells, same strike.
    ("Bulwark", "defence_gain strikes_with_defence", "I strike with my defence instead of my strength, even with 0 strength.", "every card that adds defence, its own and its partners' (L's heals, D's Shield wall)", "NEW RULE: a unit with 0 strength that can attack", "A", "a unit attacks or strikes", "take,remove",
     "its value in the budget; it pays its supply for each attack as usual", "strikes as hard as it is tough, once per attack", "three tough units each kill what faces them once a round, and each attack costs supply", "a tough wall that also kills: his units in reach of it die"),
    # A. Heirloom. Moment: a unit dies. Game thing: the hand. Jobs: take (the next guard is tougher), hold (the dot is filled again by a tougher unit). Why: real cards pass on what a dying unit had to cards waiting in hand.
    # Play: R2 his attack kills a cost-2 guard; the two unit cards in hand gain +1 defence each, the next guard survives his same attack. R5: hand of 3 units, each +1. Best answer: he banishes it (nothing dies) or waits until the hand is empty. 2x2: dies once, gives once.
    ("Heirloom", "friendly_fire in_hand_buff", "When I die, each unit card in your hand gains +1 stat.", "anything that kills its units: the enemy, A's own cards that hit both sides, partner B giving up its units", "NEW RULE: a card in hand keeps what happened to it", "A", "a unit dies", "take,hold",
     "the unit must die first", "+1 defence on each unit card in hand, once", "three deaths give each waiting unit +3 defence", "killing its front units makes the next ones harder to kill"),
    # B. Drowned. Moment: a unit dies. Game thing: dots and front cells. Jobs: take (the cells stay filled), hold (killing its front costs it no dots). Why: B's real kernel: its wipes kill its own units and something is left.
    # Play: R2 a cost-2 unit dies to his attack; a 1|1 Drowned fills its cell and keeps the dot for now. R5 B wipes its own lane; each of its units leaves Drowned, his leave nothing. Best answer: he banishes it, or hits the 1|1 next. 2x2: one 1|1 that fills the same 4 cells, so one more kill clears them all.
    ("Drowned", "board_wipe summon", "When I die, a 1|1 of my shape, with no keywords and no supply, is put where I was.", "B's board wipes and its giving up its own units; partners C and K kill its units with their hits on a whole lane", "NEW RULE: a unit that gives no supply at round start; if a cell it needs is filled, it is not put", "B", "a unit dies", "take,hold",
     "the unit itself, which had to die", "one 1|1 of its shape, with no supply and no keywords", "three dying units leave three 1|1s that keep their cells until killed", "his kill no longer empties the front cell, so the dot stays B's"),
    # B. Tithe. Moment: round end. Game thing: round end. Jobs: hold (the unit that stays grows), remove (it hits harder). Why: real cards grow when their own units die (sacrifice + stat_gain, 7 games).
    # Play: R2 one ally died in its lane: Tithe gains +1. R5 B wiped its own lane, 3 died: +3. Baseline: B's own cards make its units die; plain units almost never do. Best answer: kill the Tithe unit first. 2x2: the same.
    ("Tithe", "sacrifice stat_gain", "At round end, I gain +1 stat for each ally that died in my lane this round.", "every death of its units in the lane: its own sacrifices, the enemy's kills, partner H's hits on its own side", "", "B", "round end", "hold,remove",
     "allies of its own died, and Tithe must still stand at round end", "+1 stat for each ally that died", "three Tithes in a lane each grow by the deaths of that lane, every round", "the units he kills make the one that stays stronger"),
    # B. Bargain. Moment: a card is made cheaper. Game thing: supply per lane. Jobs: take (a big unit lands right after a wipe), remove (the wipe is paid back in the same round). Why: real cards get cheaper as their own die; the discount holds while the state holds, so it never makes a card free.
    # Play: R2 one ally died: a cost-4 Bargain costs 2, placed at once in a 2-supply lane. R5 B wipes its lane: the cost-6 Bargain costs 4 and refills the front; never free. Best answer: he holds back so fewer of B's units are there to die. 2x2: same.
    ("Bargain", "cost_reduction sacrifice", "In a lane where an ally of yours died this round, I cost 2 less.", "its sacrifices and wipes; partners D and F kill or give up units in the same lane; only on cards of cost 4 or more, so it never makes a card free", "NEW RULE: a card's cost depends on the lane it is placed in", "B", "a card is made cheaper", "take,remove",
     "allies of its own had to die in that lane this round", "2 supply off, only in that lane, only this round", "three Bargains after one death each cost 2 less, only into that one lane", "his removal of B's units pays for B's next big unit"),
    # C. Harvest. Moment: a unit is placed. Game thing: draws. Jobs: take (draws the next hit), remove (the next hit clears more). Why: C's best synergy: hits on a whole lane kill, and the kills pay out in cards; a draw once per card, set off by what C makes happen.
    # Play: R2 C's spell killed his cost-1 unit, then a Harvest unit is placed: draw 1. R5 a hit on every enemy kills two, then Harvest: still draw 1. Best answer: he keeps his units alive (tough units). 2x2: same, once.
    ("Harvest", "aoe_damage draw", "When I'm placed, if an enemy died in my lane this round, draw 1.", "C's hits on every enemy unit; partners B, F and K kill in the same lane", "", "C", "a unit is placed", "take,remove",
     "it must be placed after an enemy died in that lane", "one card, once per card", "three Harvests draw 3 cards over three rounds, each needing a kill first", "each of his units that dies to the sweeps gives C a card"),
    # C. Ebb. Moment: a player passes. Game thing: passing, the hand. Jobs: take (placed again in the lane that needs it), hold (taken back before it dies). Why: real cards take their own unit back to play its Place effect again; passing is a moment only this game has.
    # Play: R2 a cost-2 drawing unit: C passes, takes it back, he acts, C places it again and its Place draws. R5 plenty of supply: its Place again each round. Best answer: he answers in that lane after C passes, while it is in hand. 2x2: same.
    ("Ebb", "draw return_from_board", "When you pass, you may take me back to your hand.", "C's units with Place effects that draw or hit; partner I's units that grow in hand", "", "C", "a player passes", "take,hold",
     "its cell, its dot and the supply to place it again", "the unit back in hand, safe, its Place effect ready again", "three Ebbs give three Place effects again each round, each paid again", "his kill misses, and C's Place effects come back"),
    # C. Sweep. Moment: a unit attacks or strikes. Game thing: rows and front cells. Jobs: hold (the front cells he would retake are cleared), remove. Why: C's remove synergy; many hits from one attack.
    # Play: R2 a cost-2 Sweep in front-middle attacks his front-left unit and also strikes his front-middle. R5 a strong Sweep clears all three front cells. Best answer: he keeps one tough unit or leaves the cells beside it empty. 2x2: same attack, more cells in reach.
    ("Sweep", "aoe_damage multi_attack", "When I attack, I also strike each enemy beside the one I attack.", "partner E's guns hurt the front first, so the strikes finish them", "", "C", "a unit attacks or strikes", "hold,remove",
     "its supply for each attack", "up to two more strikes with each attack", "three Sweeps can empty his front row each round, each attack paid", "his units standing side by side are hit together"),
    # D. Duel. Moment: a unit is placed. Game thing: one action per turn, strikes. Jobs: take, remove. Why: D's fight synergy; units grown in hand win the fight.
    # Play: R2 a 3|2 Duel unit placed in front-middle fights his 2|2: both die; with +1 defence from a card in hand, Duel lives and keeps the dot. R5 a grown Duel unit kills his best front unit on arrival. Best answer: he keeps strong units in reach so the fight costs D the unit. 2x2: reaches more enemies to choose from.
    ("Duel", "fight_enemy in_hand_buff", "When I'm placed, I and an enemy I can reach strike each other.", "D's cards that grow units in hand; partners B, H and J leave enemies weakened first", "", "D", "a unit is placed", "take,remove",
     "it takes the enemy's strike too", "one strike without paying an attack", "three Duels remove three front units over three rounds, each placement paid", "his front unit is struck the turn D's unit arrives, before he can act"),
    # D. Rally. Moment: a base changes owner. Game thing: bases changing owner, supply per lane. Jobs: take, hold, remove. Why: real cards turn a kill into resources; here taking the base is the win D works for.
    # Play: baseline: a lane changes owner for one player about once every three rounds, so each time must count. R2 D's attack takes lane 1's base: lane 1 gains 3, a cost-3 unit is placed at once to hold it. R5 he takes it back, D takes it again: +3 pays the next attack. Best answer: he lets D hold it and plays elsewhere. 2x2: the same.
    ("Rally", "attack_now base_resource_gain", "When my lane's base becomes yours, my lane gains 3 supply, up to 12.", "D's attacks that take the base; partners H, J and K empty the cells that cancel D's dots", "", "D", "a base changes owner", "take,hold,remove",
     "D must take the base each time", "3 lane supply each time, never above 12", "three Rallies give 9 supply each time the base is taken, never above 12", "taking D's lane back only lets D pay for more"),
    # D. Shield wall (Tagma's keyword). Moment: a unit is hit and survives. Game thing: rows. Jobs: take (shielded front units take a base early), hold. Why: D's units stand together and live through the enemy's answer.
    # Play: R2 a cost-2 Shield wall and any ally beside it in the front row: the ally has +1 defence, his 2-strength attacker no longer kills it. R5 a row of three: the middle one has +2. Best answer: kill one end first, the bonus goes. 2x2: beside two cells of a row, gets the bonus from each neighbour.
    ("Shield wall", "defence_gain shield", "Allies beside me in my row have +1 defence.", "D's units placed in rows; partners L and I add defence to the same units", "", "D", "a unit is hit and survives", "take,hold",
     "its allies must stand beside it, in one row", "+1 defence on each ally beside it, while they stand there", "three in a row give the middle one +2 and the ends +1, while they stand", "his attacks on one unit in the row need one more strength"),
    # E. Salvo. Moment: a unit is placed. Game thing: reach, strikes and fixed damage. Jobs: take, remove. Why: E's take synergy; damage when placed (Kaptain's idea: units that deal damage on placement).
    # Play: R2 a 2|1 Salvo in the back row hits his front unit in its column for 2. R5 a 5-strength Salvo kills a big front unit and stays as a gun. Best answer: he leaves the column empty, or kills the gun later. 2x2: faces two columns; it hits the one enemy facing it, as every unit does.
    ("Salvo", "attack_now damage", "When I'm placed, the enemy facing me takes damage equal to my strength.", "E's cards that grow units in hand; partners A and I give strength", "", "E", "a unit is placed", "take,remove",
     "its strength comes from its budget", "one hit when placed, with no attack paid", "three Salvos remove three front units, one per card", "the unit cancelling E's dot is hit before he can move it"),
    # E. Counterfire. Moment: a base changes owner. Game thing: bases changing owner. Jobs: hold (answers when he takes the base), remove. Why: E's hold synergy: stop the attacker.
    # Play: R2 he takes lane 1's base; a 2-strength Counterfire in the back row hits the unit facing it for 2 and it can't attack this round. R5 each time he takes the base. Best answer: he takes it with a unit not facing it, or a tough one. 2x2: the same.
    ("Counterfire", "cant_attack damage", "When my lane's base becomes the enemy's, the enemy facing me takes damage equal to my strength.", "partners A and L hold the front so the guns live", "", "E", "a base changes owner", "hold,remove",
     "it acts only when E loses the base", "one hit each time", "three Counterfires make taking E's lane cost him units each time", "taking E's base costs him the unit that did it"),
    # E. Stoked. Moment: a card is drawn. Game thing: draws, the hand. Jobs: take (the gun arrives bigger), hold (Counterfire hits with its strength), remove (Salvo hits with it). Why: E's guns grow in hand and act when placed (attack_now + in_hand_buff).
    # Play: R2 a cost-3 gun in hand: two draws at round start, +2 strength before it is placed. R5 kept 3 rounds in hand: +6. Best answer: he kills it when placed, before it shoots twice. 2x2: the same.
    ("Stoked", "attack_now in_hand_buff", "When you draw me, I gain +2 stat.", "every draw: the 2 of each round, partner C's and F's draws", "NEW RULE: a card in hand keeps what happened to it", "E", "a card is drawn", "take,hold,remove",
     "it must be drawn, not in the starting hand", "+2 stat once per card", "three Stoked cards drawn over three rounds each arrive with +2", "E's guns arrive bigger than their cost"),
    # F. Second Wind. Moment: carry-over is gained. Game thing: carry-over, one move and one attack per round. Jobs: take, hold (it can move back to a cell it must keep), remove. Why: F acts again and again (free_play + repeat_trigger); Kaptain's keyword.
    # Play: R2 a 2|2 Second Wind attacks; partner L places a Spring unit, carry-over gains 1: it can move and attack again. At round end carry-over gains too, but the round is over. Baseline: carry-over is full from about round 5, and a full carry-over gains nothing, so late it fires only after carry-over was spent. Best answer: kill it after its first attack. 2x2: the same.
    ("Second Wind", "free_play repeat_trigger", "When your carry-over gains supply, I can move and attack again this round.", "Spring units and cards that give carry-over during the round; partner B and the Strikes at once faction", "NEW RULE: a unit that can move and attack again in the same round", "F", "carry-over is gained", "take,hold,remove",
     "carry-over must gain during the round, and each new move and attack is paid as usual", "its move and attack back, each time", "three Second Winds act again with every carry-over gained during the round", "his units face a second attack in the same round"),
    # F. Encore. Moment: a spell of mine targets my unit. Game thing: spells, Place. Jobs: take, remove. Why: F repeats effects (high_cost + repeat_trigger).
    # Play: R2 a cost-2 unit whose Place makes a card; a cost-1 spell on it makes another. R5 a cost-6 unit's big Place happens again with each spell on it. Best answer: he kills it before the spell. 2x2: the same.
    ("Encore", "high_cost repeat_trigger", "When one of your spells targets me, my Place effect happens again.", "F's spells; partners C and G cast spells on their own units", "", "F", "a spell of mine targets my unit", "take,remove",
     "a spell must be paid and aimed at it", "its Place effect again, each time", "three Encores turn every spell on them into a second Place", "his one action meets two effects"),
    # F. Hush. Moment: a unit is placed. Game thing: rows, keywords on the board. Jobs: hold, remove. Why: F's remove synergy, silence.
    # Play: R2 Hush placed facing his Rooted guard: it loses its keywords. R5 facing a big unit: it keeps its stats, loses its text. Best answer: he plays plain units. 2x2: the same.
    ("Hush", "repeat_trigger silence", "When I'm placed, the enemy facing me loses all its keywords and text.", "F's Encore repeats it; partners C and I leave the enemy's big units bare", "NEW RULE: a unit loses its keywords and text", "F", "a unit is placed", "hold,remove",
     "its budget value", "one unit's text gone for good, once per card", "three Hushes strip three units", "the keyword his unit was built for"),
    # G. Devour. Moment: a unit is placed. Game thing: cells. Jobs: take, remove. Why: G eats its own small units to grow one.
    # Play: R2 a cost-2 Devour is placed on a cost-1 ally in front-middle: it dies, Devour gains its strength and keeps the cell. R5 a cost-6 Devour on a grown ally. Best answer: kill the small units first. 2x2: placed over a small ally, covers its cell and more.
    ("Devour", "positional sacrifice", "You may place me over allies; they die and I gain their strength.", "G's small units; partners B and F leave units worth eating", "NEW RULE: a unit placed over an ally of its own", "G", "a unit is placed", "take,remove",
     "an ally of its own", "that ally's strength and its cell", "three Devours make three big units out of three small ones", "his front faces one big unit where two small ones stood"),
    # G. Kin. Moment: round end. Game thing: rows. Jobs: take, hold. Why: G's units side by side grow together (buff + positional).
    # Play: R2 two cost-2 Kin side by side in the front row: at round end each gains +1 defence. R5 three in a row: the middle one gives two. Best answer: kill one before round end. 2x2: beside more cells.
    ("Kin", "buff positional", "At round end, each ally beside me in my row gains +1 stat.", "G's units placed in rows; partners H and I grow units in the same row", "", "G", "round end", "take,hold",
     "allies must stand beside it in one row", "+1 stat to each, every round", "three Kins in a row add 4 stat every round", "his attacks fall further behind each round"),
    # G. Regrow. Moment: a unit returns to hand. Game thing: the hand. Jobs: hold (saved from death), remove. Why: G takes units back and grows them in hand.
    # Play: R2 a cost-2 Regrow threatened: a card sends it back, +2 strength, placed again. R5 back twice: +4. Best answer: kill it in one action. 2x2: the same.
    ("Regrow", "in_hand_buff return_from_board", "Each time I go back to your hand, I gain +2 stat.", "G's and partner J's cards that take units back to hand", "NEW RULE: a card in hand keeps what happened to it", "G", "a unit returns to hand", "hold,remove",
     "it leaves the board and is paid again", "+2 strength each time", "three Regrows come back 2 stronger each time", "his kill misses and the unit comes back stronger"),
    # H. Scarred. Moment: a unit is hit and survives. Game thing: strikes and fixed damage. Jobs: take, hold. Why: H's units grow from wounds that heals let them survive (Kaptain's idea: units that gain when they survive damage).
    # Play: R2 his attack fails to kill a 1|4 Scarred: +1 strength. R5 H's own small hits on both sides grow it twice more. Best answer: one big hit kills it. 2x2: the same.
    ("Scarred", "heal permanent_growth", "When I'm hit and survive, I gain +1 stat.", "H's own hits on both sides; partners B and L heal it", "", "H", "a unit is hit and survives", "take,hold",
     "it must be hit and live", "+1 strength each time", "three Scarred grow with every small hit", "his small hits make H's units stronger"),
    # H. Salve. Moment: round end. Game thing: round end. Jobs: hold, remove (healed units attack again next round). Why: H's hold synergy.
    # Play: R2 a 2|4 Salve took 3 from his attack and H's own hit: whole again at round end. R5 the same. Best answer: kill it within one round. 2x2: the same.
    ("Salve", "aoe_damage heal", "At round end, I heal 2 damage.", "H's hits on both sides; partner L's heals", "", "H", "round end", "hold,remove",
     "it must stand at round end", "2 lost defence back, every round", "three Salves undo 6 damage a round", "damage that did not kill is lost"),
    # H. Bloodletting. Moment: a unit is placed. Game thing: strikes and fixed damage. Jobs: take, remove. Why: H hurts both sides (Kaptain's idea: placed, deal damage to friend and enemy).
    # Play: R2 a 2|3 in front-middle deals 2 to his three front units and to its allies beside it. R5 a 5-strength clears his front. Best answer: he keeps units away from its cell. 2x2: touches more units on both sides.
    ("Bloodletting", "destroy friendly_fire", "When I'm placed, each enemy I can reach and each ally adjacent to me takes damage equal to my strength.", "H's Scarred and Salve units gain from the hit; partners B and L", "", "H", "a unit is placed", "take,remove",
     "its own allies are hurt too", "damage on every touching unit, once per card", "three Bloodlettings clear three front rows over three rounds", "his units beside H's front die with H's small ones"),
    # I. Shed. Moment: a unit dies. Game thing: dots and front cells. Jobs: take, hold. Why: I's units live through death by shedding their skin.
    # Play: R2 a 2|2 Shed is killed: it stays as 0|1. R5 a 4|4 grown by Molt is killed: stays 0|1, then Molt grows it again. Best answer: hit it twice. 2x2: the same.
    ("Shed", "cheat_death sacrifice", "When I would die, I lose all my strength and stay with 1 defence instead; with no strength, I die.", "I's and partner K's cards that give strength back", "", "I", "a unit dies", "take,hold",
     "all its strength each time", "one more life each time it has strength", "three Shed units each need two kills, more if they grow again", "each removal of his needs two actions"),
    # I. Molt. Moment: round end. Game thing: round end, strikes. Jobs: hold, remove. Why: I's units grow from acting (attack_gain + attack_now).
    # Play: R2 a cost-2 Molt attacks (pays 2): +1 at round end. R5 attacks each round: +1 each. Baseline: units attack 12 to 28 times a game, so it grows about once every other round unless I pays for it. Best answer: kill it before it attacks. 2x2: the same.
    ("Molt", "attack_gain attack_now", "At round end, I gain +1 stat if I attacked this round.", "I's cards that let units attack at once; partners B, C and K", "", "I", "round end", "hold,remove",
     "it must pay its supply to attack that round", "+1 stat each round it attacked", "three Molts grow by 1 each round they each pay to attack", "his units in its reach are attacked to make it grow"),
    # I. Lunge. Moment: a unit moves. Game thing: moving. Jobs: take, remove. Why: I's units move and then attack at once.
    # Play: R2 a cost-2 moves into front-middle, attacks for free. R5 a big unit moves and attacks paying only the move. Best answer: he keeps the cell it moves into covered. 2x2: the same.
    ("Lunge", "attack_now movement", "After I move, my next attack this round costs nothing.", "I's and partner K's cards that move units", "", "I", "a unit moves", "take,remove",
     "it pays the move", "one free attack, after a move", "three Lunges each attack free after moving, once a round", "his units can be reached by a unit that moved this round"),
    # J. Gust. Moment: a unit is placed. Game thing: the hand, supply. Jobs: take, remove. Why: J sends enemy units back to hand.
    # Play: R2 a cost-3 Gust sends his cost-2 unit back to hand. R5 a cost-6 Gust sends back a cost-5. Best answer: he places cheap units. 2x2: the same.
    ("Gust", "bounce_enemy movement", "When I'm placed, the enemy facing me goes back to the enemy's hand if its supply is lower than mine.", "J's moves put it facing the right unit; partners A and L hold the cell after", "", "J", "a unit is placed", "take,remove",
     "its supply must be higher than the target's", "his unit back in hand, once per card", "three Gusts make him pay three units twice", "the supply he spent on that unit"),
    # J. Drift. Moment: a base changes owner. Game thing: bases changing owner, supply per lane. Jobs: take, hold. Why: J takes its own units back and the lane gains supply.
    # Play: R2 he takes lane 1's base: a cost-2 Drift goes back to hand, lane 1 gains 2, Drift is placed again in another lane. R5 the same. Best answer: he takes the base without letting Drift escape (kills it first). 2x2: the same.
    ("Drift", "base_resource_gain return_from_board", "When my lane's base becomes the enemy's, I go back to your hand and my lane gains 2 supply, up to 12.", "J's Place effects happen again; partners A and H", "", "J", "a base changes owner", "take,hold",
     "it leaves the board and must be paid again", "the card back and 2 lane supply each time", "three Drifts come back each time bases are lost", "his kill on that unit"),
    # J. Lock. Moment: a unit attacks or strikes. Game thing: columns, reach. Jobs: hold, remove. Why: J locks enemy units so they can't attack.
    # Play: R2 a cost-2 Lock faces his front unit; it can't attack. R5 the same, one unit. Best answer: kill the Lock with another unit. 2x2: faces two columns.
    ("Lock", "disable positional", "While I'm in the front row, the enemy facing me can't attack.", "partners D and K take the base while the unit facing J is locked", "", "J", "a unit attacks or strikes", "hold,remove",
     "its budget value", "one enemy that can't attack while J's unit faces it", "three Locks stop three enemy units", "the attacks of the unit facing it"),
    # K. Quick. Moment: a unit attacks or strikes. Game thing: one action per turn. Jobs: take, remove. Why: K's units attack the round they arrive.
    # Play: R2 a cost-2 Quick attacks free the round it is placed. R5 the same. Best answer: he keeps his front tough. 2x2: the same.
    ("Quick", "haste summon", "My attack in the round I'm placed costs nothing.", "partners B and C weaken his front first", "", "K", "a unit attacks or strikes", "take,remove",
     "it must attack the round it is placed", "one attack free", "three Quicks attack free three times", "his front is hit the round K places"),
    # K. Surge. Moment: a base changes owner. Game thing: bases changing owner, moving. Jobs: take, hold. Why: K takes a base and moves on at once (haste + movement).
    # Play: R2 K takes lane 1's base: Surge moves free to the cell facing his weakest unit, ready to attack next turn. R5 each base taken moves it again, setting off Pounce. Best answer: he takes the base back. 2x2: the same.
    ("Surge", "haste movement", "When my lane's base becomes yours on your turn, I may move for free.", "K's attacks take the base; partner I's moving units", "", "K", "a base changes owner", "take,hold",
     "K must take the base each time", "one free move each time", "three Surges reshape the lane each time the base is taken", "his units can't stay out of K's reach"),
    # K. Pounce. Moment: a unit moves. Game thing: moving. Jobs: hold, remove. Why: K's units move and hit.
    # Play: R2 a 2|2 moves into front-middle: each enemy touching it takes 2. R5 a Surge move sets it off for free. Best answer: he spreads units. 2x2: touches more.
    ("Pounce", "movement ping", "When I move to another cell, each enemy I can reach takes damage equal to my strength.", "K's and partner I's cards that move units", "", "K", "a unit moves", "hold,remove",
     "it pays the move", "damage on each touching enemy, each move", "three Pounces deal damage with every move", "his units near K's moving units"),
    # L. Overflow. Moment: my unit kills. Game thing: rows. Jobs: take, remove. Why: L's excess damage hits behind (Kaptain's idea: ricochet).
    # Play: R2 a 4|2 kills his 2|2; 2 more hits the unit behind it. R5 the same. Best answer: he keeps his rows apart. 2x2: the same.
    ("Overflow", "defence_gain excess_damage", "When my strike kills an enemy, the rest of the strike hits the enemy behind it.", "partners A and J weaken his front", "", "L", "my unit kills", "take,remove",
     "its strength", "the rest of the strike on the unit behind, once per kill", "three Overflows reach his back row three times", "his back row is not safe behind the front"),
    # L. Spring. Moment: carry-over is gained. Game thing: carry-over. Jobs: take (supply for any lane), hold. Why: L's cards play for free and gain resources (free_play + resource_gain, 4 games); Kaptain's keyword.
    # Play: R2 a cost-2 Spring placed: carry-over gains 1, paid into another lane this round. Late carry-over is full (baseline), so it gains nothing unless carry-over was spent. Best answer: none on placing; he kills it later. 2x2: the same.
    ("Spring", "free_play resource_gain", "When I'm placed, your carry-over gains 1, up to 5.", "L's units; partners with Second Wind act again", "", "L", "carry-over is gained", "take,hold",
     "its card", "1 carry-over each placement", "three Springs give 3 carry-over over their placings, never above 5", "L's supply reaches the lane that needs it"),
    # L. Blessed. Moment: a spell of mine targets my unit. Game thing: spells. Jobs: hold, remove (protected units keep removing). Why: L mends its units with its spells (defence_gain + heal).
    # Play: R2 his attack leaves a 2|4 Blessed at 1; L's cost-1 spell on it gives its effect and heals it whole. R5 every spell on it. Best answer: kill it in one action. 2x2: the same.
    ("Blessed", "defence_gain heal", "When one of your spells targets me, I heal all damage.", "L's spells; partners A and D cast on their units", "", "L", "a spell of mine targets my unit", "hold,remove",
     "a spell must be aimed at it", "all its lost defence back, each time", "three Blessed are made whole by every spell aimed at them", "damage that did not kill is lost when L casts on the unit"),
]

# a faction a keyword is not for: it neither has it as signature nor carries it (the faction already has a keyword with nearly the same result)
NOT = {
    'Sweep': 'E',     # E has Salvo and Counterfire: it would carry 3 hits
    'Drowned': 'I',   # I has Shed: both keep a dying unit's cells with a weak body
    'Kin': 'IL',      # I has Molt and L has Vigil: both grow units at round end, so Kin is G's only
    'Rooted': 'L',    # L has Vigil: a unit that grows each round end
    'Lunge': 'K',     # K has Pounce: a move that sets off a hit
    'Duel': 'E',      # E has Salvo: placed, hits the enemy at once
    'Salvo': 'H',     # H has Bloodletting: placed, hurts what it touches
    'Blessed': 'G',   # G has Salve: heals all damage
    'Drift': 'G',     # G has Regrow: a unit going back to hand
    'Rally': 'J',     # J has Drift: its lane gains supply when the base changes owner
}
# "+1 stat": strength or defence for each faction that carries it, by its plan (plans.tsv): defence where it holds, strength where it removes
STAT = {
    'Rooted': 'A defence, D defence',
    'Heirloom': 'A defence',
    'Stoked': 'D strength, E strength',
    'Kin': 'G strength, K strength',
    'Regrow': 'A defence, D strength, E strength, G strength',
    'Scarred': 'H strength',
    'Tithe': 'B strength, L defence',
    'Molt': 'D strength, I strength',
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
w.writerow(['keyword', 'rule', 'synergy', 'home', 'moment', 'jobs', 'signature', 'a_little', 'partners_carrying', 'how_factions_feed_it', 'sources', 'new_rule', 'not_for', 'pays', 'gets', 'three_copies', 'enemy_loses', 'stat'])
for name, pair, rule, feed, new, home, moment, jobs, pays, gets, three, loses in K:
    k = tuple(sorted(pair.split())); sig = ''.join(sorted(syn[k] - set(NOT.get(name, ''))))
    assert sig, name
    little = ''.join(L for L in sorted(F) if L not in sig and L not in NOT.get(name, '') and fits(L, *k))
    car = ''.join(sorted(sig + little))
    pc = [f"{a}{b} {part[a+b]}" for i, a in enumerate(car) for b in car[i+1:] if a+b in part]
    by = collections.OrderedDict()
    for r in src[k]:
        if r['game'] not in by: by[r['game']] = f"{r['game']}: {r['card_1']} -> {r['card_2']}"
    w.writerow([name, rule, f"{k[0]} + {k[1]}", home, moment, jobs, sig, little, ', '.join(pc), feed, ' | '.join(list(by.values())[:4]), new, NOT.get(name, ''), pays, gets, three, loses, STAT.get(name, '')])
