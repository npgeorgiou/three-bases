"""step 7: rates every two factions' combo on this board -> ../combos.tsv. Reads the links from combo_numbers.py.
Numbers (Claude's rule): from the strong card links between everything the two factions are about (kernel, signatures and added concepts):
  S = links that set off or feed (1 each) + links that only make a card stronger (0.5 if 3+ times chance, else 0.25);
  Only links seen in 2+ games count.
  B = links whose two sides are each on 10+ cards (an added concept has no card count yet, so it counts in S only).
  STRONG: S 10+ and B 3+.  OK: S 4+ and B 1+.  WEAK: less.  NONE: no link.  AGAINST: one's kernel harms the other's (read by hand).
Board check (Claude's): a rating is lowered one step (never raised) where the chain is slow (a card must go home and be played again,
a setup of two cards the enemy can break with its one action, a half on few cards). Lowered pairs are in LOWER with the reason.
python3 factions/roster/work/combo_rate.py"""
import csv, collections, os
HERE = os.path.dirname(os.path.abspath(__file__))
import combo_numbers
rows = combo_numbers.rows()
fac = {r['letter']: r for r in csv.DictReader(open(os.path.join(HERE, 'kernel_factions.tsv')), delimiter='\t')}
def n(s): return int(s.rstrip('K')) if s != 'added' else 0
def sc(r): x = r['cards_x_chance']; return float(x) if x[0] != 'r' else float(x[4:])
LOWER = {  # pair: reason
    'AJ': 'the card that sets it up (improve cards in hand) is on 7 cards, and every return costs an action and the supply again'}
