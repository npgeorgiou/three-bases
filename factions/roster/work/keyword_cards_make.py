#!/usr/bin/env python3
"""Step 8.5: the cards of Spends the dead's 6 signature keywords.
Data below -> keyword_cards.tsv (for scripts) and ../keyword_cards.md (for Kaptain); then the checks.
Each card: keyword, name, cost, size, text, then its extra effect as WHEN | WHAT | ON WHOM (empty when the card
is only keywords), then 'src' (a library card the idea comes from, else 'own') and 'rule' (NEW RULE note).
Checks: 12+ cards per keyword, costs 1 to 6 all present, the keyword is in the text, no two cards with the same
WHEN+WHAT+ON WHOM, no WHEN+WHAT on more than 3 cards."""
import collections, os, sys

C1, C2, C3, C4 = '1 cell', 'line of 2', 'line of 3', '2x2'
D = []  # (keyword, name, cost, size, text, when, what, whom, src, rule)


def add(kw, rows):
    for r in rows:
        r = list(r) + [''] * (9 - len(r))
        D.append((kw,) + tuple(r[:9]))


add('Wake', [
    ('Drift Sailor', 1, C1, 'Wake.', '', '', '', 'faeria: Laya, Lady of Sorrows', ''),
    ('Shoal Pair', 2, C2, 'Wake. My Wake puts a unit in each cell I covered.', 'death', 'summon', 'each cell I covered', 'own',
     'Wake on a unit of several cells: one unit per cell it covered'),
    ('Dawn Tender', 2, C1, 'Wake. Place: the ally behind me gains Wake.', 'place', 'grant keyword', 'ally behind me', 'own', ''),
    ('Gravel Hound', 2, C1, 'Wake. When the unit my Wake puts arrives, it strikes the enemy unit facing it.', 'wake unit arrives', 'strike', 'enemy facing the new unit', 'own', ''),
    ('Tide Husk', 2, C1, 'Wake. Round end: I die.', 'round end', 'die', 'me', 'own', ''),
    ('Reef Sentry', 3, C1, 'Wake. The unit my Wake puts has 1 shield.', 'death', 'shield', 'the new unit', 'own', ''),
    ('Tidal Sapper', 3, C1, 'Wake. When I die, I strike the enemy unit facing me.', 'death', 'strike', 'enemy facing me', 'own', ''),
    ('Pale Lantern', 3, C1, 'Wake. When I die, a second 1-cost 1|2 unit is put in the free cell behind me.', 'death', 'summon', 'cell behind me', 'faeria: Manta Rider', ''),
    ('Hollow Bell', 4, C2, 'Wake. While the enemy holds my lane\'s base, I have +2 defence.', 'while', 'defence', 'me', 'own', ''),
    ('Slack Water', 4, C1, 'Wake. When an ally in my lane dies, I gain +1 strength.', 'ally dies', 'strength', 'me', 'own', ''),
    ('Ferry Mother', 5, C1, 'Wake. Place: an ally with Wake in another lane is put in a free cell of my camp.', 'place', 'move between lanes', 'ally with Wake', 'own',
     'a unit changes lane by a special move; the rule for payment is not written'),
    ('Marrow Choir', 6, C4, 'Wake. Place: every ally with Wake in my lane gains +1|+1.', 'place', 'stat gain', 'allies with Wake', 'own', ''),
])
add('Ebb', [
    ('Ebbing Fisher', 1, C1, 'Ebb.', '', '', '', 'faeria: Deathwish Ghoul', ''),
    ('Slow Tide', 2, C1, 'Ebb. If I die in the back row, my lane gains 2 supply instead.', 'death', 'supply', 'my lane, back row', 'own', ''),
    ('Gleaner', 2, C1, 'Ebb. Place: if my lane has 4 or less supply, it gains 1.', 'place', 'supply', 'my lane', 'own', ''),
    ('Overflow Weir', 2, C1, 'Ebb. Round start: the supply my lane would lose above 12 goes to carry-over.', 'round start', 'carry-over', 'player', 'own',
     'the supply lost above 12 at round start goes to carry-over instead'),
    ('Salt Banker', 3, C1, 'Ebb. When I die, a lane of your choice gains the supply instead.', 'death', 'supply', 'a lane of your choice', 'own', ''),
    ('Brine Spitter', 3, C1, 'Ebb. Place: I strike the enemy unit facing me.', 'place', 'strike', 'enemy facing me', 'own', ''),
    ('Neap Warden', 3, C1, 'Ebb. While my lane has 6 or more supply, I have +2 strength.', 'while', 'strength', 'me', 'own', ''),
    ('Debt Collector', 4, C1, 'Ebb. While I am in play, units you place in my lane cost 1 less, never under 1.', 'while', 'cost reduction', 'units placed in my lane', 'own', ''),
    ('Reservoir Keeper', 4, C2, 'Ebb. Place: every ally in my row gains 1 shield.', 'place', 'shield', 'allies in my row', 'own', ''),
    ('Tithe Drum', 5, C1, 'Ebb. When I die, if my lane has 8 or more supply, draw 1 card.', 'death', 'draw', 'you', 'own', ''),
    ('Sluice Gate', 5, C2, 'Ebb. While I am in play, allies with Ebb in my lane give 1 more supply at round start.', 'while', 'supply', 'allies with Ebb', 'own', ''),
    ('Drowned Treasurer', 6, C4, 'Ebb. Round end: if two or more allies in my lane died this round, my lane gains 3 supply.', 'round end', 'supply', 'my lane', 'own', ''),
])
add('Burst', [
    ('Powder Mate', 1, C1, 'Burst.', '', '', '', 'duelyst: Gnasher', ''),
    ('Fuse Brother', 2, C1, 'Burst. Place: I deal 1 damage to the enemy unit facing me.', 'place', 'damage', 'enemy facing me', 'own', ''),
    ('Powder Keg', 2, C1, 'Burst. Place: I deal 1 damage to every unit beside me, ally or enemy.', 'place', 'damage', 'every unit beside me', 'faeria: Plague Bearer', ''),
    ('Powder Reaver', 3, C1, 'Ranged. Burst.', '', '', '', 'own', ''),
    ('Powder Priest', 3, C1, 'Offer. Burst.', '', '', '', 'own', ''),
    ('Blast Cloak', 3, C1, 'Burst. When I die, my other allies in my lane gain 1 shield.', 'death', 'shield', 'allies in my lane', 'own', ''),
    ('Wave Breaker', 3, C1, 'Burst. When I die, I push the enemy unit facing me one row back, if that cell is free.', 'death', 'push', 'enemy facing me', 'own', ''),
    ('Brazen Drummer', 4, C1, 'Burst. While I am in the front row, allies in my row have +1 strength.', 'while', 'strength', 'allies in my row', 'own', ''),
    ('Cairn Gun', 4, C2, 'Burst. Allies with Burst beside me have +1 strength.', 'while', 'strength', 'allies with Burst beside me', 'own', ''),
    ('Spotter\'s Regret', 4, C1, 'Burst. When I die, if my Burst damaged two or more enemy units, I return to your hand.', 'death', 'return to hand', 'me', 'own',
     'a unit that dies goes to the hand instead of the discard pile'),
    ('Last Salute', 5, C3, 'Burst. Place: every ally in my row gains Burst.', 'place', 'grant keyword', 'allies in my row', 'own', ''),
    ('Reckoning Hulk', 6, C4, 'Burst. When I die, every unit in my lane dies.', 'death', 'kill', 'every unit in my lane', 'own', ''),
])
add('Rise', [
    ('Tide Walker', 1, C1, 'Rise.', '', '', '', 'own', ''),
    ('Drifting Shade', 2, C1, 'Rise. If my cell is taken, I come back in a free cell beside it.', 'death', 'move', 'me', 'own', ''),
    ('Salt Pilgrim', 2, C1, 'Rise. Place: I swap cells with an ally beside me.', 'place', 'swap cells', 'ally beside me', 'own', ''),
    ('Pale Tithe', 3, C1, 'Rise. When I come back, my lane gains 1 supply.', 'comes back', 'supply', 'my lane', 'own', ''),
    ('Sodden Sentinel', 3, C1, 'Rise. I come back with 2 shields instead.', 'death', 'shield', 'me', 'own', ''),
    ('Marsh Wraith', 3, C1, 'Rise. When I die, I deal 1 damage to the enemy unit facing me.', 'death', 'damage', 'enemy facing me', 'own', ''),
    ('Sister Wave', 3, C1, 'Rise. When another ally with Rise comes back, I gain 1 shield.', 'ally comes back', 'shield', 'me', 'own', ''),
    ('Revenant Knight', 4, C1, 'Rise. When I come back, I strike the enemy unit facing me.', 'comes back', 'strike', 'enemy facing me', 'own', ''),
    ('Drowned Standard', 4, C1, 'Rise. When I come back, allies beside me gain +1 strength.', 'comes back', 'strength', 'allies beside me', 'own', ''),
    ('Hollow Crown', 5, C1, 'Rise. If I die while the enemy holds my lane\'s base, I come back at once.', 'death', 'return at once', 'me', 'own',
     'coming back before the next round start'),
    ('Keeper of Returns', 5, C2, 'Rise. When I come back, allies with Rise in my lane gain 1 shield.', 'comes back', 'shield', 'allies with Rise', 'own', ''),
    ('Ashen Mother', 6, C4, 'Rise. When I come back, a 1-cost 1|2 unit is put in each free cell beside me.', 'comes back', 'summon', 'cells beside me', 'own', ''),
])
add('Offer', [
    ('Willing Pyre', 1, C1, 'Offer.', '', '', '', 'own', ''),
    ('Cutpurse Priest', 2, C1, 'Offer. If an ally died to it, draw 1 card.', 'place', 'draw', 'you', 'own', ''),
    ('Ferryman\'s Apprentice', 2, C1, 'Offer. A 1-cost 1|2 unit is put in the cell of the ally that died.', 'place', 'summon', 'cell of the ally that died', 'own', ''),
    ('Gleeful Butcher', 3, C1, 'Offer. If an ally died to it, I gain +1|+1.', 'place', 'stat gain', 'me', 'own', ''),
    ('Reckoner', 3, C1, 'Offer. The enemy unit facing the ally that died takes 2 damage.', 'place', 'damage', 'enemy facing the dead ally', 'own', ''),
    ('Bulwark Penitent', 3, C1, 'Offer. If the ally that died stood in the front row, I gain +2 defence.', 'place', 'defence', 'me', 'own', ''),
    ('Tide Penitent', 3, C1, 'Offer. Rise.', '', '', '', 'own', ''),
    ('Altar Mason', 4, C2, 'Offer. My lane gains the supply of the ally that died.', 'place', 'convert supply', 'my lane', 'own', ''),
    ('Lantern Midwife', 4, C1, 'Offer. The ally that died goes to your hand instead of the discard pile.', 'place', 'return to hand', 'the dead ally', 'own',
     'a unit that dies goes to the hand instead of the discard pile'),
    ('Bridge Priest', 5, C1, 'Offer. My Offer can choose an ally in any lane.', 'place', 'choose any lane', 'ally in any lane', 'own',
     'a Place effect that reaches another lane'),
    ('Doubling Hierophant', 6, C4, 'Offer. While I am in play, death effects of my allies in my lane happen twice.', 'while', 'repeat death effects', 'allies in my lane', 'own',
     'a death effect that happens twice'),
    ('Hungry Idol', 6, C4, 'Offer. Allies in my lane gain +1|+1 for each ally that has died this round.', 'place', 'stat gain', 'allies in my lane', 'own', ''),
])
add('Spawn', [
    ('Brood Mite', 1, C1, 'Spawn. I can\'t attack.', 'while', 'can\'t attack', 'me', 'own', ''),
    ('Reed Midwife', 2, C1, 'Spawn.', '', '', '', 'own', ''),
    ('Shore Matron', 3, C1, 'Spawn. The units my Spawn puts have 1 shield.', 'place', 'shield', 'the spawned units', 'own', ''),
    ('Brood Sack', 3, C1, 'Spawn. When I die, the units my Spawn put gain +1 strength.', 'death', 'strength', 'the spawned units', 'own', ''),
    ('Back-Row Brooder', 3, C1, 'Spawn. While I am in the back row, allies beside me have +1 defence.', 'while', 'defence', 'allies beside me', 'own', ''),
    ('Dread Brooder', 3, C1, 'Spawn. Offer.', '', '', '', 'own', ''),
    ('Wide Sower', 4, C2, 'Spawn. My Spawn also puts a unit in each free cell behind me.', 'place', 'summon', 'cells behind me', 'own', ''),
    ('Feeding Hatchery', 4, C1, 'Spawn. Round end: an ally beside me of your choice dies; I gain +1|+1.', 'round end', 'kill', 'ally beside me', 'own', ''),
    ('Plague Hatcher', 4, C1, 'Spawn. When an ally beside me dies, I deal 1 damage to the enemy unit facing me.', 'ally dies', 'damage', 'enemy facing me', 'own', ''),
    ('Swarm Mother', 5, C1, 'Spawn. Place: the units my Spawn puts gain Wake.', 'place', 'grant keyword', 'the spawned units', 'own', ''),
    ('Tide Banker', 5, C1, 'Spawn. Place: carry-over gains 1 supply for each unit my Spawn puts.', 'place', 'carry-over', 'player', 'own', ''),
    ('Mass Hatchery', 6, C4, 'Spawn. My Spawn puts a unit in every free cell around me, in any row.', 'place', 'summon', 'cells around me', 'own', ''),
])

