"""The old faction ideas Kaptain kept (factions/13-old-ideas-*.txt), for step 6 (kernel_factions.py; the steps in
factions/steps-1-9-making-the-roster.md, 6.3 and 6.5). Each mechanic is tagged with the library concepts it does
(MECHS, Claude's; a mechanic whose effect is a "when" or a condition also names what it ends in). Scored concepts:
usable, not a "when". Full old ideas (FULL, Claude's): a heart, the concepts its mechanisms are about, and the concepts
added by hand to make a core of 6, each serving the heart and linked by real cards with most of it; no two cores share
half. Parts (every other idea) go whole to the faction their heart fits best, or by hand (parts). measure(): for a concept set, the share
of its pairs real cards link, the share real decks hold together, and the real decks built on it."""
import itertools, os, sys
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
    'Blitz': (['haste', 'multi_attack', 'swap', 'temporary_buff'], ['attack_now', 'buff']),  # War Cry
    'Arcanists': (['spell_power', 'draw', 'cost_reduction'], ['generate_cards', 'repeat_trigger', 'aoe_damage']),  # cantrips, Chain, Arc
    'Wardens': (['disable', 'silence', 'banish', 'bounce_enemy'], ['attack_lock', 'destroy']),  # Hold; Toll stays a mechanism
    'Menders': (['heal', 'lifesteal', 'cheat_death', 'ping'], ['revive', 'regeneration']),  # refuse to die
    'Legion': (['summon', 'temporary_buff', 'attack_gain'], ['buff', 'damage_reduction', 'fight_enemy']),  # Rally, full rows, mass attack
    'Bastion': (['cant_attack', 'strikes_with_defence', 'attack_lock', 'immunity'], ['shield', 'destroy']),  # walls take the first hit; trying hurts
    'Ascendants': (['permanent_growth', 'level_up', 'stat_gain'], ['attack_gain', 'immunity', 'damage_reduction']),  # safe while growing
    'Monoliths': (['immobilize', 'ranged', 'defence_gain', 'positional'], ['stat_gain', 'taunt']),  # Foundations, walls
    'Collision': (['forced_movement', 'damage', 'movement'], ['aoe_damage', 'positional', 'swap']),  # Tremor, cells, Shove
    'Thieves': (['steal', 'information', 'copy'], ['placement_rules', 'board_clog', 'hand_disruption']),  # Infiltrate, Burdens, Pickpocket
    'Treasury': (['resource_gain', 'base_resource_gain', 'high_cost', 'cost_reduction'], ['permanent_growth', 'block_armor']),  # Hoard, armoured savers survive early
    'Rotborn': (['summon', 'sacrifice', 'permanent_growth', 'disruption'], ['resource_gain', 'destroy']),  # Mycelium, masses kill
}
# What each faction's idea gives no reason for (Claude's, for Kaptain to agree): never placed in it; the concept goes to
# the next faction that fits. Keyed by the faction's name.
NEVER = {
    'Frostborn': {'merge_attach': 'nothing is attached to its units',
                'steal': 'it freezes enemies, it never takes them'},
    'Blitz': {'merge_attach': 'nothing is attached to its cheap riders',
                'sacrifice': 'it cycles its cheap units through the front row, it does not give them up',
              'strikes_with_defence': 'its units are cheap attackers, not walls',
              'transform': 'nothing in it changes what a unit is'},
    'Arcanists': {'deathtouch': 'its spells deal damage by amount, not killing touches',
                'sacrifice': 'its army is spells; it never gives up units',
                'board_clog': 'its spells hit enemies; nothing puts units into the enemy camp'},
    'Menders': {'friendly_fire': 'it refuses to let its own units fall; it never hurts them',
                'discard': 'nothing in it throws cards away'},
    'Legion': {'transform': 'nothing in it changes what a unit is',
                'friendly_fire': 'it never hurts its own ranks',
                'board_wipe': 'clearing the board kills its own swarm first',
               'deathtouch': 'its strength is numbers, not single killing blows',
               'merge_attach': 'it fights in ranks; nothing is attached to its units',
               'extra_turn': 'nothing in it acts twice in a row'},
    'Bastion': {'return_on_leave': 'its walls stay; nothing comes back when it leaves',
                'board_wipe': 'it holds the line; clearing the board clears its own walls',
                'information': 'nothing in it looks at hidden cards'},
    'Ascendants': {'extra_turn': 'it grows round by round, never by acting twice',
                'self_destruct': 'its units grow over many rounds; one that destroys itself loses all it grew',
                   'discard': 'nothing in it throws cards away',
                   'spell_power': 'its growth comes from its units, not from spells'},
    'Monoliths': {'self_destruct': 'its stones stand for good',
                'recycle': 'nothing in it takes used cards back'},
    'Collision': {'steal': 'it pushes enemies; it never takes them', 'terrain': 'it moves units, it does not shape the board'},
    'Treasury': {'extra_turn': 'it saves, then buys; nothing in it acts twice',
                'discard': 'it keeps everything it has',
                'damage_over_time': 'its big buys hit, they do not poison',
                'revive': 'it saves supply and buys big; nothing in it brings the dead back',
                 'multi_target_attack': 'its big buys are plain strong units',
                 'transform': 'nothing in it changes what a unit is',
                 'spell_power': 'its strength is supply, not spells'},
    'Rotborn': {'mill': 'it spreads on the board, not in the enemy deck',
                'cheat_death': 'its units die and leave remains; the remains do the job of surviving',
                'steal': 'it spreads and feeds; it never takes enemy units', 'information': 'nothing in it looks at hidden cards'},
    'Devourers': {'information': 'nothing in it looks at hidden cards',
                'board_clog': 'it feeds its own; nothing goes into the enemy camp',
                'merge_attach': 'it feeds its own to the furnace; nothing is attached to its units'},
    'Wakers': {'steal': 'it digs up its own relics; it never takes enemy cards',
                'board_clog': 'it wakes units for itself, never into the enemy camp',
                'donate': 'it wakes units for itself; it never gives them to the enemy'},
}


