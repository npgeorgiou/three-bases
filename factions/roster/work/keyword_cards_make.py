#!/usr/bin/env python3
"""Step 8.5: the cards of Spends the dead's keywords (Wake, Ebb, Burst, Offer).
Data below -> keyword_cards.tsv (for scripts) and ../keyword_cards.md (for Kaptain); then the checks.
Each card: keyword, name, cost, size, text, its extra effect as WHEN | WHAT | ON WHOM (empty when the card is only the
keyword), the point (the decision a player makes), src (a library card the idea comes from, else 'own'), rule (NEW RULE note).
Checks: 12+ cards per keyword, costs 1 to 6 all present, the keyword is in the text, no card text names its own keyword's
product ("the unit my Wake puts"), no two cards with the same WHEN+WHAT+ON WHOM, no WHEN+WHAT on more than 3 cards."""
import collections, csv, os, re, sys

C1, C2, C3, C4 = '1 cell', 'line of 2', 'line of 3', '2x2'
D = []


def add(kw, rows):
    for r in rows:
        r = list(r) + [''] * (10 - len(r))
        D.append((kw,) + tuple(r[:10]))


# name, cost, size, text, when, what, whom, point, src, rule
add('Wake', [
    ('Drift Sailor', 1, C1, 'Wake.', '', '', '', 'Holds a dot cheaply: when it dies the dot stays.', 'faeria: Laya, Lady of Sorrows', ''),
    ('Dock Warden', 2, C1, 'Wake. When I die, cards with Wake in your hand cost 1 less.', 'death', 'cost reduction', 'cards with Wake in hand', 'Let it die to make the next Wake cards cheap.', 'duelyst: Carrion Collector', ''),
    ('Salvage Diver', 2, C1, 'Wake. Place: return a unit that died this round to your hand.', 'place', 'return to hand', 'unit that died this round', 'Play it after a trade to get the loss back.', 'monster_train: Formless Child', ''),
    ('Black-Tide Priest', 3, C1, 'Wake. When I die, each ally beside my cell gains +1|+1 for good.', 'death', 'stat gain', 'allies beside my cell', 'Stand next to the units you want to grow.', 'monster_train: Bounty Stalker', ''),
    ('Gravewarden', 3, C1, 'Wake. When I die, the enemy unit facing me dies if its defence is no more than mine.', 'death', 'kill', 'enemy unit facing me', 'Faces the unit that cancels your dot: a strike on me clears it.', 'duelyst: Cacophynos', ''),
    ('Harbour Cutter', 3, C1, 'Wake. When an ally beside me dies, I strike the enemy unit facing me.', 'ally dies', 'strike', 'enemy unit facing me', 'Deaths next to it turn into hits on the front.', 'own', ''),
    ('Tidewall', 4, C2, 'Wake. While you hold my lane\'s base, I have +2 defence.', 'while', 'defence', 'me', 'Keeps a won lane hard to retake.', 'own', ''),
    ('Lantern Keeper', 4, C1, 'Wake. Place: put a card with Wake from your deck into your hand.', 'place', 'search deck', 'card with Wake', 'Finds the next piece of the lane.', 'duelyst: Nekomata', ''),
    ('Mourner', 4, C1, 'Wake. When I die, the ally behind me gains my strength and defence.', 'death', 'stat transfer', 'ally behind me', 'Put it in front of the unit you want to make big.', 'duelyst: Horror Burster', ''),
    ('Ferry Mother', 5, C1, 'Wake. Place: an ally with Wake in another lane is put in a free cell of my camp.', 'place', 'move between lanes', 'ally with Wake', 'Fills a lane that lost its units.', 'own', 'a unit changes lane by a special move; paying for it is not written'),
    ('Choir of Foam', 5, C3, 'Wake. When I die, every other unit in my lane dies.', 'death', 'kill', 'every other unit in my lane', 'Wipes the lane when you choose; your own units leave units behind.', 'duelyst: Blood Echoes', ''),
    ('Drowned Colossus', 6, C4, 'Wake. Place: put a copy of an ally with Wake from my lane into your hand.', 'place', 'copy to hand', 'ally with Wake', 'Pays off the cheap Wake units built before it.', 'runeterra: Warden\'s Prey', ''),
])
add('Ebb', [
    ('Ebbing Fisher', 1, C1, 'Ebb.', '', '', '', 'A cheap unit that pays its lane back when it dies.', 'faeria: Deathwish Ghoul', ''),
    ('Counting House', 2, C1, 'Ebb. Place: if my lane has no other unit, my lane gains 2 supply.', 'place', 'supply', 'my lane when empty', 'Restarts a lane that earns nothing.', 'own', ''),
    ('Overflow Weir', 2, C1, 'Ebb. Round start: the supply my lane would lose above 12 goes to carry-over.', 'round start', 'carry-over', 'you', 'Lets a full lane store its extra.', 'own', 'supply lost above 12 at round start goes to carry-over'),
    ('Salt Banker', 3, C1, 'Ebb. When an ally with Ebb dies, my lane gains supply equal to half my supply, rounded up.', 'ally dies', 'supply', 'my lane', 'A lane full of Ebb units pays out more with every death.', 'duelyst: Crystal Wisp', ''),
    ('Hollow Drummer', 3, C1, 'Ebb. When an ally in my lane dies, I gain +1 strength.', 'ally dies', 'strength', 'me', 'Grows while the lane trades.', 'runeterra: Tortured Prodigy', ''),
    ('Brine Keeper', 3, C1, 'Ebb. When I die, draw 1 card if my lane has 6 or more supply.', 'death', 'draw', 'you', 'Keep the lane stocked and its death gives a card.', 'runeterra: Ceaseless Sentry', ''),
    ('Debt Collector', 4, C1, 'Ebb. While I am in play, units you place in my lane cost 1 less, never under 1.', 'while', 'cost reduction', 'units placed in my lane', 'Makes a lane cheap to fill.', 'own', ''),
    ('Altar Mason', 4, C2, 'Ebb. Place: an ally of your choice in my lane dies; my lane gains its supply.', 'place', 'kill and gain supply', 'chosen ally', 'Turns a big ally into supply.', 'marvel_snap: Altar of Death', ''),
    ('Wrecker', 4, C1, 'Ebb. Place: the enemy unit facing me dies if its supply is no more than my lane\'s supply.', 'place', 'kill', 'enemy unit facing me', 'A stocked lane buys a kill.', 'stormbound: Broken Truce', ''),
    ('Carrier Heron', 5, C1, 'Ebb. Place: move up to 3 supply from one lane to another.', 'place', 'move supply between lanes', 'two lanes', 'Feeds the lane you are losing.', 'own', 'supply moved between lanes'),
    ('Mothertide', 5, C3, 'Ebb. While my lane has 8 or more supply, I have +2|+2.', 'while', 'stat gain', 'me', 'Reward for storing supply.', 'own', ''),
    ('Pale Treasurer', 6, C4, 'Ebb. Place: my lane\'s supply is doubled (up to 12).', 'place', 'supply multiply', 'my lane', 'Cash in the supply the cheaper cards built.', 'own', ''),
])
add('Burst', [
    ('Powder Mate', 1, C1, 'Burst.', '', '', '', 'A cheap unit that punishes the enemy for killing it.', 'duelyst: Gnasher', ''),
    ('Fuse Carrier', 2, C1, 'Burst. Place: I strike the enemy unit facing me.', 'place', 'strike', 'enemy unit facing me', 'Hits the unit that holds the dot.', 'own', ''),
    ('Vault Keeper', 2, C1, 'Burst. Place: put a card with Burst from your deck into your hand.', 'place', 'search deck', 'card with Burst', 'Finds the next Burst card.', 'duelyst: Nekomata', ''),
    ('Powder Quartermaster', 3, C1, 'Burst. When I die, cards with Burst in your hand cost 1 less.', 'death', 'cost reduction', 'cards with Burst in hand', 'Let it die to make the next Burst cards cheap.', 'duelyst: Carrion Collector', ''),
    ('Mourner Sapper', 3, C1, 'Burst. When an ally beside me dies, I gain its defence.', 'ally dies', 'defence', 'me', 'Grows from the ally next to it, so its Burst grows.', 'monster_train: Antumbra Morsel', ''),
    ('Pyre Hound', 3, C1, 'Burst. While the enemy holds my lane\'s base, I have +2 strength.', 'while', 'strength', 'me', 'Helps take back a lane.', 'own', ''),
    ('Trench Chaplain', 3, C1, 'Burst. When I die, the ally behind me gains +2 strength for good.', 'death', 'stat gain', 'ally behind me', 'Put it in front of the ally you want to grow.', 'monster_train: Bounty Stalker', ''),
    ('Cairn Gun', 4, C2, 'Burst. Allies with Burst beside me have +1 strength.', 'while', 'strength', 'allies with Burst beside me', 'Builds a row of Burst units.', 'own', ''),
    ('Grasp Priest', 4, C1, 'Burst. Allies with Burst in my lane have +1 defence.', 'while', 'defence', 'allies with Burst in my lane', 'More defence means more damage when a Burst unit dies.', 'duelyst: Grasp of Agony', ''),
    ('Spotter', 4, C1, 'Burst. When I die, I return to your hand if I stood in the front row.', 'death', 'return to hand', 'me', 'A front unit that comes back to hand to be placed again.', 'duelyst: Snow Chaser', ''),
    ('Debris Seer', 5, C2, 'Burst. Place: one enemy unit I could strike takes damage equal to the number of allies that died this round.', 'place', 'damage by deaths this round', 'one enemy unit in reach', 'Pays off a round of trades.', 'monster_train: Devourer of Death', ''),
    ('Wreckage Lord', 6, C4, 'Burst. Place: I deal damage equal to my defence to every other unit in my lane, ally or enemy.', 'place', 'damage', 'every other unit in my lane', 'A lane wipe that costs your own units too.', 'faeria: Plague Bearer', ''),
])
add('Offer', [
    ('Pale Acolyte', 1, C1, 'Offer 1.', '', '', '', 'Trade a cheap ally for a unit that is strong for its cost.', 'runeterra: Amalgamation Of Vile Rites', ''),
    ('Marrow Smith', 2, C1, 'Offer 1. Draw 1 card.', 'place', 'draw', 'you', 'The ally is paid back with a card.', 'monster_train: Imp-portant Work', ''),
    ('Hungry Knight', 3, C1, 'Offer 1. I gain the strength and defence of the ally that died.', 'place', 'stat gain', 'me', 'Give up your biggest ally to get a big unit.', 'monster_train: Antumbra Morsel', ''),
    ('Echo Priest', 3, C1, 'Offer 1. The Place effect of the ally that died happens again.', 'place', 'repeat Place effect', 'the dead ally', 'Give up the ally whose Place effect you want twice.', 'stormbound: Final Sacrifice', ''),
    ('Gravecaller', 4, C1, 'Offer 1. The ally that died goes to your hand.', 'place', 'return to hand', 'the dead ally', 'Give up an ally to place it again later.', 'monster_train: Cannibalize', ''),
    ('Tithe Collector', 4, C1, 'Offer 1. Cards with Offer in your hand cost 1 less.', 'place', 'cost reduction', 'cards with Offer in hand', 'Chain several Offer cards in one round.', 'duelyst: Darkfire Sacrifice', ''),
    ('Ash Mason', 4, C2, 'Offer 2. My lane gains the supply of the allies that died.', 'place', 'supply', 'my lane', 'Turns two units into the supply for the next play.', 'marvel_snap: Altar of Death', ''),
    ('Reborn Rite', 4, C1, 'Offer 1. At the next round start the ally that died comes back in its cell with +1|+1, if the cell is free.', 'place', 'revive', 'the dead ally', 'Give up an ally now to have a bigger one next round.', 'duelyst: Consuming Rebirth', ''),
    ('Unbirth Matron', 5, C2, 'Offer 2. A unit is put in the cell of each ally that died, with half the strength and defence that ally had.', 'place', 'summon', 'cells of the dead allies', 'Turns two units into two smaller ones in the same cells.', 'duelyst: Abhorrent Unbirth', ''),
    ('Black Vigil', 5, C1, 'Offer 2. Destroy an enemy unit in my lane whose defence is no more than the combined defence of the allies that died.', 'place', 'kill', 'chosen enemy unit', 'The bigger the allies you give up, the bigger the kill.', 'stormbound: Toxic Sacrifice', ''),
    ('Endless Tithe', 6, C4, 'Offer 2. Allies in my lane gain +1|+1 for each ally that has died this round.', 'place', 'stat gain', 'allies in my lane', 'Pays off a round of trades.', 'gwent: Glustyworp', ''),
    ('Reaper Choir', 6, C4, 'Offer 3. I deal damage equal to my strength to every enemy unit I could strike.', 'place', 'damage by own strength', 'every enemy unit I could strike', 'Three allies given up for one hit on everything in reach.', 'duelyst: Abhorrent Unbirth', ''),
])