RULES = {
    'Wake': 'When I die, a 1-cost 1|2 unit is put in my cell.',
    'Ebb': 'When I die, my lane gains 1 supply (up to 12).',
    'Burst': 'When I die, I deal 1 damage to every enemy unit I could strike.',
    'Rise': 'When I die, I come back in my cell at the next round start with 1 shield, if the cell is free, and lose Rise.',
    'Offer': 'Place: an ally in my lane of your choice dies.',
    'Spawn': 'Place: put a 1-cost 1|2 unit in each free cell beside me in my row.',
}

bad = []
by_kw = collections.defaultdict(list)
for r in D:
    by_kw[r[0]].append(r)
    if r[0] not in r[4] and not (r[0] == 'Burst' and 'Burst' in r[4]):
        bad.append(f'{r[1]}: keyword {r[0]} not in its text')
for kw, rows in by_kw.items():
    if len(rows) < 12:
        bad.append(f'{kw}: only {len(rows)} cards')
    if {r[2] for r in rows} != {1, 2, 3, 4, 5, 6}:
        bad.append(f'{kw}: costs {sorted({r[2] for r in rows})}')
names = [r[1] for r in D]
for n in names:
    if names.count(n) > 1:
        bad.append(f'{n}: name twice')
w3 = collections.defaultdict(list)
w2 = collections.defaultdict(list)
for r in D:
    if r[5]:
        w3[(r[5], r[6], r[7])].append(r[1])
        w2[(r[5], r[6])].append(r[1])
