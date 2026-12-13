"""Step 6.5 of the roster (factions/steps-1-9-making-all-12-factions.md says it in plain words): the old faction ideas
Kaptain kept (factions/13-old-ideas-*.txt), each whole, as full factions or as parts of a fuller faction.
Each mechanic is tagged with the library concepts it does (MECHS, Claude's). Scored concepts: usable, not a "when".
Full factions (FULL, Claude's: a heart and the concepts added to make a core of 6), grow() grows the core alone by step 6.4's
placing, cut to the 12's average size; tight() is the share of a set's pairs linked. A full faction is as tight as the
12 when its core and grown set reach the loosest of the 12's kernels and grown sets.
Parts: step 6.4's fit (average over the part's concepts; a concept the faction has fits fully) against the 12 and the
full factions that are as tight; it goes to the best passing 6.4's test.
python3 factions/roster/work/old_ideas.py (from the repo, a few seconds) -> old_ideas.md (one sheet for Kaptain),
old_ideas.tsv (each current faction, full faction and part with its numbers)."""
import itertools, os, string, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..', '..')
sys.path.insert(0, HERE)
import kernel_factions as kf

N = True  # NEW RULE: the game's rules can't do it yet (Claude's reading of summary/; the idea files' own marks kept)
# (idea, mechanic, what it does in plain words, concepts, NEW RULE)
MECHS = [
    ('Blitz', 'Quick', 'attacking costs me 1 supply; I can be placed and attack in the same round', ['haste'], False),
    ('Blitz', 'Fall Back', 'after I attack, I may swap, for free, with the ally behind me', ['on_attack', 'swap', 'rows'], False),
    ('Blitz', 'Momentum', '+1 strength this round for each attack my side made this round', ['condition_count', 'temporary_buff'], False),
    ('Blitz', 'Rampage', 'once per round, when my strike kills, I attack again for free', ['on_kill', 'multi_attack'], False),
    ('Blitz', 'Spoils', 'when my strike kills a front-row unit, my lane gains 1 supply this round', ['on_kill', 'resource_gain'], False),
    ('Arcanists', 'Spell Power', 'your spells deal more damage to targets in my lane', ['spell_power'], False),
    ('Arcanists', 'Attunement', 'whenever you cast a spell in my lane, I gain defence this round', ['on_spell', 'temporary_buff'], False),
    ('Arcanists', 'Focus', 'your spells cast in my lane cost 1 less', ['on_spell', 'cost_reduction'], False),
    ('Arcanists', 'Chain', 'a spell does more if your last action this round was a spell too', ['combo_sequence', 'spell_power'], False),
    ('Arcanists', 'Cantrips', 'cheap spells that also draw a card', ['draw'], False),
    ('Wardens', 'Bind', "a unit can't move or attack this round", ['disable'], False),
    ('Wardens', 'Silence', 'a unit loses its text and keywords for good', ['silence'], False),
    ('Wardens', 'Exile', 'a unit leaves the game: no Death effect, no return', ['banish'], False),
    ('Wardens', 'Bounce', "an enemy unit goes back to its owner's hand", ['bounce_enemy'], False),
    ('Wardens', 'Toll', 'enemy actions in my lane cost 1 more supply', ['cost_increase'], False),
    ('Wardens', 'Interrogate', 'Place: I bind a unit and you draw a card', ['disable', 'draw'], False),
    ('Menders', 'Back-line healers', 'healers in rows 2-3 heal the ally in front of them', ['heal', 'rows', 'turn_end'], False),
    ('Menders', 'Overheal', 'healing beyond what was lost becomes extra defence, up to 3', ['heal', 'defence_gain'], N),
    ('Menders', 'Lifebond', 'damage my strike deals heals the most damaged ally in my lane', ['lifesteal', 'heal'], False),
    ('Menders', 'Mending triggers', 'whenever an ally in my lane is healed, I deal 1 damage to the facing enemy', ['on_lifegain', 'ping'], False),
    ('Menders', 'Last Stand', 'the first time each round I would die, I survive with 1 defence', ['cheat_death'], False),
    ('Menders', 'Pilgrims', 'healers that also give supply', ['heal', 'base_resource_gain'], False),
    ('Menders', 'Blessing', 'draw a card when one action heals 3 or more', ['on_lifegain', 'draw'], False),
    ('Legion', 'Recruit', 'Place: 1|1 tokens in free cells of my camp', ['summon'], False),
    ('Legion', 'Full Row', 'a bonus while all 3 cells of my row are filled', ['link_formation', 'rows', 'stat_gain'], False),
    ('Legion', 'Deep Column', 'while all 3 cells of my column are filled, its front unit has +2 defence', ['link_formation', 'defence_gain'], False),
    ('Legion', 'Muster', '+1 strength for each other ally in my camp', ['condition_count', 'variable_stats', 'attack_gain'], False),
    ('Legion', 'Rally', 'every unit of yours in a lane gains +1|+1 this round', ['temporary_buff'], False),
    ('Legion', 'Quartermaster', 'more supply while my camp is full', ['condition_count', 'base_resource_gain'], False),
    ('Legion', 'Roll Call', 'draw a card if one of your camps is full', ['condition_count', 'draw'], False),
    ('Treasury', 'Vault', 'your carry-over can hold 2 more while I am in your back row', ['resource_banking', 'round_carryover'], N),
    ('Treasury', 'Hoard', 'round end: I gain +1|+1 for good for every 2 supply left unspent in my lane', ['resource_banking', 'turn_end', 'permanent_growth'], False),
    ('Treasury', 'Surplus', 'pay more when you play the card for its extra effect', ['kicker'], False),
    ('Treasury', 'Interest', 'round end: +1 carry-over if you have 3 or more', ['round_carryover', 'resource_gain'], False),
    ('Treasury', 'Big buys', 'units of 7-10 supply with plain strong stats', ['high_cost'], False),
    ('Bastion', 'Palisades', 'walls of 0|3 that never move, made in front-row cells', ['summon', 'cant_attack'], False),
    ('Bastion', 'Screen', "I can't be struck while an ally stands in front of me", ['immunity', 'positional'], False),
    ('Bastion', 'Hold', "enemies placed or moved into the cells facing me can't attack this round", ['on_enemy_enter', 'attack_lock'], False),
    ('Bastion', 'Brace', 'my strikes use my defence instead of my strength', ['strikes_with_defence'], False),
    ('Bastion', 'Unbroken', 'round end: if I took no damage this round, +1 defence for good', ['turn_end', 'permanent_growth'], False),
    ('Bastion', 'Garrison', 'more supply for each wall in my lane', ['condition_count', 'base_resource_gain'], False),
    ('Bastion', 'Fortify', 'draw a card and make a wall', ['draw', 'summon'], False),
    ('Ascendants', 'Nurture', 'round end: +1|+1 for good if I am not in your front row', ['turn_end', 'permanent_growth', 'rows'], False),
    ('Ascendants', 'Mentors', 'round end: the ally in front of me gains +1|+1 for good', ['turn_end', 'permanent_growth', 'adjacency'], False),
    ('Ascendants', 'Veteran', '+1|+1 for good when I kill or survive damage', ['on_kill', 'on_damaged', 'permanent_growth'], False),
    ('Ascendants', 'Ascend', 'when my strength reaches a number, my second text switches on', ['stat_condition', 'level_up'], False),
    ('Ascendants', 'Inheritance', 'Death: an ally next to me gains what I gained', ['death_trigger', 'stat_gain'], False),
    ('Ascendants', 'Granary', 'more supply while I am in your back row', ['rows', 'base_resource_gain'], False),
    ('Ascendants', 'Lesson', 'draw a card when one of your units ascends', ['level_up', 'draw'], False),
    ('Monoliths', 'All Immobile', 'every unit is Immobile and sturdier for it', ['cant_move'], False),
    ('Monoliths', 'Column Reach', 'my strikes reach every cell of my column in the enemy camp', ['ranged', 'piercing'], False),
    ('Monoliths', 'Lock', "enemies in my lane can't move", ['immobilize'], False),
    ('Monoliths', 'Foundations', '+1|+1 for each Immobile ally next to me', ['adjacency', 'variable_stats', 'stat_gain'], False),
    ('Monoliths', 'Placement as movement', 'the next unit you play this round may be placed in any lane or cell', ['placement_rules', 'lanes'], False),
    ('Monoliths', 'Quarry', 'units that give more supply', ['base_resource_gain'], False),
    ('Monoliths', 'Inscription', 'Place: draw a card if I am next to two allies', ['adjacency', 'draw'], False),
    ('Forge', 'Parts and Assembly', 'parts standing in a recipe merge into the construct printed on them', ['merge_attach', 'link_formation'], N),
    ('Forge', 'Items', 'a third card kind, attached to a unit of yours for stats or keywords', ['merge_attach'], N),
    ('Forge', 'Item drop', "a unit killed by a spell or ranged unit returns its items to hand; one killed in melee gives them to the killer", ['merge_attach', 'recycle'], N),
    ('Forge', 'Salvage', 'Death: a part returns to hand, or leaves a 0|1 scrap', ['death_trigger', 'recycle', 'summon'], False),
    ('Forge', 'Carriers', 'units that hold more items or grow per item', ['merge_attach', 'condition_count'], N),
    ('Forge', 'Furnace', 'a part that gives more supply', ['base_resource_gain'], False),
    ('Wanderers', 'Outrider', "my units move to another lane's camp", ['movement', 'lanes'], False),
    ('Wanderers', 'Displace', "move an enemy to the same cell in another lane's camp", ['forced_movement', 'lanes'], False),
    ('Wanderers', 'Arrival', 'when an ally arrives from another lane it gains strength this round, or I deal 1 damage', ['movement', 'temporary_buff', 'ping'], False),
    ('Wanderers', 'Swap', 'two units in different lanes trade places', ['swap', 'lanes'], False),
    ('Wanderers', 'Waystations', "back-row units that make allies' moves into my lane free", ['movement', 'cost_reduction', 'rows'], False),
    ('Wanderers', 'Caravan', 'when I arrive in a lane, +1 supply there this round', ['movement', 'resource_gain'], False),
    ('Wanderers', 'Scout', 'when I arrive in a lane, draw a card', ['movement', 'draw'], False),
    ('Collision', 'Shove', 'push one cell in any direction', ['forced_movement'], False),
    ('Collision', 'Collision', 'a unit pushed into a taken cell stays; both take 1 damage', ['forced_movement', 'damage'], N),
    ('Collision', 'Knock-on', 'the unit hit by a collision is pushed one cell further', ['forced_movement', 'damage'], N),
    ('Collision', 'Rams', 'Place: I move straight forward and push the first enemy in my way', ['movement', 'forced_movement'], False),
    ('Collision', 'Anchored', "I can't be pushed and take no collision damage", ['immunity'], False),
    ('Collision', 'Scavenge', 'when a collision kills, +1 supply in its lane', ['forced_movement', 'resource_gain'], N),
    ('Collision', 'Push draw', 'spells that draw when a push moves 2 or more units', ['forced_movement', 'draw'], False),
    ('Dot Brokers', 'Long Claim', 'I hold the dot of my column from your second row', ['zone_control', 'rows'], N),
    ('Dot Brokers', 'Anchor', "the dot in my column can't be cancelled", ['zone_control'], N),
    ('Dot Brokers', 'Contest', 'I cancel the enemy dot facing me from any row', ['zone_control'], N),
    ('Dot Brokers', 'Tribute', 'round end: +1 carry-over for each dot you hold in my lane', ['control_reward', 'round_carryover', 'resource_gain'], False),
    ('Dot Brokers', 'Claims', 'spells that pay off a board state at this round\'s end', ['quests', 'delayed', 'draw'], False),
    ('Dot Brokers', 'Disputant', 'Place: damage equal to the dots you hold in my lane', ['zone_control', 'condition_count', 'damage'], False),
    ('Thieves', 'Foresight', "see the enemy's hand or top cards", ['information'], False),
    ('Thieves', 'Theft', "take or copy a card from the enemy's hand or deck and play it", ['steal', 'copy'], False),
    ('Thieves', 'Infiltrate', 'placed into a free cell of the enemy camp; +2 damage striking from behind', ['placement_rules', 'flanking'], N),
    ('Thieves', 'Burdens', 'your units placed into the enemy camp under their control, with harmful text', ['board_clog', 'donate'], N),
    ('Thieves', 'Fence', '+1 carry-over when you play a stolen card', ['steal', 'resource_gain'], False),
    ('Echoes', 'Resonance', 'Place effects of your other units placed in my lane happen twice', ['on_ally_play', 'repeat_trigger'], False),
    ('Echoes', 'Twins', 'Place: a copy of my card goes to your hand', ['copy', 'generate_cards'], False),
    ('Echoes', 'Mirror', 'Place: I take the strength and defence of the enemy facing me', ['stat_fixed'], False),
    ('Echoes', 'Reprise', "recast your last spell this round, or repeat an ally's Place effect", ['repeat_trigger', 'copy'], False),
    ('Bonds', 'Bond', 'Place: I bond with an ally in my lane; a lasting gain on one goes to both', ['link_formation', 'stat_gain'], N),
    ('Bonds', 'Shared Burden', 'damage to one bonded unit is split between the two', ['damage_reduction'], N),
    ('Bonds', 'Vow', 'Death: my partner gains my strength and defence', ['death_trigger', 'stat_gain'], N),
    ('Bonds', 'Distance bonus', 'more strength while my partner is in your back row', ['positional', 'attack_gain'], N),
    ('Bonds', 'Hearth', 'more supply while bonded', ['base_resource_gain'], N),
    ('Bonds', 'Letters', 'when my partner dies, draw a card', ['other_death_trigger', 'draw'], N),
    ('Rotborn', 'Remains', 'dying units leave a 0|0 corpse that holds dots and dies to any damage', ['death_trigger', 'summon'], False),
    ('Rotborn', 'Sprout', 'units placed onto remains, eating them for stats', ['placement_rules', 'stat_gain'], False),
    ('Rotborn', 'Spreading', 'masses that spread into free cells', ['summon'], False),
    ('Rotborn', 'Blight', "lowers the supply of the enemy's lane", ['disruption'], False),
    ('Rotborn', 'Feeding', 'units that eat remains to grow for good', ['sacrifice', 'permanent_growth'], False),
    ('Rotborn', 'Mycelium', 'more supply for each remains in my lane', ['condition_count', 'base_resource_gain'], False),
    ('Rotborn', 'Decompose', 'draw a card when remains are eaten', ['sacrifice', 'draw'], False),
]
SCORED = kf.usable - kf.WHEN
# Full factions: the heart of each (the concepts its mechanisms are about), then the concepts added to make a core of 6,
# each serving the heart and linked by real cards with most of it (Claude's, chosen by hand from the most linked). Dots,
# Immobile and carry-over are not in the library: the heart names the concepts that do that job in real games.
FULL = {
    'Blitz': (['haste', 'multi_attack', 'swap', 'temporary_buff'], ['attack_now', 'attack_gain']),
    'Arcanists': (['spell_power', 'draw', 'cost_reduction'], ['generate_cards', 'repeat_trigger', 'aoe_damage']),  # cantrips, Chain, Arc
    'Wardens': (['disable', 'silence', 'banish', 'bounce_enemy'], ['attack_lock', 'destroy']),  # Hold; Toll stays a mechanism
    'Menders': (['heal', 'lifesteal', 'cheat_death', 'ping'], ['revive', 'regeneration']),  # refuse to die
    'Legion': (['summon', 'temporary_buff', 'attack_gain'], ['buff', 'damage_reduction', 'fight_enemy']),  # Rally, full rows, mass attack
    'Bastion': (['cant_attack', 'strikes_with_defence', 'attack_lock', 'immunity'], ['defence_gain', 'shield']),
    'Ascendants': (['permanent_growth', 'level_up', 'stat_gain'], ['attack_gain', 'defence_gain', 'damage_reduction']),  # safe while growing
    'Monoliths': (['immobilize', 'ranged', 'defence_gain', 'positional'], ['stat_gain', 'taunt']),  # Foundations, walls
    'Collision': (['forced_movement', 'damage', 'movement'], ['aoe_damage', 'positional', 'swap']),  # Tremor, cells, Shove
    'Thieves': (['steal', 'information', 'copy'], ['placement_rules', 'board_clog', 'hand_disruption']),  # Infiltrate, Burdens, Pickpocket
    'Treasury': (['resource_gain', 'base_resource_gain', 'high_cost', 'cost_reduction'], ['permanent_growth', 'defence_gain']),  # Hoard, survive early
    'Rotborn': (['summon', 'sacrifice', 'permanent_growth', 'disruption'], ['resource_gain', 'defence_gain']),  # Mycelium, remains hold
}
# Parts of a fuller faction: one strong twist each; scored with its mechanisms' concepts plus, where its heart is this
# game's own things, the concepts that do that job in real games (Claude's)
PART_DRESS = {'Dot Brokers': ['positional', 'protection', 'ranged']}  # holds and cancels dots from behind, guarded


