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
    ("Rooted", "defence_gain immobilize", "Immobile. At round end, if I'm in the front row, I gain +1 defence.", "A's spells and units that add defence; partners B and L keep units on the front cells it guards", "", "A", "round end", "hold,remove",
     "it can never move, and the stats it pays for", "+1 defence a round, only while it stands in the front row", "three guards gain 9 defence in three rounds, one round at a time, and never leave their cells", "his small attackers stop being enough to clear the front cells of that lane"),
    # A. Bulwark. Moment: a unit attacks or strikes. Game thing: strikes and fixed damage. Jobs: take (kills the unit cancelling its dot), remove. Why: A's remove synergy; the defence A stacks becomes damage, so A has a way to kill.
    # Play: R2 a 1|4 Bulwark in front-middle strikes for 4 and kills his cost-2 unit. R5 a 0|9 Bulwark with Rooted strikes for 9 but pays its supply to attack each time. Best answer: he keeps units out of its reach (back rows, Ranged). 2x2: reaches more cells, same strike.
    ("Bulwark", "defence_gain strikes_with_defence", "I strike with my defence instead of my strength.", "every card that adds defence, its own and its partners' (L's shields and heals, D's defence)", "", "A", "a unit attacks or strikes", "take,remove",
     "its value in the budget; it pays its supply for each attack as usual", "strikes as hard as it is tough, once per attack", "three tough units each kill what faces them once a round, and each attack costs supply", "a tough wall that also kills: his units in reach of it die"),
    # A. Heirloom. Moment: a unit dies. Game thing: the hand. Jobs: take (the next guard is tougher), hold (the dot is filled again by a tougher unit). Why: real cards pass on what a dying unit had to cards waiting in hand.
    # Play: R2 his attack kills a cost-2 guard; the two unit cards in hand gain +1 defence each, the next guard survives his same attack. R5: hand of 3 units, each +1. Best answer: he banishes it (nothing dies) or waits until the hand is empty. 2x2: dies once, gives once.
    ("Heirloom", "friendly_fire in_hand_buff", "When I die, each unit card in your hand gains +1 defence.", "anything that kills its units: the enemy, A's own cards that hit both sides, partner B giving up its units", "", "A", "a unit dies", "take,hold",
     "the unit must die first", "+1 defence on each unit card in hand, once", "three deaths give each waiting unit +3 defence", "killing its front units makes the next ones harder to kill"),
    # B. Drowned. Moment: a unit dies. Game thing: dots and front cells. Jobs: take (the cells stay filled), hold (killing its front costs it no dots). Why: B's real kernel: its wipes kill its own units and something is left.
    # Play: R2 a cost-2 unit dies to his attack; a 1|1 Drowned fills its cell and keeps the dot for now. R5 B wipes its own lane; each of its units leaves Drowned, his leave nothing. Best answer: he banishes it, or hits the 1|1 next. 2x2: 4 Drowned, one per cell, each 1|1 with no supply.
    ("Drowned", "board_wipe summon", "When I die, a 1|1 Drowned that gives no supply is put in each of my cells.", "B's board wipes and its giving up its own units; partners C and K kill its units with their hits on a whole lane", "NEW RULE: a unit that gives no supply at round start", "B", "a unit dies", "take,hold",
     "the unit itself, which had to die", "a 1|1 in each cell it filled, with no supply", "three dying units leave three to twelve 1|1s that keep the cells for a round each", "his kill no longer empties the front cell, so the dot stays B's"),
    # B. Tithe. Moment: round end (carry-over). Game thing: carry-over. Jobs: hold (it can fill the lane again after a wipe), remove (pays for the next wipe or kill). Why: real cards turn their own dead into resources; here the resource that lasts past round end is carry-over.
    # Play: R2 an ally died in its lane: carry-over gains 2 (cost-2 Tithe), next round it places one more unit. R5 three lanes of supply already: carry-over stops at 5, little gained. Best answer: kill the Tithe unit before round end. 2x2: same, once.
    ("Tithe", "resource_gain sacrifice", "At round end, if an ally died in my lane this round, your carry-over gains my supply, up to 5.", "every death of its units in the lane: its own sacrifices, the enemy's kills, partner H's hits on its own side", "", "B", "round end", "hold,remove",
     "an ally of its own died, and Tithe must still stand at round end", "its supply into carry-over, once a round, never above 5", "three Tithes fill carry-over to 5, no more", "the units he kills still pay B for the next round"),
    # B. Bargain. Moment: a card is made cheaper. Game thing: supply per lane. Jobs: take (a big unit lands right after a wipe), remove (the wipe is paid back in the same round). Why: real cards get cheaper as their own die.
    # Play: R2 one ally died: a cost-4 Bargain costs 3, still too much in a 2-supply lane. R5 B wipes its lane, 3 allies died: the cost-6 Bargain costs 3 and refills the front at once. Best answer: he holds back so fewer of B's units are there to die. 2x2: same.
    ("Bargain", "cost_reduction sacrifice", "In a lane where your allies died this round, I cost 1 less for each of them.", "its sacrifices and wipes; partners D and F kill or give up units in the same lane", "NEW RULE: a card's cost depends on the lane it is placed in", "B", "a card is made cheaper", "take,remove",
     "allies of its own had to die in that lane this round", "1 supply off for each one, only in that lane, only this round", "three Bargains after one wipe each come cheaper, but only into that one lane", "his removal of B's units pays for B's next big unit"),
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
    # D. Rally. Moment: a base changes owner. Game thing: bases changing owner, supply per lane. Jobs: take (the supply pays the next attack), hold (and the next unit), remove. Why: real cards turn a kill into resources; here taking the base is the win D works for.
    # Play: R2 D takes lane 1's base: lane 1 gains 2 (cost-2 Rally), another unit is placed at once. R5 three lanes rich: the gain is small, capped at 12. Best answer: he takes the base back, so D must take it again (once a round). 2x2: same.
    ("Rally", "attack_now base_resource_gain", "The first time each round my lane's base becomes yours, my lane gains supply equal to my supply, up to 12.", "D's attacks that take the base; partners H, J and K empty the cells that cancel D's dots", "", "D", "a base changes owner", "take,hold,remove",
     "D must take the base, once a round", "its supply again, once a round, never above 12", "three Rallies in one lane give up to 12 when the base is taken", "taking D's lane back only lets D pay for more"),
    # D. Shieldwall. Moment: a unit is hit and survives (a shield breaks). Game thing: shields. Jobs: take (shielded units take a base early), hold. Why: real cards pass protection to the units beside them.
    # Play: R2 two shielded units side by side; his hit breaks the last shield of one, the other gains a shield. R5 a row of three: each hit moves shields to the others. Best answer: one big hit that kills it gives the shields too, so he hits the unit beside it first. 2x2: touches more allies.
    ("Shieldwall", "buff shield", "When I lose my last shield, each ally touching me gains a shield.", "D's and partner L's cards that give shields", "", "D", "a unit is hit and survives", "take,hold",
     "its own last shield, broken by the enemy", "one shield on each ally touching it, once until its shields are restored", "three Shieldwalls side by side pass shields twice or three times over three rounds", "his hit on one unit makes the others harder to hit"),
    # E. Salvo. Moment: a unit is placed. Game thing: reach, strikes and fixed damage. Jobs: take, remove. Why: E's take synergy; damage when placed (Kaptain's idea: units that deal damage on placement).
    # Play: R2 a 2|1 Salvo in the back row hits his front unit in its column for 2. R5 a 5-strength Salvo kills a big front unit and stays as a gun. Best answer: he leaves the column empty, or kills the gun later. 2x2: faces two columns; it hits the one enemy facing it, as every unit does.
    ("Salvo", "attack_now damage", "When I'm placed, the enemy facing me takes damage equal to my strength.", "E's cards that grow units in hand; partners A and I give strength", "", "E", "a unit is placed", "take,remove",
     "its strength comes from its budget", "one hit when placed, with no attack paid", "three Salvos remove three front units, one per card", "the unit cancelling E's dot is hit before he can move it"),
    # E. Counterfire. Moment: a base changes owner. Game thing: bases changing owner. Jobs: hold (answers when he takes the base), remove. Why: E's hold synergy: stop the attacker.
    # Play: R2 he takes lane 1's base; Counterfire in the back row hits the unit facing it for its strength and stops its attack this round. R5 the same, once a round. Best answer: he takes the base with a unit not facing it, or a tough one. 2x2: the same.
    ("Counterfire", "cant_attack damage", "The first time each round my lane's base becomes the enemy's, the enemy facing me takes damage equal to my strength and can't attack this round.", "partners A and L hold the front so the guns live", "", "E", "a base changes owner", "hold,remove",
     "it acts only when E loses the base, once a round", "one hit and one lost attack", "three Counterfires make taking E's lane cost him a unit each round", "taking E's base costs him the unit that did it"),
    # E. Shrapnel. Moment: my unit kills. Game thing: strikes and fixed damage, rows. Jobs: take, hold, remove. Why: E's remove synergy; small hits spread from a kill (Kaptain's idea: damage that travels).
    # Play: R2 a cost-2 gun kills his front unit; each unit touching it takes 2. R5 a cost-5 gun kills one and deals 5 to its neighbours. Best answer: he spreads his units apart. 2x2: the same, its supply.
    ("Shrapnel", "aoe_damage ping", "When I kill an enemy, each enemy touching it takes damage equal to my supply.", "partners F and I weaken enemies first", "", "E", "my unit kills", "take,hold,remove",
     "it must kill first", "damage equal to its supply on each touching enemy, once per kill", "three Shrapnels can clear a front row in two rounds", "his units side by side are hurt together"),
    # F. Nested. Moment: a unit dies. Game thing: the hand. Jobs: take, hold. Why: F makes and copies cards; Kaptain's idea: a unit that leaves a smaller one in hand.
    # Play: R2 a cost-2 Nested dies; its copy without Nested goes to hand and is placed again next round. R5: same, F has supply for it. Best answer: banish it or send it back to hand. 2x2: one copy.
    ("Nested", "copy generate_cards", "When I die, a copy of me without Nested is put in your hand.", "every kill: the enemy's and partner B's giving up units", "", "F", "a unit dies", "take,hold",
     "it must die, and the copy must be paid again", "one card, once per card", "three Nested give three more units over three rounds, each paid again", "killing F's units does not take a card from F"),
    # F. Encore. Moment: a player passes. Game thing: passing. Jobs: take, remove. Why: F repeats effects; passing is a moment only this game has.
    # Play: R2 a cost-2 unit whose Place makes a card; F passes, the Place happens again. R5 a cost-6 unit's big Place happens twice. Best answer: he answers with his action between the placing and the pass. 2x2: the same.
    ("Encore", "high_cost repeat_trigger", "The first time you pass after I'm placed, my Place effect happens again.", "F's units with Place effects; partners B, C and G have strong Place effects", "", "F", "a player passes", "take,remove",
     "F gives up an action by passing", "its Place effect once more, once per card", "three Encores give three more Place effects in three rounds", "his one action meets two effects from one card"),
    # F. Hush. Moment: a unit is placed. Game thing: rows, keywords on the board. Jobs: hold, remove. Why: F's remove synergy, silence.
    # Play: R2 Hush placed facing his Rooted guard: it loses its keywords. R5 facing a big unit: it keeps its stats, loses its text. Best answer: he plays plain units. 2x2: the same.
    ("Hush", "repeat_trigger silence", "When I'm placed, the enemy facing me loses all its keywords and text.", "F's Encore repeats it; partners C and I leave the enemy's big units bare", "NEW RULE: a unit loses its keywords and text", "F", "a unit is placed", "hold,remove",
     "its budget value", "one unit's text gone for good, once per card", "three Hushes strip three units", "the keyword his unit was built for"),
    # G. Devour. Moment: a unit is placed. Game thing: rows, cells. Jobs: take, remove. Why: G eats its own small units to grow one.
    # Play: R2 a cost-2 Devour kills a cost-1 ally beside it and gains its strength. R5 a cost-6 Devour eats a grown ally. Best answer: he kills the small units before they are eaten. 2x2: more allies beside it to choose from.
    ("Devour", "sacrifice stat_multiply", "When I'm placed, I may kill an ally beside me and gain its strength.", "G's small units; partners B and F leave units worth eating", "", "G", "a unit is placed", "take,remove",
     "an ally of its own", "that ally's strength, once per card", "three Devours make three big units out of three small ones", "his front faces one big unit instead of two small ones"),
    # G. Kin. Moment: round end. Game thing: rows. Jobs: take, hold. Why: G's units side by side grow; real cards double a unit's strength by its position.
    # Play: R2 a cost-2 Kin with an ally beside it in the front row: at round end its strength doubles from 2 to 4. R5: doubles a grown unit, once only. Best answer: kill the ally beside it before round end. 2x2: one cell beside it in its row.
    ("Kin", "positional stat_multiply", "The first round end that I have an ally beside me in my row and no free cell beside me there, my strength doubles.", "G's rows of units; partners H and I grow units that then double", "", "G", "round end", "take,hold",
     "allies must fill the cells beside it, and it doubles only once", "its strength doubled, once", "three Kins double three units once each", "his attacks must break the row before round end"),
    # G. Regrow. Moment: a unit returns to hand. Game thing: the hand. Jobs: hold (saved from death), remove. Why: G takes units back and grows them in hand.
    # Play: R2 a cost-2 Regrow threatened: a card sends it back, its strength doubles, placed again. R5 a big Regrow comes back doubled. Best answer: he kills it before the return card. 2x2: the same.
    ("Regrow", "return_from_board stat_multiply", "The first time I go back to your hand, my strength doubles.", "G's and partner J's cards that take units back to hand", "NEW RULE: a card in hand keeps what happened to it", "G", "a unit returns to hand", "hold,remove",
     "it leaves the board and is paid again", "its strength doubled, once", "three Regrows come back doubled once each", "his kill misses and the unit comes back stronger"),
    # H. Scarred. Moment: a unit is hit and survives. Game thing: strikes and fixed damage. Jobs: take, hold. Why: H's units grow from wounds that heals let them survive (Kaptain's idea: units that gain when they survive damage).
    # Play: R2 his attack fails to kill a 1|4 Scarred: +1 strength. R5 hit by H's own spell too: still +1 once a round. Best answer: one big hit kills it. 2x2: the same.
    ("Scarred", "heal permanent_growth", "The first time each round I'm hit and survive, I gain +1 strength.", "H's own hits on both sides; partners B and L heal or shield it", "", "H", "a unit is hit and survives", "take,hold",
     "it must be hit and live", "+1 strength, once a round", "three Scarred grow by 3 each in three rounds", "his small hits make H's units stronger"),
    # H. Salve. Moment: round end. Game thing: round end. Jobs: hold, remove (healed units attack again next round). Why: H's hold synergy.
    # Play: R2 a cost-2 Salve heals itself and its neighbours by 2 at round end. R5 a cost-5 heals 5 each. Best answer: kill outright in one round. 2x2: touches more allies.
    ("Salve", "aoe_damage heal", "At round end, I and each ally touching me heal damage equal to my supply.", "H's hits on both sides; partner L's shields", "", "H", "round end", "hold,remove",
     "it must stand at round end; no heal above the unit's defence", "lost defence back on itself and the touching allies, once a round", "three Salves undo most damage each round", "damage that did not kill is lost"),
    # H. Bloodletting. Moment: a unit is placed. Game thing: strikes and fixed damage. Jobs: take, remove. Why: H hurts both sides (Kaptain's idea: placed, deal damage to friend and enemy).
    # Play: R2 a cost-2 in front-middle deals 2 to his three front units and to its allies beside it. R5 a cost-5 clears his front. Best answer: he keeps units away from its cell. 2x2: touches more units on both sides.
    ("Bloodletting", "destroy friendly_fire", "When I'm placed, each unit touching me, mine too, takes damage equal to my supply.", "H's Scarred and Salve units gain from the hit; partners B and L", "", "H", "a unit is placed", "take,remove",
     "its own allies are hurt too", "damage on every touching unit, once per card", "three Bloodlettings clear three front rows over three rounds", "his units beside H's front die with H's small ones"),
    # I. Shed. Moment: a unit dies. Game thing: dots and front cells. Jobs: take, hold. Why: I's units live through their first death.
    # Play: R2 a cost-2 Shed is killed: stays with 1 defence. R5 a big Shed lives through his best hit. Best answer: hit it twice, or banish. 2x2: the same.
    ("Shed", "cheat_death sacrifice", "The first time I would die, I stay with 1 defence instead.", "I's and partner B's cards that give up units: Shed units can be given up once for free", "", "I", "a unit dies", "take,hold",
     "its budget value; it lives with only 1 defence", "one more life, once", "three Shed units each need two kills", "each removal of his needs two actions"),
    # I. Molt. Moment: round end. Game thing: front cells, reach. Jobs: hold, remove. Why: I grows for good; by what it touches.
    # Play: R2 a cost-2 in front-middle touches two enemy front units: +2 strength at round end. R5 three: +3. Best answer: he leaves the facing cells empty. 2x2: touches more.
    ("Molt", "attack_gain positional", "At round end, I gain +1 strength for each enemy touching me.", "partners B, C and K fill the enemy front by making him place", "", "I", "round end", "hold,remove",
     "it must stand next to enemies at round end", "+1 strength for each enemy touching it, once a round", "three Molts each grow by 2 to 3 a round when facing a full front", "facing I's front becomes more dangerous each round"),
    # I. Lunge. Moment: a unit moves. Game thing: moving. Jobs: take, remove. Why: I's units move and then attack at once.
    # Play: R2 a cost-2 moves into front-middle, attacks for free. R5 a big unit moves and attacks paying only the move. Best answer: he keeps the cell it moves into covered. 2x2: the same.
    ("Lunge", "attack_now movement", "After I move, my next attack this round costs nothing.", "I's and partner K's cards that move units", "", "I", "a unit moves", "take,remove",
     "it pays the move", "one free attack, after a move", "three Lunges each attack free after moving, once a round", "his units can be reached by a unit that moved this round"),
    # J. Gust. Moment: a unit is placed. Game thing: the hand, supply. Jobs: take, remove. Why: J sends enemy units back to hand.
    # Play: R2 a cost-3 Gust sends his cost-2 unit back to hand. R5 a cost-6 Gust sends back a cost-5. Best answer: he places cheap units. 2x2: the same.
    ("Gust", "bounce_enemy movement", "When I'm placed, the enemy facing me goes back to the enemy's hand if its supply is lower than mine.", "J's moves put it facing the right unit; partners A and L hold the cell after", "", "J", "a unit is placed", "take,remove",
     "its supply must be higher than the target's", "his unit back in hand, once per card", "three Gusts make him pay three units twice", "the supply he spent on that unit"),
    # J. Drift. Moment: a base changes owner. Game thing: bases changing owner, supply per lane. Jobs: take, hold. Why: J takes its own units back and the lane gains supply.
    # Play: R2 he takes lane 1's base: a cost-2 Drift goes back to hand, lane 1 gains 2. R5 the same. Best answer: he leaves it alone. 2x2: the same.
    ("Drift", "base_resource_gain return_from_board", "When my lane's base becomes the enemy's, I go back to your hand and my lane gains supply equal to my supply, up to 12.", "J's Place effects happen again; partners A and H", "", "J", "a base changes owner", "take,hold",
     "it leaves the board", "the card and its supply back, once per card", "three Drifts come back three times when bases are lost", "his kill on that unit"),
    # J. Lock. Moment: a unit attacks or strikes. Game thing: columns, reach. Jobs: hold, remove. Why: J locks enemy units so they can't attack.
    # Play: R2 a cost-2 Lock faces his front unit; it can't attack. R5 the same, one unit. Best answer: kill the Lock with another unit. 2x2: faces two columns.
    ("Lock", "disable positional", "The enemy facing me can't attack.", "partners D and K take the base while the unit facing J is locked", "", "J", "a unit attacks or strikes", "hold,remove",
     "its budget value", "one enemy that can't attack while J's unit faces it", "three Locks stop three enemy units", "the attacks of the unit facing it"),
    # K. Quick. Moment: a unit attacks or strikes. Game thing: one action per turn. Jobs: take, remove. Why: K's units attack the round they arrive.
    # Play: R2 a cost-2 Quick attacks free the round it is placed. R5 the same. Best answer: he keeps his front tough. 2x2: the same.
    ("Quick", "haste summon", "My first attack in the round I'm placed costs nothing.", "partners B and C weaken his front first", "", "K", "a unit attacks or strikes", "take,remove",
     "it must attack the round it is placed", "one attack free", "three Quicks attack free three times", "his front is hit the round K places"),
    # K. Hatch. Moment: a base changes owner. Game thing: bases changing owner, cells. Jobs: take, hold. Why: K fills cells when it takes a base.
    # Play: R2 K takes lane 1's base: a 1|1 Hatchling is put in a free cell. R5 the same. Best answer: kill the Hatchling. 2x2: the same.
    ("Hatch", "damage summon", "The first time each round my lane's base becomes yours, a 1|1 Hatchling that gives no supply is put in a free cell of my camp.", "K's attacks take the base; partners A, D and H", "NEW RULE: a unit that gives no supply at round start", "K", "a base changes owner", "take,hold",
     "K must take the base, once a round", "one 1|1 with no supply", "three Hatches put up to three 1|1s each round", "he must kill a 1|1 or lose a dot"),
    # K. Pounce. Moment: a unit moves. Game thing: moving. Jobs: hold, remove. Why: K's units move and hit.
    # Play: R2 a cost-2 moves into front-middle, each enemy touching it takes 2. R5 a cost-5 deals 5. Best answer: he spreads units. 2x2: touches more.
    ("Pounce", "movement ping", "When I move, each enemy touching me takes damage equal to my supply.", "K's and partner I's cards that move units", "", "K", "a unit moves", "hold,remove",
     "it pays the move", "damage on each touching enemy, once per move", "three Pounces deal damage three times a round", "his units near K's moving units"),
    # L. Overflow. Moment: my unit kills. Game thing: rows. Jobs: take, remove. Why: L's excess damage hits behind (Kaptain's idea: ricochet).
    # Play: R2 a 4|2 kills his 2|2; 2 more hits the unit behind it. R5 the same. Best answer: he keeps his rows apart. 2x2: the same.
    ("Overflow", "defence_gain excess_damage", "When my strike kills an enemy, the rest of the strike hits the enemy behind it.", "partners A and J weaken his front", "", "L", "my unit kills", "take,remove",
     "its strength", "the rest of the strike on the unit behind, once per kill", "three Overflows reach his back row three times", "his back row is not safe behind the front"),
    # L. Renew. Moment: round end. Game thing: shields. Jobs: take, hold. Why: L's shields come back.
    # Play: R2 a cost-2 lost its shield: gains it back at round end. R5 the same. Best answer: kill it in one round. 2x2: the same.
    ("Renew", "shield stat_gain", "At round end, I regain one lost shield.", "L's and partner D's shield cards", "", "L", "round end", "take,hold",
     "it must stand at round end", "one shield back, once a round", "three Renews keep three units shielded every round", "one hit a round on each shielded unit is wasted"),
    # L. Drink. Moment: a unit attacks or strikes. Game thing: strikes. Jobs: hold, remove. Why: L fights and heals from it.
    # Play: R2 a cost-2 strikes for 2 and heals 2. R5 the same. Best answer: kill it in one hit. 2x2: the same.
    ("Drink", "defence_gain lifesteal", "When I strike an enemy, I heal damage equal to the damage I dealt.", "partners A and K give strength", "", "L", "a unit attacks or strikes", "hold,remove",
     "it must strike, paying its attack", "lost defence back up to what it dealt, once per strike", "three Drinks stay whole while they keep attacking", "his units that trade hits with L's lose"),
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
w.writerow(['keyword', 'rule', 'synergy', 'home', 'moment', 'jobs', 'signature', 'a_little', 'partners_carrying', 'how_factions_feed_it', 'sources', 'new_rule', 'not_for', 'pays', 'gets', 'three_copies', 'enemy_loses'])
for name, pair, rule, feed, new, home, moment, jobs, pays, gets, three, loses in K:
    k = tuple(sorted(pair.split())); sig = ''.join(sorted(syn[k] - set(NOT.get(name, ''))))
    assert sig, name
    little = ''.join(L for L in sorted(F) if L not in sig and L not in NOT.get(name, '') and fits(L, *k))
    car = ''.join(sorted(sig + little))
    pc = [f"{a}{b} {part[a+b]}" for i, a in enumerate(car) for b in car[i+1:] if a+b in part]
    by = collections.OrderedDict()
    for r in src[k]:
        if r['game'] not in by: by[r['game']] = f"{r['game']}: {r['card_1']} -> {r['card_2']}"
    w.writerow([name, rule, f"{k[0]} + {k[1]}", home, moment, jobs, sig, little, ', '.join(pc), feed, ' | '.join(list(by.values())[:4]), new, NOT.get(name, ''), pays, gets, three, loses])