for k, v in w3.items():
    if len(v) > 1:
        bad.append(f'same WHEN+WHAT+ON WHOM {k}: {v}')
for k, v in w2.items():
    if len(v) > 3:
        bad.append(f'WHEN+WHAT on {len(v)} cards {k}: {v}')

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, 'keyword_cards.tsv'), 'w') as f:
    f.write('keyword\tname\tcost\tsize\ttext\twhen\twhat\ton_whom\tsrc\tnew_rule\n')
    for r in D:
        f.write('\t'.join(str(x) for x in r) + '\n')

out = ['# Spends the dead: cards for its 6 signature keywords (step 8.5)',
       'Cost, shape and text only. Strength and defence are set when the faction\'s cards are made, after each keyword gets its value (summary/09).',
       'A card with a rule the game lacks is listed at the end. Library cards an idea comes from are listed at the end; the rest is Claude\'s own.', '']
for kw in RULES:
    out.append(f'## {kw}')
    out.append(f'{RULES[kw]}')
    for r in sorted(by_kw[kw], key=lambda x: (x[2], x[1])):
        out.append(f'- {r[1]}, cost {r[2]}, {r[3]}: {r[4]}')
    out.append('')
out.append('## Rules the game lacks')
out += [f'- {r[1]}: {r[9]}' for r in D if r[9]]
out.append('')
out.append('## Ideas from library cards')
out += [f'- {r[1]}: {r[8]}' for r in D if r[8] not in ('', 'own')]
open(os.path.join(here, '..', 'keyword_cards.md'), 'w').write('\n'.join(out) + '\n')

print(len(D), 'cards')
print('\n'.join(bad) if bad else 'checks OK')
sys.exit(1 if bad else 0)
