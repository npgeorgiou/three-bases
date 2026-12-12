"""Step 8.2: picks each faction's keyword synergies, by script, from the synergies real cards really link
(real_links.py). Run: python3 keyword_pick.py [letter ...] (or check: the picks Kaptain judged are still picked);
prints, per faction, the picked synergies with their score, the game moment their real cards link through, and their
real card pairs; Claude writes each picked synergy's rule.
Every synergy is about something this game has (step 2 left out every concept the game lacks), so none is left out here
but stats-only pairs (STATS below) and those real cards link in fewer than 2 games (tribe tags, hits on the player or hero and life totals not counted).
Score = games x (0.5 + share of its links where one card sets the other off: WORKS below), x 1.5 when no other
faction has the synergy (so each faction gets keywords of its own), x 1.5 for each of its concepts in the faction's
kernel (so the keywords say what the faction does).
The moment: the game moment (MOMENT below, every moment this game has) its real links name most; "any" when they name
none, and the rule's writer then picks the game moment that fits.
Each faction takes PICK synergies, best score first; a synergy is skipped when a picked one already has the same moment
and one of its concepts (the two would be one keyword twice)."""
import csv, collections, os, sys
from real_links import FAKE
H = os.path.dirname(os.path.abspath(__file__))
PICK = 3
# stats only: a synergy of two of these is a buff, not a synergy (mistakes-to-avoid.md)
STATS = {'attack_gain', 'defence_gain', 'stat_gain', 'stat_multiply', 'stat_fixed', 'buff', 'temporary_buff', 'permanent_growth', 'stat_loss'}
WORKS = {'waits', 'repeats', 'puts', 'cheaper', 'clears', 'moves', 'heals', 'rules'}
# every moment of this game (its events, summary/03-05), with the words real links use for it
MOMENT = [('my unit kills', 'kills enemy|enemy units die|weak units for its kill|when it kills'),
          ('a unit dies', 'death effect|units die|dies|kills it|leave play'),
          ('a unit is hit and survives', 'without killing|survives damage|damages it'),
          ('a unit is healed', 'heals'),
          ('a unit is placed', 'into play|summon|is played|plays it|brings it back|puts your units|puts it'),
          ('a unit returns to hand', 'returns it to hand|to hand'),
          ('a unit attacks or strikes', 'attack|strike|line of fire'),
          ('a unit moves', 'moves|spaces'),
          ('a spell is cast', 'spell'),
          ('a card is drawn', 'draw|fills your hand'),
          ('a card is made', 'creates|copys'),
          ('a card is discarded', 'discard|empties your hand'),
          ('a card is made cheaper', 'cheaper|gain mana|resource|land cost'),
          ('an effect repeats', 'repeats'),
          ('round start (supply, draws, who starts)', 'round start|turn start|start of'),
          ('round end (carry-over)', 'round end|turn end|end of'),
          ('a base changes owner', 'base|captur'),
          ('a player passes', 'pass')]
import re
def moment(reasons):
    c = collections.Counter(next((m for m, rx in MOMENT if re.search(rx, x)), 'other') for x in reasons)
    c.pop('other', None)
    return c.most_common(1)[0][0] if c else 'any'
def pick(L):
    syn, core = collections.defaultdict(set), {}
    for r in csv.DictReader(open(os.path.join(H, 'synergies.tsv')), delimiter='\t'):
        syn[tuple(sorted((r['a'], r['b'])))].add(r['letter'])
        if r['letter'] == L: core[tuple(sorted((r['a'], r['b'])))] = int(r['in_kernel'])
    links = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(H, 'synergy_cards.tsv')), delimiter='\t'):
        if r['card_1_gives'] == r['a'] and not FAKE.search(r['link']): links[(r['a'], r['b'])].append(r)
    cand = []
    for k, who in syn.items():
        rs = links.get(k, [])
        games = {r['game'] for r in rs}
        if L not in who or len(games) < 2 or set(k) <= STATS: continue
        m = moment([r['link'] for r in rs])
        works = sum(r['link'].split(':')[0] in WORKS for r in rs) / len(rs)
        score = len(games) * (0.5 + works) * (1.5 if who == {L} else 1) * (1 + 0.5 * core[k])
        by = collections.OrderedDict()
        for r in rs: by.setdefault(r['game'], f"{r['game']}: {r['card_1']} -> {r['card_2']}")
        cand.append((score, k, m, list(by.values())[:3], ''.join(sorted(who))))
    cand.sort(key=lambda c: (-c[0], c[1]))
    out = []
    for c in cand:
        if any(c[2] == o[2] != 'any' and set(c[1]) & set(o[1]) for o in out): continue
        out.append(c)
        if len(out) == PICK: break
    return out
# synergies Kaptain judged good keywords: the picker must keep picking them (python3 keyword_pick.py check)
CASES = {'B': [('board_wipe', 'summon'), ('sacrifice', 'stat_gain'), ('destroy', 'resource_gain')],
         'D': [('attack_now', 'base_resource_gain'), ('attack_gain', 'damage_reduction')]}
if __name__ == '__main__' and sys.argv[1:] == ['check']:
    bad = [f'{L}: {a} + {b} not picked' for L, ks in CASES.items() for a, b in ks if (a, b) not in [c[1] for c in pick(L)]]
    print('\n'.join(bad) or 'OK'); sys.exit(bool(bad))
if __name__ == '__main__':
    for L in sys.argv[1:] or 'ABCDEFGHIJKL':
        print(f'== {L}')
        for s, k, m, ex, who in pick(L): print(f'  {k[0]} + {k[1]}  score {s:.1f}  moment {m}  factions {who}  | ' + ' | '.join(ex))