here = os.path.dirname(os.path.abspath(__file__))
RULES = {r['keyword']: r['rule'] for r in csv.DictReader(open(os.path.join(here, '..', 'keywords.tsv')), delimiter='\t')}
KW = ['Wake', 'Ebb', 'Burst', 'Offer']
bad = []
by_kw = collections.defaultdict(list)
for r in D:
    kw, name, cost, size, text, when, what, whom, point, src, rule = r
    by_kw[kw].append(r)
    if kw not in text:
        bad.append(f'{name}: keyword {kw} not in its text')
    if re.search(r'\b(my|the units? my) (Wake|Ebb|Burst|Offer|Spawn)\b', text.replace(f'Offer {1}', '')) and 'cards with' not in text:
        bad.append(f'{name}: names what its keyword makes')
    if not point:
        bad.append(f'{name}: no point')
    if re.search(r'of your choice|\bchoose\b', text) and re.search(r'^[^:]*\b(dies|die)\b[^:]*,|round end|When (I|an ally[^,]*) dies?,[^.]*(choice|choose)', text) and not text.split('.')[1:2][0:1] == ['Place']:
        bad.append(f'{name}: a choice where nobody acts')
    if re.search(r'\b(marked?|curse[ds]?|tagged?)\b|when it dies', text):
        bad.append(f'{name}: marks a unit')
    if re.search(r'\b(every|each|all)\b.*\b(combined|total|number of)\b|\b(combined|total|number of)\b.*\b(every|each|all)\b', text) :
        bad.append(f'{name}: added-up amount on many units')
    if '1 damage' in text or 'flat' in text:
        bad.append(f'{name}: flat number')
