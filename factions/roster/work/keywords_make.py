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
    # A Arcanists. Kernel: spell_power, draw, cost_reduction, generate_cards, repeat_trigger, aoe_damage.
    # Twinned. Started from Echoes' old mechanism Twins ("Place: a copy of my card goes to your hand") and Runeterra
    # Fated / Magic Heroic (a spell aimed at me sets me off); changed: the copy comes when a spell of mine targets me, not
    # when I'm placed, so each copy costs a spell card. Real pairs (generate_cards + repeat_trigger): gwent Avallac'h ->
    # Syanna, marvel_snap Agent 13 -> Misery, runeterra Lecturing Yordle -> Headmistress Telsi. Trigger: a spell of mine
    # targets my unit; thing: the hand. Jobs take, hold: more unit cards to fill front cells and to refill them.
    # FIT: "spells draw the cards"; Arcanists cast many spells (deck style: many spells; spell_power, draw spells), so
    # their own spells set it off; Kaptain's idea "units that do something when they are the target of spells".
    # PLAY-OUT: early (round 2, ~2 a lane): a cost-3 Twinned unit and a cost-1 +1 strength spell on it: 4 supply, a
    # copy of the cost-3 card in hand that needs 3 more to play; nothing free. Late (round 5): every lane pays; the
    # limit is spell cards and the hand of 10. Enemy's best answer: kill it before the spell (one action), then the
    # spell has no target. 2x2: the copy is the same 2x2 card, played again at its full cost. Three copies over three
    # rounds: one card per spell aimed, about 1-2 a round: cards, never supply or stats; the copies carry no keyword, so
    # no chain. Costs 3-6 (casters and big units of a high curve). Three on cost-1 units: each spell aimed at one gives a
    # cost-1 plain 1-cell card: a spell for a cheap body, no runaway.
    # HOW OFTEN: TIMES "a spell of mine targets my unit" 0.3 (value.py), a rare moment: it gives a whole card.
    ('Twinned', 'generate_cards repeat_trigger', 'When one of your spells targets me, a copy of my card with no keywords goes to your hand.',
     'A casts spells on its units; any partner spell that targets an ally sets it off', '', 'A', 'a spell of mine targets my unit', 'take,hold',
     'stats for its budget, and a spell card each time', 'one unit card of its cost each time (it still pays the full cost to place it)',
     'one card per spell aimed at one of them: 1 to 2 cards a round, capped by spells and the hand of 10',
     'nothing on the board; he must kill the unit before the spell or face a second copy',
     'each: draw 1 ; budget: 0.5', '[{"when": "spell_target", "do": "copy", "to": "me"}]'),
    # Kindle. Started from Arcanists' old mechanism Cantrips (cheap spells that also draw) and Inscryption Sentry (1
    # damage to the enemy facing me); changed: the draw is what sets the unit off, and the damage hits only the enemy
    # facing it. Real pairs (aoe_damage + draw): duelyst Flaming Stampede -> Fog, faeria Plague Bearer -> Village
    # Elder, monster_train Inferno -> Votivary. Trigger: a card is drawn by a card of mine; thing: the facing front cell
    # and draws. Jobs take, remove: 1 damage clears small units in the facing front cell, so my unit takes its dot.
    # FIT: "spells deal the damage, draw the cards": draw is kernel, its draw spells set it off; one draw spell sets off
    # every Kindle unit, so it is damage to many at once (aoe_damage, kernel).
    # PLAY-OUT: early: a cost-2 Kindle unit facing a 1|2; a cost-1 draw spell: card back and 1 damage; next one kills
    # it. Late: three in three lanes, one cost-1 draw spell: 3 damage over 3 lanes and a card: good, but each draw is a
    # spell card and the damage is 1 each. Enemy's best answer: kill the casters, or stand tough units in front (1 damage
    # does little to a 2|5). 2x2: it faces two columns; it hits the one nearest enemy only. Three copies over three
    # rounds: about 2 draws a round from its cards: 2 damage per unit per round, never growing, never drawing more.
    # Costs 2-4 (cheap casters). Three on cost-1 units in one lane: a draw spell deals 3 damage, 1 to each facing
    # enemy: a cost-1 spell becomes a small sweep; fair for 3 cards on the board.
    # HOW OFTEN: TIMES "a card is drawn" 1 (value.py); report: a card drawn by a card, mine, 1.35 a game in the fifteen
    # set, more in Arcanists' decks.
    ('Kindle', 'aoe_damage draw', 'When a card of yours makes you draw, the enemy facing me takes 1 damage.',
     'A draws with its spells; any partner card that draws sets it off', '', 'A', 'a card is drawn', 'take,remove',
     'stats for its budget', '1 damage to the enemy facing it each time a card of mine draws',
     'one draw hits up to three facing enemies once; about 2 draws a round: 2 damage each a round, never growing',
     'small units in its facing front cells and the defence of the rest',
     'each: damage 1 ; budget: 0.5', '[{"when": "drawn", "do": "damage", "n": 1, "to": "facing"}]'),
    # Lectern. Started from Magic Spectacle ("I cost less if an enemy died this round") and Arcanists' old mechanism
    # Focus; changed: the condition is a spell cast this round, the cut is a fixed 2 on the card itself, never below 1.
    # Real pairs (cost_reduction + high_cost): duelyst Darkfire Sacrifice -> Grimes, faeria Magda, Queen of Meroval ->
    # Magnus, King of Meroval, marvel_snap Knight's Vow -> Odin. Trigger: a card is made cheaper; thing: supply per
    # lane. Jobs hold, remove: its big units hold the front and hit hard, placed a round early.
    # FIT: "spells ... get cheaper"; deck style: high curve, expensive units; its kernel spells make the condition.
    # PLAY-OUT: early (round 2, ~2 a lane): a cost-1 spell, then a cost-4 Lectern unit for 2: 3 supply for a 4 and a
    # spell: a lane can field it a round early. Late: supply is plenty; it saves 2 on a big unit, little. Enemy's best
    # answer: none on the cost; he kills the unit as any other. 2x2 cost 6: costs 4 after a spell: a 2x2 in round 3.
    # Three copies over three rounds: each card saves 2 once, never more; it never makes other cards cheaper (Kaptain's
    # failed case of a drawn card costing 1 less does not happen). The unit still gives and spends its printed supply.
    # Costs 4-6. Three on cost-1 units: never below 1: saves nothing; on cost 2: saves 1.
    # HOW OFTEN: TIMES "a card is made cheaper" 1 (value.py): once per card.
    ('Lectern', 'cost_reduction high_cost', 'If you cast a spell this round, I cost 2 less to place, never below 1.',
     'A casts many spells; any partner spell sets it off', 'NEW RULE: only the cost paid to place me falls; my supply (what I give each round and what my moves and attacks cost) stays as printed', 'A', 'a card is made cheaper', 'hold,remove',
     'stats for its budget, and a spell cast first', '2 supply saved once, when it is placed',
     'each card saves 2 once: 6 supply over three rounds at most, never a free card',
     'a round: big units come a round before he expects them',
     'each: cheaper 2 ; budget: 1', '[{"cheaper": 2}]'),
    # B Menders. Kernel: heal, lifesteal, cheat_death, ping, revive, regeneration.
    # Overgrow. Started from Monster Train Rejuvenate (an effect when I'm healed) and Menders' old mechanism Overheal;
    # changed: each heal gives +1 stat for good, nothing else. Real pairs (heal + permanent_growth): duelyst Trinity Oath
    # -> Lightchaser, runeterra Redoubled Valor -> Retired Reckoner, stormbound Temple of Time -> Greenwood Ancients.
    # Trigger: a unit is healed; thing: shields lost and restored. Jobs take, hold, remove: a healed front unit grows,
    # keeps its dot and outlasts the attacker.
    # FIT: "grow tougher from healing"; heal and regeneration (kernel) make the trigger every round. No reward for
    # dying: it pays only while the unit lives.
    # PLAY-OUT: early: a cost-2 tough 1|4 front unit hit for 2, a cost-1 heal: full again and +1: 1|5. Late: heals each
    # round, +1 each: a front unit gains 1 a round. Enemy's best answer: kill it in one action (no heal, no growth), or
    # banish. 2x2: grows the same +1 per heal. Three copies over three rounds: each needs damage first and a heal after,
    # so +1 to +3 each over three rounds: never more than one per heal card. Costs 2-5. Three on cost-1 units: a 1|2
    # healed grows +1 per heal: each heal card buys one point, the heal's own price.
    # HOW OFTEN: the report counts a unit of mine healed 0.52 + 0.69 a game (fifteen set); Menders heal every round:
    # times 0.5, to be measured.
    ('Overgrow', 'heal permanent_growth', "When I'm healed, I gain +1 stat.",
     'B heals every round; any partner heal sets it off', '', 'B', 'a unit is healed', 'take,hold,remove',
     'stats for its budget, and a heal after damage', '+1 stat for good each time it is healed of damage',
     '+1 a heal each: about +1 to +3 each over three rounds, capped by damage taken and heal cards',
     'the damage he dealt to it, and more each heal',
     'each: stat 1 ; times: 0.5 (to be measured in real games, report: a unit of mine healed 1.2 times a game in the fifteen set, Menders heal every round) ; budget: 0.5', '[{"when": "healed", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
    # Spite. Started from Slay the Spire Thorns / Monster Train Spikes (the attacker takes 1 damage) and Kaptain's idea
    # "units that do stuff when they survive damage"; changed: only when I'm hit and survive. Real pairs (cheat_death +
    # ping): duelyst Sarlac the Eternal -> Catalyst Quillbeast, faeria Annoying Gnat -> Kaios, Demented Overmind,
    # runeterra Anivia -> Vladimir. Trigger: a unit is hit and survives; thing: strikes. Jobs hold, remove: attacking its
    # front costs the attacker, so the front stays.
    # FIT: "units refuse to die ... and also hurt the enemy": cheat_death, heal and regeneration (kernel) keep units
    # alive through hits, so they survive often. It pays while alive, never for dying.
    # PLAY-OUT: early: a cost-2 tough 1|4 in front, a 2|2 hits it: it survives, the 2|2 takes 1. Late: tough units take
    # many hits; each costs 1 to the attacker; big attackers shrug it off. Enemy's best answer: kill in one hit, or hit
    # with spells and Ranged from afar (Ranged still takes it). 2x2: one hit, one damage back. Three copies over three
    # rounds: 1 back per hit survived, never growing. Costs 2-4. Three on cost-1 units: 1|2 units survive only 1-damage
    # hits: 1 back each: kills tokens that attack them, fair.
    # HOW OFTEN: TIMES "a unit is hit and survives" 0.5 (value.py).
    ('Spite', 'cheat_death ping', "When I'm hit and survive, the unit that hit me takes 1 damage.",
     'B keeps units alive through hits; any partner unit that survives hits sets it off', '', 'B', 'a unit is hit and survives', 'hold,remove',
     'stats for its budget', '1 damage to the unit that hit it each time it survives a hit',
     '1 damage back per hit survived; never growing',
     'defence of every unit that attacks its front, so each attack costs him',
     'each: damage 1 ; budget: 0.5', '[{"when": "hit", "do": "damage", "n": 1, "to": "target"}]'),
    # Sap. Started from Inscryption Stinky / Runeterra Frostbite (the enemy facing me has less strength); changed: once,
    # when I'm placed, -1 strength for good on the enemy facing me (a lasting effect, never "this round"). Real pairs
    # (revive + stat_loss): gwent Renew -> Peter Saar Gwynleve, marvel_snap Adamantium Infusion -> Snowguard Wolf,
    # runeterra The Undying -> Nocturne. Trigger: a unit is placed (also when revive puts it back); thing: the enemy
    # facing me. Jobs take, hold: the facing enemy hits weaker, so my front unit survives and the dot stays.
    # FIT: "refuse to die": weaker attackers can't kill its healed front; revive (kernel) places units again, so each
    # comes back and saps again. No reward for dying.
    # PLAY-OUT: early: a cost-2 unit placed facing a 2|2: it becomes 1|2 for good. Late: one point off a big unit: small.
    # Enemy's best answer: place after it, or move the unit away; tough units shrug it off. 2x2: faces two columns,
    # saps the one nearest enemy. Three copies over three rounds: three points off, once each; an enemy of strength 1
    # falls to 0 and can't hurt. Costs 2-5. Three on cost-1 units: three points for three cards: strong only against
    # 1-strength units (tokens), which then still hold their cells.
    # HOW OFTEN: TIMES "a unit is placed" 1 (value.py): once per placing.
    ('Sap', 'revive stat_loss', "When I'm placed, the enemy facing me loses 1 strength for good.",
     'B places its units again with revive; any partner unit placed sets it off', '', 'B', 'a unit is placed', 'take,hold',
     'stats for its budget', '1 strength for good off the enemy facing it, once each time it is placed',
     'three points off three enemies, once each; nothing grows',
     '1 strength for good on the unit facing it',
     'each: damage 1 ; budget: 0.5', '[{"when": "placed", "do": "stat", "stat": "str", "n": -1, "to": "facing"}]'),
    # C Legion. Kernel: summon, temporary_buff, attack_gain, buff, damage_reduction, fight_enemy.
    # Muster. Started from Legion's old mechanism Muster (+1 strength for each other ally) and Gwent Formation /
    # Inscryption Bell Ringer; changed: counted once, when I'm placed, and only allies beside me in my row (at most +2).
    # Real pairs (attack_gain + summon): duelyst Deepfire Devourer -> Grimes, faeria Voice of Hunger -> Rakoan Shield
    # Mates, marvel_snap Gambit & Shang-Chi Doomsday -> Ultron. Trigger: a unit is placed; thing: rows of the 3x3 camp.
    # Jobs take, remove: a stronger front unit clears the facing cell and takes its dot.
    # FIT: "strong together, measured by full rows": summon (kernel) fills the cells beside it first. Many small units:
    # each gets at most +2, never one big killer.
    # PLAY-OUT: early: a cost-2 Recruit puts 1|1s beside it; a cost-2 Muster unit into the free cell between: +1 or +2.
    # Late: rows are fuller, +2 on most. Enemy's best answer: kill the units beside it before it comes (one action kills
    # one). 2x2: it stands in two rows: counts allies beside it in both, at most +4 (cost 4-6 units only; Legion seldom
    # plays them). Three copies over three rounds: +2 each at most, once: never grows after placing. Costs 1-3. Three on
    # cost-1 units: +2 each in a full row: a cost-1 unit at 3|2: strong but once and needs the row filled.
    # HOW OFTEN: TIMES "a unit is placed" 1 (value.py), about one ally beside on average.
    ('Muster', 'attack_gain summon', "When I'm placed, I gain +1 stat for each ally beside me in my row.",
     'C fills rows with tokens; any partner unit beside it counts', '', 'C', 'a unit is placed', 'take,remove',
     'stats for its budget', '+1 stat for good for each ally beside it when it is placed (at most +2 for one cell)',
     '+2 each at most, once each; nothing grows later',
     'the facing front cell: a stronger unit takes it sooner',
     'each: stat 1 ; budget: 0.5', '[{"when": "placed", "do": "stat", "stat": "str", "n": "beside", "to": "me"}]'),
    # Shieldwall. Started from Legion's old mechanism Full Row ("a bonus while all 3 cells of my row are filled") and
    # Runeterra Tough ("each hit on me deals 1 less"); changed: the 1 less holds only while a row I stand in is full.
    # Real pairs (damage_reduction + summon): gwent Watchman -> Call of the Depths, into_the_breach Repulse -> Pull-Tank,
    # runeterra Radiant Guardian -> Vaults of Helia. Trigger: always (a rule about hits); thing: rows of the 3x3 camp.
    # Jobs hold, remove: a full row loses fewer units, so the dots stay and its units live to fight.
    # FIT: "strong together, measured by full rows"; summon (kernel) fills rows; damage_reduction is kernel.
    # PLAY-OUT: early: rows are full only with tokens: a Recruit and its 1|1s fill the front row; each takes 1 less.
    # Late: 5-6 front cells of 9 (baseline), so a full row is work. Enemy's best answer: kill one unit of the row (a
    # token), and the row is no longer full. 2x2: it fills 2 cells of two rows: one more unit fills a row. Three copies
    # over three rounds: nothing adds up. Costs 1-3. Three on cost-1 units in one full row: 1-strength attackers deal
    # nothing to them, but the row breaks when he kills the other units or hits for 2.
    # HOW OFTEN: report (fifteen set): 7.84 + 0.36 hits units survive and 8.64 + 0.20 deaths a game, about 17 hits for
    # 22.8 units placed or put into play: 0.8 hits while one unit lives, to be measured.
    ('Shieldwall', 'damage_reduction summon', 'While all three cells of a row I stand in are filled, each hit on me deals 1 less.',
     'C fills rows with tokens; any partner unit fills a cell of the row', 'NEW RULE: a hit that would deal 0 damage hits nothing', 'C', 'always', 'hold,remove',
     'stats for its budget, and a full row', '1 less damage from each hit while its row is full',
     'nothing adds up: each takes 1 less while the row holds',
     'one point of each hit on a full row; he must break the row first',
     'each: stat 1 ; times: 0.8 (to be measured in real games, report, fifteen set: about 17 hits on units a game, 7.84+0.36 survived and 8.64+0.20 deaths, for 22.8 units placed or put into play) ; budget: 0.5', '[{"armorRow": 1}]'),
    # Levy. Started from Magic Afterlife / Into the Breach Spawner ("when I die, a 1|1 is put in my cells") and Legion's
    # old mechanism Recruit; changed: a 1|1 with no keywords and no supply in each of my cells. Real pairs (friendly_fire
    # + summon): duelyst Flaming Stampede -> Grimes, faeria Doomsday -> Rakoan Shield Mates, gwent Scorch -> Penitent.
    # Trigger: a unit dies; thing: front cells and dots. Jobs take, hold: the cell stays filled, so the dot stays.
    # FIT: "many cheap bodies": summon (kernel); its cheap units die often in fights (fight_enemy, kernel). Legion is no
    # faction that refuses to die: its bodies are spent.
    # PLAY-OUT: early: a cost-2 Levy unit in front dies: a 1|1 keeps the dot; he spends a second action. Late: many
    # deaths, each leaves a 1|1: the front stays filled. Enemy's best answer: kill the 1|1 too (it has 1 defence), or
    # hit the whole lane. 2x2 (cost 4-6): four 1|1s, far weaker than a 2x2, no supply. Three copies over three rounds:
    # three 1|1s once each; they carry no keyword, so nothing repeats. Costs 1-3. Three on cost-1 units: each cost-1
    # leaves a 1|1: twice the bodies for the same cards, but the 1|1s give no supply.
    # HOW OFTEN: TIMES "a unit dies" 0.5 (value.py).
    ('Levy', 'friendly_fire summon', 'When I die, a 1|1 with no keywords and no supply is put in each of my cells.',
     'C spends cheap bodies; any death of the unit, by the enemy or by a partner card, sets it off', '', 'C', 'a unit dies', 'take,hold',
     'stats for its budget', 'a 1|1 in each of its cells when it dies',
     'three 1|1s once each over three rounds; they carry no keyword',
     'a second action to clear the cell and take the dot',
     'each: unit 1 ; times: 1 (Levy units in its test deck died 3.2 times a game, Legion spends its cheap units) ; budget: 2.5', '[{"when": "dies", "do": "token", "each": 1}]'),
    # D Bastion. Kernel: defence_gain, taunt, cant_attack, strikes_with_defence, shield, regeneration.
    # Brace. Started from Bastion's old mechanism Brace and Runeterra Formidable ("my strikes use my defence"); taken
    # whole. Real pairs (stat_gain + strikes_with_defence): duelyst Lightchaser -> Divine Bond, faeria Gabrian Commander
    # -> Gabrian Enchantment, gwent Reynard Odo -> Living Armor. Trigger: a unit attacks or strikes; thing: strikes.
    # Jobs take, remove: tough units clear the facing front cell with their defence.
    # FIT: "trying hurts": strikes_with_defence is kernel; defence_gain (kernel) makes it hit harder.
    # PLAY-OUT: early: a cost-3 1|5 strikes for 5: it kills most cost-2 units in one attack, at an attack's supply. Late:
    # defence gains make it hit harder; each attack still costs its supply. Enemy's best answer: send it back or banish;
    # stat loss on defence. 2x2: a 2x2 of high defence hits for its defence, paying 4-6 per attack. Three copies over
    # three rounds: no growth by itself; it adds up only with defence gains, which cost cards. Costs 3-5. Three on
    # cost-1 units: a 1|2 strikes for 2: small.
    # HOW OFTEN: TIMES "a unit attacks or strikes" 1 (value.py).
    ('Brace', 'stat_gain strikes_with_defence', 'My strikes use my defence instead of my strength.',
     'D gains defence; any partner card that gains defence makes it hit harder', 'NEW RULE: the damage of my strikes is my defence; damage I take still lowers my defence and so my strikes', 'D', 'a unit attacks or strikes', 'take,remove',
     'stats for its budget', 'its defence as the damage of each strike',
     'no growth by itself; with defence gains each strikes harder',
     'the units in its reach: a tough unit kills them',
     'each: damage 2 ; budget: 0.5', '[{"brace": 1}]'),
    # Challenge. Started from Faeria Taunt / Duelyst Provoke ("enemies that can reach me must attack me"), the missing
    # keyword Kaptain named; changed: only which unit they may attack, never that they must. Real pairs (stat_gain +
    # taunt): duelyst Golden Justicar -> Steadfast Formation, faeria Unlikely Hero -> Shamanic Dance. Trigger: always
    # (a rule about reach); thing: reach. Jobs take, hold: attacks go to the tough unit, so the units beside it keep
    # their dots.
    # FIT: "you can't break through it": taunt is kernel; tough units (defence_gain, shield) take the hits.
    # PLAY-OUT: early: a cost-3 1|5 in the front middle: every enemy front unit reaching it can attack only it; the walls
    # beside it are safe. Late: Ranged units reach every cell, so they too must attack it. Enemy's best answer: spells
    # (not attacks), or kill it with two attacks. 2x2: covers two front cells, every front enemy reaches it. Three copies
    # over three rounds: nothing adds up; two in reach: he picks between them. Costs 3-6 (tough units). Three on cost-1
    # units: 1|2 Challenge units die to the first hit: they protect little.
    # HOW OFTEN: report (fifteen set): about 17 hits on units a game for 22.8 units: 0.8 attacks it draws while it
    # lives, to be measured.
    ('Challenge', 'stat_gain taunt', 'Enemies that can reach me can attack only me.',
     'D puts tough units in front; any partner unit beside it is kept safe', 'NEW RULE: an enemy that can reach a unit with Challenge can attack no other unit; spells and damage that is not an attack are not changed', 'D', 'always', 'take,hold',
     'stats for its budget', 'every attack in its reach comes to it',
     'nothing adds up; two in reach: he picks between them',
     'the choice of target for every unit in its reach',
     'each: stat 2 ; times: 0.8 (to be measured in real games, report, fifteen set: about 17 hits on units a game for 22.8 units placed or put into play) ; budget: 0.5', '[{"guard": 1}]'),
    # Hardened. Started from Bastion's old mechanism Unbroken and Kaptain's idea "units that do something when they
    # survive damage" (also Inscryption / Ascendants' Veteran); changed: +1 stat each time I'm hit and survive, no round
    # end. Real pairs (defence_gain + shield): faeria Eredon, Voice of All -> Ulani, Defender of Oversky, gwent Immortals
    # -> Knight-Errant, runeterra Legion General -> Riposte. Trigger: a unit is hit and survives; thing: shields (defence).
    # Jobs hold, remove: a wall that grows outlasts the attacks on it.
    # FIT: "you can't break through it": defence_gain and shield (kernel), tough walls survive hits often.
    # PLAY-OUT: early: a cost-2 0|5 wall hit by 2: 3 shields left, +1: 4 left. Late: big hits kill it as any other;
    # each surviving hit gives 1. Enemy's best answer: hit it hard once, or ignore it and take another lane. 2x2: grows
    # +1 per hit survived. Three copies over three rounds: each +1 per hit, but each hit costs it at least 1 shield, so
    # it never grows past what it lost, except against 1-damage hits, which it shrugs off. Costs 2-4. Three on cost-1
    # units: a 1|2 hit by 1 grows to 1|3 with 1 damage: tokens can't kill it, anything of 2 strength can.
    # HOW OFTEN: TIMES "a unit is hit and survives" 0.5 (value.py).
    ('Hardened', 'defence_gain shield', "When I'm hit and survive, I gain +1 stat.",
     'D walls are hit and survive; any partner unit that survives hits sets it off', '', 'D', 'a unit is hit and survives', 'hold,remove',
     'stats for its budget', '+1 stat for good each time it survives a hit',
     '+1 per hit survived, never more than it lost, except 1-damage hits',
     'more hits needed to clear one front cell',
     'each: stat 1 ; budget: 0.5', '[{"when": "hit", "do": "stat", "stat": "def", "n": 1, "to": "me"}]'),
]