def idea_concepts(idea):
    return list(dict.fromkeys(sorted({c for m in MECHS if m[0] == idea for c in m[3] if c in SCORED}) + PART_DRESS.get(idea, [])))


def tight(cs):
    """share of the set's concept pairs that real cards or decks link (step 6.4's link)"""
    p = list(itertools.combinations(cs, 2))
    return sum(kf.link(a, b) > 0 for a, b in p) / len(p) if p else 0.0


def grow(kernel, size):
    """a faction grown alone from this kernel by step 6.4's placing, cut to its best-fitting `size` concepts"""
    keep = kf.KERNEL
    kf.KERNEL = len(kernel)
    try: _, _, fits = kf.place([{'kernel': list(kernel)}])[0]
    finally: kf.KERNEL = keep
    return list(kernel) + sorted(fits, key=lambda c: (-fits[c], c))[:max(0, size - len(kernel))]


def choose(cands):
    """the 12 of the current and full factions, the way step 6.3 chose the 12 (strength: the average of core and grown
    tightness, the same measure for all, Claude's; what it does itself: a current faction's signatures, a full faction's
    core): of two sharing half or more of the smaller of what they do themselves, the
    stronger stays; then the strongest first, then each time the one with the most strength (against the strongest's)
    minus its biggest share of concepts and of core concepts with the ones already chosen"""
    for x in cands: x['strength'] = (x['core_tight'] + x['grown_tight']) / 2
    share = lambda a, b: len(set(a['own']) & set(b['own'])) / min(len(a['own']), len(b['own']))
    stay = []
    for x in sorted(cands, key=lambda x: (-x['strength'], x['name'])):
        x['twin'] = next((y for y in stay if 2 * share(x, y) >= 1), None)
        if not x['twin']: stay.append(x)
    top = max(x['strength'] for x in stay)
    chosen = [max(stay, key=lambda x: (x['strength'], x['name']))]
    while len(chosen) < min(kf.KEEP, len(stay)):
        chosen.append(max((x for x in stay if x not in chosen), key=lambda x: (x['strength'] / top
                          - max(share(x, c) + len(set(x['kernel']) & set(c['kernel'])) / kf.KERNEL for c in chosen), x['name'])))
    for x in cands: x['chosen'] = x in chosen
    return chosen


