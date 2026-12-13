#!/usr/bin/env python3
"""Cost against benefit, in supply: the quick first check for keywords (step 8.3) and cards (step 8.6), before real games
(kwtest.js), which decide. A card gives, counting what it takes from the enemy, 1 to 2 times what it pays (Kaptain's
rule). A keyword gives over a unit's life a third to 3 times its budget: only the plainly wrong are caught here, and
its budget is then set by real games (kwtest.js --price).
A card's value line:    "gives: body 2 + unit 6 ; pays: cost 2"        (2 + 6 = 8 against 2: ratio 4, too strong)
A keyword's value line: "each: supply 3 ; times: 0.5 ; budget: 1"   (what it gives each time its moment happens, how many
times that happens while one unit lives, and the supply its card gives up in stats for it, summary/09: a stat point is
worth half a supply). "times" is TIMES[moment] unless the line gives a number and a reason: "times: 2 (B's own cards
kill its units every round)".
Terms (N is a number; each adds N times its rate to what is given or paid):"""
import re

# a stat point is worth half a supply: summary/09 gives a cost-S unit about 2 stat points for each supply
RATE = {
    'body': 1,      # the card's own unit: its cost
    'unit': 1,      # a unit put on the board or copied: its cost
    'stat': 0.5,    # +1 strength or defence, mine
    'supply': 1,    # lane supply gained
    'carry': 1,     # carry-over gained
    'cheaper': 1,   # supply saved on a cost
    'draw': 2,      # a card drawn (Claude's guess until games measure it)
    'kill': 1,      # an enemy unit killed or banished: its cost
    'return': 1,    # an enemy unit sent back to hand: its cost, which he pays again
    'damage': 0.5,  # damage that does not kill, or strength or defence taken from an enemy
    'action': 1,    # a free action (an attack or a move that costs nothing): the supply it would cost
    'cost': 1,      # paid: the printed cost
    'ally': 1,      # paid: an ally of mine killed or used up: its cost
    'drawback': 0.5,  # paid: stat points a drawback gives up (Immobile is 2)
}
__doc__ += '\n' + '\n'.join(f'  {k}: {v}' for k, v in RATE.items())

# how many times each moment happens while one unit lives (about 2 rounds until games measure it), from the baseline
# (work/moments/report.md, per game for both players: placed 24-28, attacks 12-28, enemy deaths 10-15, bases change
# owner 11-16 over 3 lanes, a player passes 29-39, spells 5-11, units hit and survive 5-19, rounds 7-10)
TIMES = {
    'round end': 2, 'a unit is placed': 1, 'a unit dies': 0.5, 'my unit kills': 0.5,
    'a unit attacks or strikes': 1, 'a unit is hit and survives': 0.5, 'a base changes owner': 0.5,
    'a player passes': 4, 'a card is drawn': 1, 'a spell of mine targets my unit': 0.3, 'carry-over is gained': 1,
    'carry-over is spent': 0.5, 'a unit moves': 0.2, 'a unit returns to hand': 0.2, 'a card is made cheaper': 1,
}
TERM = re.compile(r'^\s*(\w+)\s+(\d+(?:\.\d+)?)\s*$')


def total(s, side):
    """Adds up 'body 2 + unit 6'; returns (sum, problems)."""
    n, bad = 0.0, []
    for t in [x for x in re.split(r'\s*\+\s*', s.strip()) if x]:
        m = TERM.match(t)
        if not m or m.group(1) not in RATE:
            bad.append(f'{side}: "{t}" is not a term ({", ".join(RATE)})')
            continue
        n += RATE[m.group(1)] * float(m.group(2))
    return n, bad


def parts(line):
    return {k.strip(): v.strip() for k, v in (p.split(':', 1) for p in line.split(';') if ':' in p)}


def card(line):
    """A card's value line: (ratio, problems)."""
    p = parts(line)
    if 'gives' not in p or 'pays' not in p:
        return 0, ['value line needs "gives: ... ; pays: ..."']
    g, b1 = total(p['gives'], 'gives')
    c, b2 = total(p['pays'], 'pays')
    bad = b1 + b2
    if c <= 0:
        return 0, bad + ['pays nothing']
    r = g / c
    if r > 2:
        bad.append(f'gives {g:g} for {c:g}: {r:.1f} times its cost, at most 2')
    if r < 1:
        bad.append(f'gives {g:g} for {c:g}: less than it costs')
    return r, bad


def keyword(line, moment):
    """A keyword's value line: (ratio, problems). What it gives over a unit's life is a third to 3 times its budget."""
    p = parts(line)
    if 'each' not in p or 'budget' not in p:
        return 0, ['value line needs "each: ... ; budget: N" (and "times: N (reason)" to change TIMES)']
    e, bad = total(p['each'], 'each')
    t = p.get('times', '')
    if t:
        m = re.match(r'^(\d+(?:\.\d+)?)\s*\((.+)\)$', t)
        if not m:
            return 0, bad + [f'times "{t}" needs a number and a reason in brackets']
        times = float(m.group(1))
    elif moment in TIMES:
        times = TIMES[moment]
    else:
        return 0, bad + [f'no TIMES for moment "{moment}": give "times: N (reason)"']
    try:
        budget = float(p['budget'])
    except ValueError:
        return 0, bad + [f'budget "{p["budget"]}" is not a number']
    g = e * times
    if budget <= 0:
        return 0, bad + ['budget must be above 0']
    r = g / budget
    if r > 3:
        bad.append(f'gives {g:g} over a unit\'s life for a budget of {budget:g}: {r:.1f} times, at most 3 (raise the budget to {g / 3:g} or give less)')
    if r < 1 / 3:
        bad.append(f'gives {g:g} over a unit\'s life for a budget of {budget:g}: under a third of what it costs')
    return r, bad


if __name__ == '__main__':
    assert card('gives: body 2 + unit 6 ; pays: cost 2')[1], 'Kaptain: a cost-2 copy of a cost-6 unit is too strong'
    assert card('gives: body 3 + return 5 ; pays: cost 3')[1], 'Kaptain: a cost-3 card that sends back a cost-5 unit is too strong'
    assert not card('gives: body 3 + return 3 ; pays: cost 3')[1]
    assert keyword('each: supply 1 ; budget: 2', 'a base changes owner')[1], 'Kaptain: 1 supply when a base is taken is too little for its price'
    assert not keyword('each: supply 3 ; budget: 2', 'a base changes owner')[1], 'real games: 3 supply when a base is taken fits a budget of 2'
    print(__doc__)