for kw, rows in by_kw.items():
    if len(rows) < 12:
        bad.append(f'{kw}: only {len(rows)} cards')
    if {r[2] for r in rows} != {1, 2, 3, 4, 5, 6}:
        bad.append(f'{kw}: costs {sorted({r[2] for r in rows})}')
names = [r[1] for r in D]
bad += [f'{n}: name twice' for n in set(names) if names.count(n) > 1]
w3, w2 = collections.defaultdict(list), collections.defaultdict(list)
for r in D:
    if r[5]:
        w3[(r[5], r[6], r[7])].append(r[1])
        w2[(r[5], r[6])].append(r[1])
bad += [f'same WHEN+WHAT+ON WHOM {k}: {v}' for k, v in w3.items() if len(v) > 1]
bad += [f'WHEN+WHAT on {len(v)} cards {k}: {v}' for k, v in w2.items() if len(v) > 3]

with open(os.path.join(here, 'keyword_cards.tsv'), 'w') as f:
    f.write('keyword\tname\tcost\tsize\ttext\twhen\twhat\ton_whom\tpoint\tsrc\tnew_rule\n')
    for r in D:
        f.write('\t'.join(str(x) for x in r) + '\n')

out = ['# Spends the dead: cards for its keywords (step 8.5)',
       'Cost, shape, text and the point of each card. Strength and defence are set when the faction\'s cards are made, after each keyword gets its value (summary/09).',
       'Cards with a rule the game lacks, and the library cards the ideas come from, are listed at the end; the rest is Claude\'s own.', '']
for kw in KW:
    out.append(f'## {kw}')
    out.append(RULES[kw])
    for r in sorted(by_kw[kw], key=lambda x: (x[2], x[1])):
        out.append(f'- {r[1]}, cost {r[2]}, {r[3]}: {r[4]} Point: {r[8]}')
    out.append('')
out.append('## Rules the game lacks')
out += [f'- {r[1]}: {r[10]}' for r in D if r[10]]
out.append('')
out.append('## Ideas from library cards')
out += [f'- {r[1]}: {r[9]}' for r in D if r[9] not in ('', 'own')]
open(os.path.join(here, '..', 'keyword_cards.md'), 'w').write('\n'.join(out) + '\n')

print(len(D), 'cards')
print('\n'.join(bad) if bad else 'checks OK')
sys.exit(1 if bad else 0)
