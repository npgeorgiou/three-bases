"""Step 8.2: picks each faction's keywords' synergies, by script, from the synergies real cards really link
(real_links.py). Run: python3 keyword_pick.py [letter ...] (or check: the picks Kaptain judged are still picked); prints, per faction, the picked synergies with their score,
the moment the real cards link through, and their real card pairs; Claude writes each picked synergy's rule.
A synergy can be picked when:
- real cards link it in 2+ games (tribe tags, hits on the player or hero and life totals left out);
- one of its two concepts is one of this game's own things (OWN below: units die or come back, damage, supply, cells,
  moves, the hand, the discard pile, shields);
- its real links show a moment (MOMENT below: a death, my kill, surviving damage, Place, a repeat, a move, an attack).
Score = games x (0.5 + share of its links where one card sets the other off: WORKS below), x 1.5 when no other
faction has the synergy (so each faction gets keywords of its own), x 1.5 for each of its concepts in the faction's kernel
(so the keywords say what the faction does).
Each faction takes PICK synergies, best score first; a synergy is skipped when a picked one already has the same moment
and one of its concepts (the two would be one keyword twice)."""
import csv, collections, os, sys
from real_links import FAKE
H = os.path.dirname(os.path.abspath(__file__))
PICK = 3
OWN = {  # this game's own things, as the library's concepts
    'units die or come back': 'sacrifice destroy board_wipe self_destruct revive cheat_death return_on_leave summon',
    'damage': 'aoe_damage damage ping excess_damage fight_enemy friendly_fire damage_over_time multi_target_attack multi_attack attack_now extra_turn',
    'shields lost and restored': 'damage_reduction shield heal regeneration',
    'supply': 'resource_gain base_resource_gain cost_reduction cost_set high_cost',
    'cells, rows, the front row': 'positional placement_rules terrain ranged taunt',
    'moves': 'movement forced_movement swap immobilize haste',
    'the hand': 'draw discard generate_cards in_hand_buff hand_disruption tutor selection junk_cards return_from_board bounce_enemy',
    'the discard pile': 'revive discard recycle'}
OWNSET = set(' '.join(OWN.values()).split())
WORKS = {'waits', 'repeats', 'puts', 'cheaper', 'clears', 'moves', 'heals', 'rules'}
MOMENT = [('Death', 'death effect|makes units die|makes your units die|dies'), ('my kill', 'kills enemy|enemy units die|leaves weak units'),
          ('survives damage', 'without killing|survives damage'), ('Place', 'returns it to hand|is played|plays it|puts your units into play|summon'),
          ('repeat', 'repeats'), ('move', 'moves'), ('attack', 'attack|strike')]
import re
def moment(reasons):
    c = collections.Counter(next((m for m, rx in MOMENT if re.search(rx, x)), 'other') for x in reasons)
    c.pop('other', None)
    return c.most_common(1)[0][0] if c else 'other'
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
        if L not in who or len(games) < 2 or not (set(k) & OWNSET): continue
        m = moment([r['link'] for r in rs])
        if m == 'other': continue
        works = sum(r['link'].split(':')[0] in WORKS for r in rs) / len(rs)
        score = len(games) * (0.5 + works) * (1.5 if who == {L} else 1) * (1 + 0.5 * core[k])
        by = collections.OrderedDict()
        for r in rs: by.setdefault(r['game'], f"{r['game']}: {r['card_1']} -> {r['card_2']}")
        cand.append((score, k, m, list(by.values())[:3], ''.join(sorted(who))))
    cand.sort(key=lambda c: (-c[0], c[1]))
    out = []
    for c in cand:
        if any(c[2] == o[2] and set(c[1]) & set(o[1]) for o in out): continue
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
