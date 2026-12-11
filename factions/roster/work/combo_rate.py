"""step 7: rates every two factions' combo on this board -> ../combos.tsv. Reads the links from combo_numbers.py.
Numbers (Claude's rule): from the strong card links between what the two factions are about, both sides counted in cards out of 100:
  S = links that set off or feed (1 each) + links that only make a card stronger (0.5 if 3+ times chance, else 0.25);
  B = links whose two sides are each on 10+ cards.
  STRONG: S 10+ and B 3+.  OK: (S 4+ and B 1+) or S 15+.  WEAK: less.  NONE: no link.  AGAINST: one's kernel harms the other's (read by hand).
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
    'AI': 'the card that sets it up (improve cards in hand) is on 7 cards, and every return costs an action and the supply again',
    'BC': 'its links are weak (under 3 times chance) and B\'s big cards come late'}
HOW = {  # pair: how it plays (Claude's, from the strongest links)
 'AC': 'C summons or brings back units and A makes them tougher or stronger as they arrive; C\'s death effects also gain from cards A improved in hand. Breakable: the buff leaves with the unit when C spends it.',
 'AG': 'A raises a front unit\'s defence or strength, then G multiplies it (the strongest link: 7 times chance); the unit holds its dot cell as a wall. Breakable: the enemy\'s one action can kill the unit between the two cards.',
 'AH': 'A\'s tough units stand in the front cells; H\'s hits that hurt every unit (its own too) then clear the enemy front row and leave A\'s units alive; A\'s terrain and heals keep the weak ones up.',
 'AI': 'I sends a unit back to hand and plays it again so its Place effect (A\'s defence or strength gain) goes off twice; A improves the card while it waits in hand.',
 'AJ': 'Both gain strength and defence, so there is almost no link between them but buffing the same units; terrain next to J\'s position-based units is the only chain.',
 'BC': 'B\'s spare supply and recycled cards pay for C\'s units whose death effects fire when C sacrifices them; B\'s created cards copy C\'s summoners.',
 'BG': 'B reuses cards and draws; G sacrifices its units for death effects and brings them back, so reused cards feed G\'s sacrifices.',
 'BI': 'B picks and creates cards; I sends a unit home and plays it again, so a picked or created card is replayed with its Place effect each time.',
 'BJ': 'Only B\'s expensive cards and extra supply meet J\'s growth and transforming units; no chain of cards, just supply spent on strong units.',
 'BL': 'B\'s expensive cards and reused cards meet L\'s repeats and free plays: L repeats a big card\'s effect, or puts the reused card into play for free (5 times chance).',
 'CD': 'C\'s sacrifices and deaths set off D\'s drawing and area damage (units that die draw cards; the dead summon units whose arrival D\'s damage over time works on); C kills a blocker and D\'s hits finish the row.',
 'CF': 'F\'s area damage kills both sides\' units and C brings its own back (6 times chance); C\'s board wipe or kill clears the enemy front so F\'s ranged and instant strikes reach the back.',
 'CG': 'Both sacrifice their own units, so they share the engine; G multiplies the strength of the units C summons, and C\'s summons are what G banishes or moves.',
 'CI': 'C kills the blocker, then I\'s unit strikes right away through the empty cell; I sends C\'s summoners home to be played and summon again.',
 'CJ': 'C summons and sacrifices; J\'s units that cheat death or grow when a unit dies come back or get bigger; J\'s strength gain goes on C\'s summoned units (7 chains on 10+ cards).',
 'CK': 'C\'s kill or board wipe clears the facing unit and K\'s unit that acts the turn it arrives strikes through the gap; C\'s dead come back into K\'s damage to many.',
 'DF': 'Only small links: D\'s discard feeds F\'s repeatable pings, and D\'s drawing makes F\'s cards cheaper; the two do not change what each other\'s cards do.',
 'DG': 'D\'s several attacks gain from G\'s multiplied strength (2.6 times chance); D\'s drawing feeds G\'s sacrifices, whose death effects fire.',
 'DI': 'D discards cards; I returns a unit to hand and plays it again, and D\'s several attacks strike again with I\'s attack-right-away units.',
 'DL': 'D draws cards and L plays them for free (6 times chance) or copies them; D\'s area damage and L\'s moving of enemy units put the enemy in the line the damage hits.',
 'EF': 'E\'s extra turn lets F\'s area damage and strikes go off again before the enemy answers; E\'s unit fights a chosen enemy and F improves the card in hand; E\'s tough units stand while F\'s area damage clears.',
 'EG': 'E gives a unit a temporary bonus or defence and G multiplies it (16 and 7 times chance); the multiplied unit holds a front cell and E\'s extra turn spends it before the enemy answers.',
 'EH': 'E\'s extra turn makes H\'s hits go twice; E\'s damage reduction and shields make H\'s hits that hurt its own side cost little, so H clears both rows and E\'s units live.',
 'EJ': 'E\'s extra turn or multiple attack levels up J\'s units that change shape; E\'s fight with a chosen enemy puts J\'s position-based units where they hit.',
 'EK': 'E\'s extra turn makes K\'s area damage go again before the enemy answers; E\'s tough units stand while K sacrifices its own; E\'s defence gain goes on K\'s units that move.',
 'EL': 'E strikes at once at the enemy that L moved in front of it (5 times chance); E\'s defence and damage reduction go on the free units L puts into play.',
 'FI': 'F\'s damage meets I\'s silence and swaps (damage then silence 1.9 times chance); I sends a unit home and plays it again so F\'s improved card comes back; F\'s cheaper cards cost less to replay.',
 'FK': 'F\'s small repeated damage and K\'s steal (6 times chance): F weakens a unit and K takes it; K moves units into F\'s line of fire.',
 'FL': 'F\'s area damage then L moves enemy units into the line it hits (8 times chance); L plays F\'s cards for free and copies them.',
 'GH': 'G multiplies the strength of units H heals; G\'s sacrifices feed H\'s hits that hurt its own side, but little else links them.',
 'GJ': 'G\'s sacrifices feed J\'s growing units; most links are buffs, not chains.',
 'GK': 'G\'s banish and revive and K\'s summons: K summons units that act at once, G multiplies them and sacrifices the spent ones (6 times chance for banish and summon).',
 'GL': 'G sacrifices a unit and L repeats its death effect or copies it (2.6 times chance); L moves enemy units into G\'s row effects.',
 'HI': 'H\'s hits kill its own unit and I returns it to hand to play it again; H\'s heals and revives bring it back; H discards, I replays.',
 'HJ': 'H\'s hits that hurt its own side kill J\'s units that cheat death and come back, or grow when damaged without dying (5.6 times chance); H\'s hits change J\'s units into their next shape.',
 'HL': 'H\'s many small hits meet L\'s free plays and its moving of enemy units into the line of damage (8 times chance).',
 'JK': 'K sacrifices a J unit that cheats death and it comes back (11 times chance); K\'s summons get J\'s strength and defence gain.',
 'JL': 'J\'s strength and defence gain go on the units L puts into play for free (2.4 times chance); L moves enemy units into the line of J\'s units that act at once.',
 'CE': 'C\'s units that die come back and strike right away with E (3.5 times chance); C\'s sacrifices and E\'s damage reduction and shields keep the rest of the row alive.',
 'CL': 'C\'s board wipe or kill and L\'s moving of enemy units (5 times chance): L pulls an enemy next to the wipe; L plays C\'s summoners for free.',
 'FG': 'F\'s damage kills units and G brings its own back (5.8 times chance); F\'s ranged hits clear the line; F\'s damage over time pairs with G\'s.',
 'FH': 'Both hurt every unit; F\'s ranged hits reach the back row while H\'s hits that hurt its own side clear the front; F\'s cards cost less to play more of them.',
 'FJ': 'F\'s expensive cards and strikes meet J\'s growing units that cheat death and transform; F\'s damage kills a J unit that comes back.',
 'GI': 'G multiplies the strength of a unit and I sends a unit home to play again (2.2 times chance); I replays G\'s banished or sacrificed units.',
 'HK': 'H brings back a unit that K sacrificed (16 times chance, the strongest link of any pair); H\'s many small hits and K\'s steal; K moves units into H\'s line of hits.',
 'IK': 'I sends K\'s units home and plays them again, so K\'s arrival effects fire twice (3 times chance); I\'s return of a unit attaches it again.',
 'IL': 'I sends a unit home and L puts it back into play for free (7.8 times chance), so its Place effect fires again without paying; L creates cards I then replays.',
 'KL': 'K\'s sacrifices and L\'s repeats and copies: a K unit dies and L repeats its death effect (2.6 times chance); K\'s summons feed L\'s banish.',
 'AK': 'K summons units and A makes them tougher as they arrive; K moves units that A has made tough; K\'s units that act at once strike with A\'s gain already on them.',
 'AL': 'L puts units into play for free so A\'s Place effects (defence and strength gain, terrain) go off without paying; L\'s copies repeat them.',
 'DE': 'D\'s area damage and E\'s extra turn: D strikes, E\'s unit acts again before the enemy answers; D\'s damage clears the line for E\'s attack at once.',
 'DH': 'D\'s drawing and H\'s hits that kill its own units: a death draws a card; D\'s multiple attacks make H\'s units die.',
 'DK': 'D\'s damage over time or weakening and K\'s units that move or are summoned: D wears the row down and K moves in; K\'s deaths draw cards.'}
by = collections.defaultdict(list)
for r in rows: by[r['pair']].append(r)
RANK = ['WEAK', 'OK', 'STRONG']
out = []
for pr, rs in sorted(by.items()):
    both = [r for r in rs if n(r['p_cards']) and n(r['q_cards'])]
    S = sum(1 if r['text'].split(':')[0] != 'stronger' else (0.5 if sc(r) >= 3 else 0.25) for r in both)
    B = sum(1 for r in both if min(n(r['p_cards']), n(r['q_cards'])) >= 10)
    rate = 'STRONG' if S >= 10 and B >= 3 else 'OK' if (S >= 4 and B >= 1) or S >= 15 else 'WEAK' if both else 'NONE'
    if pr in LOWER and rate in RANK and rate != 'WEAK': rate = RANK[RANK.index(rate) - 1]
    listed = rs[0]['strength']
    top = max(both, key=lambda r: (sc(r) * min(n(r['p_cards']), n(r['q_cards'])) ** 0.5), default=None)
    topt = f"{top['p_concept']} ({top['p_cards']}) -> {top['q_concept']} ({top['q_cards']}), {top['cards_x_chance']} times chance, {top['games']} games" if top else ''
    out.append((pr, 'partner' if listed else 'other', rate, round(S, 1), B, topt, HOW.get(pr, '')))
keep = out
with open(os.path.join(HERE, '..', 'combos.tsv'), 'w', encoding='utf-8') as w:
    w.write('pair\tpartner\trating\tlinks\tbig_links\tstrongest_link\thow_it_plays\tlowered\ttest\n')
    for o in keep: w.write('\t'.join(map(str, o[:6])) + '\t' + o[6] + '\t' + LOWER.get(o[0], '') + '\t\n')
cnt = collections.defaultdict(list)
for o in keep:
    if o[1] == 'partner':
        for f in o[0]: cnt[f].append(o[2])
for f in sorted(cnt): print(f, sum(r in ('STRONG', 'OK') for r in cnt[f]), 'of', len(cnt[f]), 'rated STRONG/OK')
allc = collections.defaultdict(list)
for o in out:
    for f in o[0]: allc[f].append((o[2], o[0], o[1]))
for f in sorted(allc): print(f, 'STRONG/OK:', ' '.join(p + ('*' if t == 'partner' else '') for r_, p, t in sorted(allc[f]) if r_ in ('STRONG', 'OK')))