# each keyword's real-game test (kwtest.js): "add" test cards of kwtest_cards.json in both decks (old factions' cards copied
# as data; Recall is Claude's), "also" what both decks' keyword-carrying units carry, "costs" which costs carry it,
# "place" where its units go; a keyword not listed is tested in the plain deck
TEST = {
    'Twinned': {'add': [['focus', 3], ['old_ward', 3]], 'costs': [3, 4, 5, 6]},
    'Kindle': {'add': [['study', 3], ['ad_insight', 3]], 'costs': [2, 3, 4]},
    'Lectern': {'add': [['study', 3], ['ad_insight', 3], ['focus', 3], ['old_ward', 3], ['firebolt', 3]], 'costs': [4, 5, 6]},
    'Overgrow': {'add': [['youth', 3], ['ad_mend', 3]], 'also': [{'tough': 1}, {'when': 'attacks', 'do': 'heal', 'n': 1, 'to': 'me'}], 'costs': [2, 3, 4, 5]},
    'Spite': {'also': [{'tough': 1}], 'place': 'front', 'costs': [2, 3, 4]},
    'Sap': {'costs': [2, 3, 4, 5]},
    'Muster': {'add': [['ad_recruit', 3]], 'costs': [1, 2, 3]},
    'Shieldwall': {'add': [['ad_recruit', 3]], 'costs': [1, 2, 3]},
    'Levy': {'costs': [1, 2, 3]},
    'Brace': {'also': [{'tough': 1}], 'costs': [3, 4, 5]},
    'Challenge': {'also': [{'tough': 1}], 'place': 'front', 'costs': [3, 4, 5, 6]},
    'Hardened': {'also': [{'tough': 1}], 'place': 'front', 'costs': [2, 3, 4]},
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