HOW = {  # pair: how it plays (Claude's, from the strongest links); [name] is a faction
 'AC': "[Poisons slowly] brings back a dead unit and the card [Holds the ground] attached to it goes off again (3.5 times chance); [Holds the ground]'s copies meet [Poisons slowly]'s sending of enemies home (3.5 times chance).",
 'AD': "[Meets you head on]'s extra supply pays for [Holds the ground]'s expensive cards (15 times chance), and its repeats play their effects twice (8 times chance).",
 'AE': "[Burns from afar] repeats a trigger, so [Holds the ground]'s set-stat effect fires twice (4.3 times chance); its area damage meets [Holds the ground]'s tough units.",
 'AL': "[Shelters and mends]'s extra supply pays for [Holds the ground]'s expensive cards (15 times chance); both give defence, so the front cells hold.",
 'BH': "[Spends the dead]'s sacrifices set off [Bleeds to win]'s units that go back to hand when they leave play, to be played again (8.6 times chance).",
 'BL': "[Spends the dead] sends a unit home and plays it again; [Shelters and mends]'s extra supply pays for it (7 times chance) and its stunned enemies cannot answer (7.6 times chance).",
 'CI': "[Poisons slowly] discards cards and [Grows and changes shape]'s unit that goes home is played again with its arrival effect (8 times chance); the same return works after [Poisons slowly]'s damage (6 times chance).",
 'CL': '[Poisons slowly] draws cards and [Shelters and mends] puts them into play for free (6 times chance).',
 'DJ': "[Sends you back] moves an enemy unit in front of [Meets you head on]'s unit, which strikes it at once (8 times chance).",
 'DL': '[Meets you head on] sends a unit home and [Shelters and mends] puts it back into play for free (7.8 times chance), so its arrival effect fires again without paying.',
 'EL': "[Shelters and mends]'s extra supply pays for [Burns from afar]'s expensive cards (15 times chance).",
 'FL': "[More than you can answer]'s taunt units get [Shelters and mends]'s defence gain (9 times chance); [More than you can answer] moves enemy units next to [Shelters and mends]'s units that stop them acting (4.4 times chance).",
 'GL': "[Devours] multiplies the defence [Shelters and mends] gives a unit (7.4 times chance) and the cards it improved in hand (5.3 times chance); [Shelters and mends] puts [Devours]'s units into play for free (4.6 times chance).",
 'HL': "[Bleeds to win]'s hits that hurt its own side meet [Shelters and mends]'s damage reduction (3 times chance); its small repeated damage sets off [Shelters and mends]'s free plays (2.9 times chance).",
 'IJ': "[Sends you back] raises a unit's defence and [Grows and changes shape] makes it stay and grow (defence into 'can't move', 14 times chance); its stronger units get a barrier (8.9 times chance).",
 'IL': "[Grows and changes shape]'s units gain a barrier from [Shelters and mends] (8.9 times chance); [Shelters and mends] puts a [Grows and changes shape] unit back into play for free after it went home (7.8 times chance).",
 'JL': "[Sends you back] sends a unit home and [Shelters and mends] puts it back into play for free (7.8 times chance); [Shelters and mends]'s drawing feeds the free plays (6 times chance).",
 'KL': "[Strikes at once]'s expensive cards are paid by [Shelters and mends]'s extra supply (15 times chance) and made cheaper (6.6 times chance); its units get a barrier (8.9 times chance).",
 'AB': "[Spends the dead] summons or brings back units and [Holds the ground] makes them tougher or stronger as they arrive; [Spends the dead]'s death effects also gain from cards [Holds the ground] improved in hand. Breakable: the buff leaves with the unit when [Spends the dead] spends it.",
 'AF': "[More than you can answer] puts units into play for free so [Holds the ground]'s Place effects (defence and strength gain, terrain) go off without paying; [More than you can answer]'s copies repeat them.",
 'AG': "[Holds the ground] raises a front unit's defence or strength, then [Devours] multiplies it (the strongest link: 7 times chance); the unit holds its dot cell as a wall. Breakable: the enemy's one action can kill the unit between the two cards.",
 'AH': "[Holds the ground]'s tough units stand in the front cells; [Bleeds to win]'s hits that hurt every unit (its own too) then clear the enemy front row and leave [Holds the ground]'s units alive; [Holds the ground]'s terrain and heals keep the weak ones up.",
 'AI': "Both gain strength and defence, so there is almost no link between them but buffing the same units; terrain next to [Grows and changes shape]'s position-based units is the only chain.",
 'AJ': "[Sends you back] sends a unit back to hand and plays it again so its Place effect ([Holds the ground]'s defence or strength gain) goes off twice; [Holds the ground] improves the card while it waits in hand.",
 'AK': "[Strikes at once] summons units and [Holds the ground] makes them tougher as they arrive; [Strikes at once] moves units that [Holds the ground] has made tough; [Strikes at once]'s units that act at once strike with [Holds the ground]'s gain already on them.",
 'BC': "[Spends the dead]'s sacrifices and deaths set off [Poisons slowly]'s drawing and area damage (units that die draw cards; the dead summon units whose arrival [Poisons slowly]'s damage over time works on); [Spends the dead] kills a blocker and [Poisons slowly]'s hits finish the row.",
 'BD': "[Spends the dead]'s units that die come back and strike right away with [Meets you head on] (3.5 times chance); [Spends the dead]'s sacrifices and [Meets you head on]'s damage reduction and shields keep the rest of the row alive.",
 'BE': "[Burns from afar]'s area damage kills both sides' units and [Spends the dead] brings its own back (6 times chance); [Spends the dead]'s board wipe or kill clears the enemy front so [Burns from afar]'s ranged and instant strikes reach the back.",
 'BF': "[Spends the dead]'s board wipe or kill and [More than you can answer]'s moving of enemy units (5 times chance): [More than you can answer] pulls an enemy next to the wipe; [More than you can answer] plays [Spends the dead]'s summoners for free.",
 'BG': "Both sacrifice their own units, so they share the engine; [Devours] multiplies the strength of the units [Spends the dead] summons, and [Spends the dead]'s summons are what [Devours] banishes or moves.",
 'BI': "[Spends the dead] summons and sacrifices; [Grows and changes shape]'s units that cheat death or grow when a unit dies come back or get bigger; [Grows and changes shape]'s strength gain goes on [Spends the dead]'s summoned units (7 chains on 10+ cards).",
 'BJ': "[Spends the dead] kills the blocker, then [Sends you back]'s unit strikes right away through the empty cell; [Sends you back] sends [Spends the dead]'s summoners home to be played and summon again.",
 'BK': "[Spends the dead]'s kill or board wipe clears the facing unit and [Strikes at once]'s unit that acts the turn it arrives strikes through the gap; [Spends the dead]'s dead come back into [Strikes at once]'s damage to many.",
 'CD': "[Poisons slowly]'s area damage and [Meets you head on]'s extra turn: [Poisons slowly] strikes, [Meets you head on]'s unit acts again before the enemy answers; [Poisons slowly]'s damage clears the line for [Meets you head on]'s attack at once.",
 'CE': "Only small links: [Poisons slowly]'s discard feeds [Burns from afar]'s repeatable pings, and [Poisons slowly]'s drawing makes [Burns from afar]'s cards cheaper; the two do not change what each other's cards do.",
 'CF': "[Poisons slowly] draws cards and [More than you can answer] plays them for free (6 times chance) or copies them; [Poisons slowly]'s area damage and [More than you can answer]'s moving of enemy units put the enemy in the line the damage hits.",
 'CG': "[Poisons slowly]'s several attacks gain from [Devours]'s multiplied strength (2.6 times chance); [Poisons slowly]'s drawing feeds [Devours]'s sacrifices, whose death effects fire.",
 'CH': "[Poisons slowly]'s drawing and [Bleeds to win]'s hits that kill its own units: a death draws a card; [Poisons slowly]'s multiple attacks make [Bleeds to win]'s units die.",
 'CJ': "[Poisons slowly] discards cards; [Sends you back] returns a unit to hand and plays it again, and [Poisons slowly]'s several attacks strike again with [Sends you back]'s attack-right-away units.",
 'CK': "[Poisons slowly]'s damage over time or weakening and [Strikes at once]'s units that move or are summoned: [Poisons slowly] wears the row down and [Strikes at once] moves in; [Strikes at once]'s deaths draw cards.",
 'DE': "[Meets you head on]'s extra turn lets [Burns from afar]'s area damage and strikes go off again before the enemy answers; [Meets you head on]'s unit fights a chosen enemy and [Burns from afar] improves the card in hand; [Meets you head on]'s tough units stand while [Burns from afar]'s area damage clears.",
 'DF': "[Meets you head on] strikes at once at the enemy that [More than you can answer] moved in front of it (5 times chance); [Meets you head on]'s defence and damage reduction go on the free units [More than you can answer] puts into play.",
 'DG': "[Meets you head on] gives a unit a temporary bonus or defence and [Devours] multiplies it (16 and 7 times chance); the multiplied unit holds a front cell and [Meets you head on]'s extra turn spends it before the enemy answers.",
 'DH': "[Meets you head on]'s extra turn makes [Bleeds to win]'s hits go twice; [Meets you head on]'s damage reduction and shields make [Bleeds to win]'s hits that hurt its own side cost little, so [Bleeds to win] clears both rows and [Meets you head on]'s units live.",
 'DI': "[Meets you head on]'s extra turn or multiple attack levels up [Grows and changes shape]'s units that change shape; [Meets you head on]'s fight with a chosen enemy puts [Grows and changes shape]'s position-based units where they hit.",
 'DK': "[Meets you head on]'s extra turn makes [Strikes at once]'s area damage go again before the enemy answers; [Meets you head on]'s tough units stand while [Strikes at once] sacrifices its own; [Meets you head on]'s defence gain goes on [Strikes at once]'s units that move.",
 'EF': "[Burns from afar]'s area damage then [More than you can answer] moves enemy units into the line it hits (8 times chance); [More than you can answer] plays [Burns from afar]'s cards for free and copies them.",
 'EG': "[Burns from afar]'s damage kills units and [Devours] brings its own back (5.8 times chance); [Burns from afar]'s ranged hits clear the line; [Burns from afar]'s damage over time pairs with [Devours]'s.",
 'EH': "Both hurt every unit; [Burns from afar]'s ranged hits reach the back row while [Bleeds to win]'s hits that hurt its own side clear the front; [Burns from afar]'s cards cost less to play more of them.",
 'EI': "[Burns from afar]'s expensive cards and strikes meet [Grows and changes shape]'s growing units that cheat death and transform; [Burns from afar]'s damage kills a [Grows and changes shape] unit that comes back.",
 'EJ': "[Burns from afar]'s damage meets [Sends you back]'s silence and swaps (damage then silence 1.9 times chance); [Sends you back] sends a unit home and plays it again so [Burns from afar]'s improved card comes back; [Burns from afar]'s cheaper cards cost less to replay.",
 'EK': "[Burns from afar]'s small repeated damage and [Strikes at once]'s steal (6 times chance): [Burns from afar] weakens a unit and [Strikes at once] takes it; [Strikes at once] moves units into [Burns from afar]'s line of fire.",
 'FG': "[Devours] sacrifices a unit and [More than you can answer] repeats its death effect or copies it (2.6 times chance); [More than you can answer] moves enemy units into [Devours]'s row effects.",
 'FH': "[Bleeds to win]'s many small hits meet [More than you can answer]'s free plays and its moving of enemy units into the line of damage (8 times chance).",
 'FI': "[Grows and changes shape]'s strength and defence gain go on the units [More than you can answer] puts into play for free (2.4 times chance); [More than you can answer] moves enemy units into the line of [Grows and changes shape]'s units that act at once.",
 'FJ': '[Sends you back] sends a unit home and [More than you can answer] puts it back into play for free (7.8 times chance), so its Place effect fires again without paying; [More than you can answer] creates cards [Sends you back] then replays.',
 'FK': "[Strikes at once]'s sacrifices and [More than you can answer]'s repeats and copies: a [Strikes at once] unit dies and [More than you can answer] repeats its death effect (2.6 times chance); [Strikes at once]'s summons feed [More than you can answer]'s banish.",
 'GH': "[Devours] multiplies the strength of units [Bleeds to win] heals; [Devours]'s sacrifices feed [Bleeds to win]'s hits that hurt its own side, but little else links them.",
 'GI': "[Devours]'s sacrifices feed [Grows and changes shape]'s growing units; most links are buffs, not chains.",
 'GJ': "[Devours] multiplies the strength of a unit and [Sends you back] sends a unit home to play again (2.2 times chance); [Sends you back] replays [Devours]'s banished or sacrificed units.",
 'GK': "[Devours]'s banish and revive and [Strikes at once]'s summons: [Strikes at once] summons units that act at once, [Devours] multiplies them and sacrifices the spent ones (6 times chance for banish and summon).",
 'HI': "[Bleeds to win]'s hits that hurt its own side kill [Grows and changes shape]'s units that cheat death and come back, or grow when damaged without dying (5.6 times chance); [Bleeds to win]'s hits change [Grows and changes shape]'s units into their next shape.",
 'HJ': "[Bleeds to win]'s hits kill its own unit and [Sends you back] returns it to hand to play it again; [Bleeds to win]'s heals and revives bring it back; [Bleeds to win] discards, [Sends you back] replays.",
 'HK': "[Bleeds to win] brings back a unit that [Strikes at once] sacrificed (16 times chance, the strongest link of any pair); [Bleeds to win]'s many small hits and [Strikes at once]'s steal; [Strikes at once] moves units into [Bleeds to win]'s line of hits.",
 'IK': "[Strikes at once] sacrifices a [Grows and changes shape] unit that cheats death and it comes back (11 times chance); [Strikes at once]'s summons get [Grows and changes shape]'s strength and defence gain.",
 'JK': "[Sends you back] sends [Strikes at once]'s units home and plays them again, so [Strikes at once]'s arrival effects fire twice (3 times chance); [Sends you back]'s return of a unit attaches it again.",
}
by = collections.defaultdict(list)
for r in rows: by[r['pair']].append(r)
RANK = ['WEAK', 'OK', 'STRONG']
out = []
for pr in sorted(a + b for a in fac for b in fac if a < b):
    rs = [r for r in by.get(pr, []) if int(r['games']) >= 2]  # a link seen in one game alone may be chance
    S = sum(1 if r['text'].split(':')[0] != 'stronger' else (0.5 if sc(r) >= 3 else 0.25) for r in rs)
    known = [r for r in rs if n(r['p_cards']) and n(r['q_cards'])]
    B = sum(1 for r in known if min(n(r['p_cards']), n(r['q_cards'])) >= 10)
    rate = 'STRONG' if S >= 10 and B >= 3 else 'OK' if S >= 4 and B >= 1 else 'WEAK' if rs else 'NONE'
    if pr in LOWER and rate in ('STRONG', 'OK'): rate = RANK[RANK.index(rate) - 1]
    listed = fac[pr[0]]['partners'].count(pr[1] + ':') or fac[pr[1]]['partners'].count(pr[0] + ':')
    top = max(rs, key=lambda r: (sc(r) * max(1, min(n(r['p_cards']) or 10, n(r['q_cards']) or 10)) ** 0.5), default=None)
    topt = f"{top['p_concept']} ({top['p_cards']}) -> {top['q_concept']} ({top['q_cards']}), {top['cards_x_chance']} times chance, {top['games']} games" if top else ''
    out.append((pr, fac[pr[0]]['name'] + ' + ' + fac[pr[1]]['name'], 'partner' if listed else 'other', rate, round(S, 1), B, topt, HOW.get(pr, '')))
with open(os.path.join(HERE, '..', 'combos.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tfactions\tpartner\trating\tlinks\tbig_links\tstrongest_link\thow_it_plays\tlowered\ttest\n')
    for o in out: w.write('\t'.join(map(str, o)) + '\t' + LOWER.get(o[0], '') + '\t\n')
allc = collections.defaultdict(list)
for o in out:
    for f in o[0]: allc[f].append((o[3], o[0], o[2]))
for f in sorted(allc):
    good = [(p, t) for r_, p, t in sorted(allc[f]) if r_ in ('STRONG', 'OK')]
    print(f, fac[f]['name'], '| partners rated STRONG/OK:', sum(t == 'partner' for _, t in good), 'of', sum(t == 'partner' for _, _, t in allc[f]), '| all good pairs:', ' '.join(p + ('*' if t == 'partner' else '') for p, t in good))
print('no text:', [o[0] for o in out if o[3] in ('STRONG', 'OK') and not o[7]])