# Parts of a fuller faction: one strong twist each, judged only by its heart (Claude's): the concepts of its twist
PART_HEART = {'Echoes': ['repeat_trigger', 'copy'],  # everything happens twice
              'Wanderers': ['movement', 'forced_movement', 'swap'],  # its own and enemy units moved between lanes
              'Forge': ['merge_attach', 'transform']}  # items attached; parts merge into a construct
# parts whose heart the library can't measure, placed by hand with the reason (Claude's)
PART_BY_HAND = {
    'Dot Brokers': ('Bastion', 'its dots are held from behind the front row, which frees the front for walls: Bastion '
                               'builds the walls and keeps the units behind them safe'),
    'Bonds': ('Legion', 'its heart is units bound in pairs (on 10 real cards only): Legion is the faction of units that '
                        'are strong standing together in set patterns, full rows and full columns'),
}


def measure(cs):
    """a concept set against real cards and decks: the share of its concept pairs real cards link (1.2 times chance or
    more), the share real decks of one game hold together (1.2 times chance or more), either, and the number of real
    decks built on it (kernel_factions.kernel_decks)"""
    links = [kf.link(a, b) for a, b in itertools.combinations(cs, 2)]
    n = len(links) or 1
    return dict(cards=sum(l & 1 > 0 for l in links) / n, decks=sum(l & 2 > 0 for l in links) / n, either=sum(l > 0 for l in links) / n,
                real_decks=len(kf.kernel_decks(cs)))


def parts(fac):
    """each part of an old idea, whole, to a faction of fac -> {part: (faction or None, why)}: by hand (PART_BY_HAND), or
    by its heart only: the average over PART_HEART of 1 if the concept is in the faction's core, else step 6.5's fit, to the best
    faction passing step 6.5's test; why names each heart concept's fit there"""
    def fit1(c, x):  # a part's heart must meet a faction's core: a concept only placed in it counts by its links
        if c in x['kernel']: return 1.0
        w = [kf.KERNEL_COUNTS if k < len(x['kernel']) else 1 for k in range(len(x['about']))]
        return sum(wk * (kf.link(c, q) > 0) for wk, q in zip(w, x['about'])) / sum(w)
    def passes(cs, x): return sum(any(q == c or kf.link(c, q) > 0 for c in cs) for q in x['kernel']) >= kf.CUT
    out = {}
    for idea, (to, why) in PART_BY_HAND.items():
        out[idea] = (next(x for x in fac if x.get('old') == to), 'by hand: ' + why)
    for idea, cs in PART_HEART.items():
        ok = sorted(((sum(fit1(c, x) for c in cs) / len(cs), x['letter'], x) for x in fac if passes(cs, x)), key=lambda t: (-t[0], t[1]))
        x = ok[0][2] if ok and ok[0][0] >= kf.MIN_FIT else None
        out[idea] = (x, ', '.join(f'{kf.name(c).lower()} {fit1(c, x):.2f}' for c in cs) if x else 'no faction fits its heart')
    return out


def idea_line(idea):
    """the old idea's own "Idea:" line (factions/13-old-ideas-*.txt)"""
    import glob, re
    for f in sorted(glob.glob(os.path.join(ROOT, 'factions', '13-old-ideas-*.txt'))):
        m = re.search(r'^\d+\. ' + re.escape(idea.upper()) + r' .*?\nIdea: (.*?)\n', open(f, encoding='utf-8').read(), re.M | re.S)
        if m: return m.group(1).rstrip('.')
    return ''