def run():
    fac = list(kf.real_factions()[0])
    for i, (x, (bycards, bydecks, _)) in enumerate(zip(fac, kf.place(fac))):
        x.update(about=list(x['kernel']) + bycards + bydecks, own=list(x['sigs']), letter=string.ascii_uppercase[i], name=kf.NAMED.get(x['source'], ('?',))[0], new=False)
    size = round(sum(len(x['about']) for x in fac) / len(fac))
    for x in fac: x['core_tight'], x['grown_tight'] = tight(x['kernel']), tight(grow(x['kernel'], size))
    # 1. full factions: heart padded to a core of 6, grown alone, measured like the 12
    new = []
    for idea, (heart, added) in FULL.items():
        core = heart + added
        g = grow(core, size)
        near = max(fac, key=lambda x: (len(set(g) & set(x['about'])) / len(set(g) | set(x['about'])), x['letter']))
        new.append(dict(name=idea, kernel=core, heart=heart, about=g, new=True, own=core, core_tight=tight(core), grown_tight=tight(g),
                        near=near, overlap=len(set(g) & set(near['about'])) / len(set(g) | set(near['about']))))
    lo_core, lo_grown = min(x['core_tight'] for x in fac), min(x['grown_tight'] for x in fac)
    for n in new: n['ok'] = n['core_tight'] >= lo_core and n['grown_tight'] >= lo_grown
    chosen = choose(fac + [n for n in new if n['ok']])
    # 2. parts: scored with step 6.4's fit against the 12 and the new full factions; whole to the best that passes
    def fit1(c, x):
        if c in x['about']: return 1.0
        w = [kf.KERNEL_COUNTS if k < len(x['kernel']) else 1 for k in range(len(x['about']))]
        return sum(wk * (kf.link(c, q) > 0) for wk, q in zip(w, x['about'])) / sum(w)
    def passes(cs, x): return sum(any(q == c or kf.link(c, q) > 0 for c in cs) for q in x['kernel']) >= kf.CUT
    homes = chosen
    parts = []
    for idea in dict.fromkeys(m[0] for m in MECHS):
        if idea in FULL: continue
        cs = idea_concepts(idea)
        ranked = sorted(((sum(fit1(c, x) for c in cs) / len(cs), x['name'], x) for x in homes), key=lambda t: (-t[0], t[1]))
        ok = [t for t in ranked if t[0] >= kf.MIN_FIT and passes(cs, t[2])]
        parts.append(dict(name=idea, concepts=cs, to=ok[0][2] if ok else None, fit=(ok or ranked)[0][0], second=ok[1][2] if len(ok) > 1 else None))
    with open(os.path.join(HERE, 'old_ideas.tsv'), 'w', encoding='utf-8') as w:
        w.write('name\tkind\tcore\tcore_tight\tgrown_tight\tas_tight_as_the_12\tnearest_current\tshared\tgoes_to\tfit\tsecond\tgrown\n')
        for x in fac: w.write('\t'.join([x['name'], 'current', ','.join(x['kernel']), f"{x['core_tight']:.2f}", f"{x['grown_tight']:.2f}", '', '', '', '', '', '', ','.join(x['about'])]) + '\n')
        for n in new: w.write('\t'.join([n['name'], 'full', ','.join(n['kernel']), f"{n['core_tight']:.2f}", f"{n['grown_tight']:.2f}", 'yes' if n['ok'] else 'no',
                                          n['near']['name'], f"{n['overlap']:.2f}", '', '', '', ','.join(n['about'])]) + '\n')
        for q in parts: w.write('\t'.join([q['name'], 'part', ','.join(q['concepts']), '', '', '', '', '', q['to']['name'] if q['to'] else '', f"{q['fit']:.2f}",
                                            q['second']['name'] if q['second'] else '', '']) + '\n')
    nm = lambda c: kf.name(c).lower()
    page = ['# The old ideas', '', 'Full factions are measured like the 12: how often real cards put the concepts of their core together, and of the faction grown from it. Then 12 are chosen from all of them the way the first 12 were. Parts go whole to the chosen faction they make fuller.', '']
    nm2 = lambda x: x['name'] + (', from an old idea' if x['new'] else '')
    page += ['## The 12, chosen from the current and the new full factions', ''] + [f'- {nm2(x)}' for x in chosen]
    page += ['', '## Left out', '']
    page += [f'- {nm2(x)}: ' + (f'does half the same as {x["twin"]["name"]}, which is tighter' if x.get('twin')
             else 'looser than the 12 factions' if not x.get('ok', True) else 'less tight or less different than the 12 chosen')
             for x in sorted(fac + new, key=lambda x: x['name']) if not x.get('chosen')]
    page += ['', '## The cores of the new full factions', '']
    page += [f'- {n["name"]}: ' + ', '.join(nm(c) for c in n['kernel']) for n in new]
    page += ['', '## Parts, and the chosen faction each makes fuller', '']
    page += [f'- {q["name"]}: ' + (q['to']['name'] + (' (a new faction)' if q['to']['new'] else '') if q['to'] else 'no faction fits well') for q in parts]
    page += ['', '## Each idea\'s mechanisms', '']
    for idea in dict.fromkeys(m[0] for m in MECHS):
        page += [f'### {idea}', ''] + [f'- {m[1]}: {m[2]}' + ('. NEW RULE' if m[4] else '') for m in MECHS if m[0] == idea] + ['']
    open(os.path.join(HERE, 'old_ideas.md'), 'w', encoding='utf-8').write('\n'.join(page))
    print('12 core', ' '.join(f"{x['core_tight']:.2f}" for x in fac), 'grown', ' '.join(f"{x['grown_tight']:.2f}" for x in fac))
    for n in new: print(f"{n['name']:11} core {n['core_tight']:.2f} grown {n['grown_tight']:.2f} {'OK' if n['ok'] else '--'} near {n['near']['letter']} {n['overlap']:.2f} added {n['kernel'][len(n['heart']):]}")
    for q in parts: print(f"{q['name']:11} -> {q['to']['name'] if q['to'] else '-'} {q['fit']:.2f} second {q['second']['name'] if q['second'] else '-'}")


if __name__ == '__main__':
    run()
