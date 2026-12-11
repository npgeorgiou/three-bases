"""The query layer of cards.sqlite: every card's abilities in general terms, one row per trigger, condition and effect.
Rows come from the card's own abilities (origin own), abilities its effects give (gives), the keywords it has (has_keyword:
Tough on Malphite) and the keywords its effects give or use (uses_keyword: Frostbite used by Ashe, acting on Ashe's target).
Amounts that count or compare things ("for each Celestial card you played", "different subtypes") become condition rows too.
Each row carries its concept-tree concept, so searches run on mechanics, not on keyword names.
  flat_when(card, origin, via, ability, event, concept, actor_kind, actor_side, actor_pick, obj_kind, obj_side, obj_pick, lim, obj_with)
  flat_if(card, origin, via, ability, test, event, concept, of_kind, of_side, of_pick, of_zone, of_with, ev_obj_kind, ev_obj_side,
          ev_obj_with, op, n, span, ev_obj_pick, attr, ev_actor_pick, ev_actor_kind, ev_actor_side, ev_actor_with)
  flat_do(card, origin, via, ability, seq, act, concept, on_kind, on_side, on_pick, on_zone, card_ref, keyword_ref, lasts, link,
          on_with, param_event, params, eff_zone)
*_with: a target's filters as 'attr op value' joined by ';' (values are vocab values or ids). Called by load.py."""

SCHEMA = """
create table flat_when(card integer, origin text, via integer, ability integer, event text, concept text, actor_kind text,
  actor_side text, actor_pick text, obj_kind text, obj_side text, obj_pick text, lim text, obj_with text, actor_with text);
create table flat_if(card integer, origin text, via integer, ability integer, test text, event text, concept text, of_kind text,
  of_side text, of_pick text, of_zone text, of_with text, ev_obj_kind text, ev_obj_side text, ev_obj_with text, op text, n real, span text,
  ev_obj_pick text, attr text, ev_actor_pick text, ev_actor_kind text, ev_actor_side text, ev_actor_with text);
create table flat_do(card integer, origin text, via integer, ability integer, seq integer, act text, concept text, on_kind text,
  on_side text, on_pick text, on_zone text, card_ref integer, keyword_ref integer, lasts text, link text, on_with text,
  param_event text, params text, eff_zone text, to_kind text, to_with text, to_pick text, to_side text);
create table flat_concept(card integer, concept text, rule text);
create index fw on flat_when(event); create index fd on flat_do(act); create index fi on flat_if(test, event);
create index fwc on flat_when(card); create index fdc on flat_do(card); create index fic on flat_if(card);
"""


import re


# a concept for my own side and its counterpart when the effect hits the enemy (concept tree: "not this" parts)
# stops on a unit (concept tree under suppress), and what hurts a unit, for "can't be given" (immunity)
STOPS = ('suppress', 'no_damage_output', 'attack_lock', 'damage_prevention', 'cant_block', 'immobilize', 'silence', 'disable')
HURTS = STOPS + ('debuff', 'stat_loss', 'damage_over_time', 'cant_attack')
# A row on the player, not on a unit (Slay the Spire's Block, Faeria's life): its own concept, player_<concept>. A game whose
# player is a unit on the board (its game rules give the leader the units' rules: Duelyst's General) keeps both concepts.
ON_PLAYER = ('heal', 'damage_reduction', 'block_armor', 'shield', 'immunity', 'attack_gain', 'defence_gain')
BODY = ("card in (select k.id from card k where k.game in (select e.game from game_rule r join card e on e.id=r.entry "
        "where r.category='leader'))")
# a game whose cards are paid in several kinds of supply (Inscryption: Blood, Energy, Bones, Mox): a gem or second resource
# that pays for cards there is main supply; elsewhere a second resource is spent by effects (Gwent's coins)
SEVERAL_SUPPLIES = ("card in (select k.id from card k where k.game in (select game from card where is_keyword=0 and cost_text glob '[0-9]* *' "
                    "and instr(cost_text, ',')=0 group by game having count(distinct lower(trim(substr(cost_text, instr(cost_text, ' ')+1))))>=2))")
ON_ENEMY = {'movement': 'forced_movement', 'return_to_hand': 'bounce_enemy', 'transform': 'polymorph', 'mill': 'mill', 'self_mill': 'mill'}


def build(c):
    c.executescript(SCHEMA)
    tree = {(f, v): t for f, v, t in c.execute('select field, value, tree from vocab')}
    # a keyword's vocab row: '<game>:<Name>' when the game has its own meaning for a shared name (Frostbite), else '<Name>'
    kwname = {i: (f'{g}:{n}' if ('keyword', f'{g}:{n}') in tree else n) for i, g, n in c.execute('select id, game, name from card where is_keyword=1')}
    tgt = lambda t: c.execute('select kind, side, pick, zone from target where id=?', (t,)).fetchone() if t else (None,) * 4

    def withs(t):
        if not t: return None
        parts = []
        for a, o, rk, rt, rc, rw, v, n, of in c.execute('select attr, op, ref_keyword, ref_type, ref_card, ref_word, val, n, of_target '
                                                         'from filter where target=?', (t,)).fetchall():
            parts.append(f'{a} {o} {rk or rt or rc or rw or v or n}' + (f' of {" ".join(x for x in tgt(of) if x)}' if of else ''))
            if of:  # what a position is measured from, with its own filters ("bordering a friendly Dragon")
                k = tgt(of)[0]
                if k: parts.append(f'of:kind is {k}')
                parts += ['of:' + p for p in (withs(of) or '').split(';') if p]
        return ';'.join(parts) or None

    def num(a):
        """a plain number; a number per card level shows its level-1 value (a range: its lowest), so params stay comparable"""
        if not a: return None
        x, v = c.execute('select x, value from amount where id=?', (a,)).fetchone()
        if x == 'n': return v
        if x in ('per_level', 'range'):
            first = c.execute('select item from amount_item where amount=? order by rowid limit 1', (a,)).fetchone()
            return num(first[0]) if first else None
        return x  # an amount worked out in play (event_amount, count, stat, ...): its kind, so queries can ask for it

    def event_info(ev):
        if not ev: return (None,) * 6
        e, actor, obj = c.execute('select event, actor, object from event where id=?', (ev,)).fetchone()
        ok, os_, op, _ = tgt(obj)
        return e, ok, os_, op, withs(obj), actor

    def when_concept(e, okind, owith, opick, oside=None):
        if e in ('played', 'spell_resolves') and (okind == 'spell' or 'spell' in (owith or '')): return 'on_spell'
        if e in ('summoned', 'played') and opick != 'self' and okind == 'unit':
            return 'on_enemy_enter' if oside == 'enemy' else 'on_ally_play'  # an enemy unit arriving (Crimson Oculus)
        if e == 'dies' and (opick not in ('self', None) or okind == 'unit'): return 'other_death_trigger'  # another unit dies (concept tree: death_trigger is its own death)
        if e == 'leaves_play' and opick != 'self': return 'other_leave_trigger'
        return tree.get(('event', e))

    def amounts(aid):
        """amount ids used by an ability's conditions and effect params and targets (one level, then inner and items)"""
        todo = [a for (a,) in c.execute('select n from cond where ability=? union select value from cond where ability=? union '
                                        'select p.amount from param p join effect e on e.id=p.effect where e.ability=? union '
                                        'select t.n from target t join effect e on t.id=e.on_target where e.ability=?', (aid,) * 4) if a]
        seen = set()
        while todo:
            a = todo.pop()
            if a in seen: continue
            seen.add(a)
            r = c.execute('select inner from amount where id=?', (a,)).fetchone()
            if r and r[0]: todo.append(r[0])
            todo += [i for (i,) in c.execute('select item from amount_item where amount=?', (a,))]
        return seen

    def ability_rows(card, aid, origin, via, applied_to=None, seen=(), flip=False, action=False):
        # flip: an ability given to an enemy ("give an enemy minion 'When it dies, damage enemies around it'"): its sides are
        # the holder's, so its "mine" is my enemy's (v39, Duelyst Grasp of Agony). action: the keyword is used as an action on a
        # target ("Recall an ally"): its "it" is that target; a status keyword given ("give it Backstab") has only "self" = holder
        fl = (lambda x: {'mine': 'enemy', 'enemy': 'mine'}.get(x, x)) if flip else (lambda x: x)
        ev, lim = c.execute('select event, lim from ability where id=?', (aid,)).fetchone()
        if ev:
            e, ok, os_, op, ow, actor = event_info(ev); ak, as_, ap, _ = tgt(actor)
            c.execute('insert into flat_when values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, via, aid, e, when_concept(e, ok, ow, op, fl(os_)), ak, fl(as_), ap, ok, fl(os_), op, lim, ow, withs(actor)))
        for test, of, op, n, span, cev, at in c.execute('select test, of_target, op, n, span, event, attr from cond where ability=?', (aid,)).fetchall():
            k, s, p, z = tgt(of); e, ek, es, ep, ew, ea = event_info(cev)
            c.execute('insert into flat_if values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, via, aid, test, e, (when_concept(e, ek, ew, None) if e else None) or tree.get(('test', test)),
                       k, fl(s), p, z, withs(of), ek, fl(es), ew, op, num(n), span, ep, at, tgt(ea)[2] if ea else None, tgt(ea)[0], fl(tgt(ea)[1]), withs(ea)))
        for a in amounts(aid):  # counted things: "for each X", "different subtypes", "equal to its Power"
            x, of, cev, span, at = c.execute('select x, of_target, event, span, attr from amount where id=?', (a,)).fetchone()
            if x == 'n': continue
            k, s, p, z = tgt(of); e, ek, es, ep, ew, ea = event_info(cev)
            c.execute('insert into flat_if values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, via, aid, 'amount_' + x, e, tree.get(('x', x)) or (when_concept(e, ek, ew, None) if e else None),
                       k, s, p, z, withs(of), ek, es, ew, None, None, span, ep, at, tgt(ea)[2] if ea else None, tgt(ea)[0], tgt(ea)[1], withs(ea)))
        last = (None, None, None); last_self = False  # "it" is the thing before it: the last effect's target, else what the event happened to
        if ev:
            e0, k0, s0, _op0, w0, _a0 = event_info(ev); last = (k0, s0, w0)
        for eid, seq, act, on, cref, kref, lasts, link, ez, to in c.execute(
                'select id, seq, act, on_target, card_ref, keyword_ref, lasts, link, zone, to_target from effect where ability=? order by seq', (aid,)).fetchall():
            k, s, p, z = tgt(on); w = withs(on)
            if p == 'it' and last_self: p = 'self'  # "revive me attacking": what it then does is done to itself (Shark Chariot); not
            # "give them both +1/+1" (Surgeforger: it is the summoned minion) nor "an exact copy of me" (the copy)
            if p == 'it' and not s: k, s = k or last[0], last[1]  # "give it Vitalize" after "a random enemy unit": the same side
            if p == 'it' and not w and last[2]:  # and who it is: "transform another Rakoan ..., give it Flying" is a Rakoan (identity
                w = ';'.join(x for x in last[2].split(';') if x.split(' ')[0] in ('card', 'type', 'name_has', 'category')) or None
                # filters only: a state or keyword said before ("a Flying creature drawn") is no need of the effect on it)
            last_self = p == 'self' and act in ('revive', 'summon', 'return_to_hand', 'play_card') and not cref  # it came back itself
            if act in ('summon', 'create', 'copy', 'revive', 'play_card') and cref:  # "summon a Demon Wing ..., give it Flying": that card
                last = ('unit' if act in ('summon', 'revive') else (k or 'card'), s or 'mine', f'card is {cref}')
            elif act == 'copy' and s == 'enemy': last = (k, tgt(to)[1] or 'mine', w)  # a copy of an enemy's card is made on my side unless put elsewhere (Unleash the Evil)
            elif p != 'it': last = (k, s, w)
            if act == 'create' and ez == 'hand' and not to and s == 'enemy': last = (last[0], 'mine', last[2])  # "Create and play a card from your opponent's hand": the card is made into my hand, I play it
            if applied_to and (p == 'self' or (p == 'it' and action) or (k, s, p) == (None, None, None)): k, s, p, z, w = applied_to
            s = fl(s)
            pe = (c.execute("select value from param where effect=? and param='event'", (eid,)).fetchone() or [None])[0]
            ps = ';'.join(f'{pn}={num(a) if a else v}' for pn, a, v in c.execute('select param, amount, value from param where effect=?', (eid,))) or None
            concept = (tree.get(('keyword', kwname.get(kref, ''))) if kref else None) or tree.get(('act', act))
            if kref and act in ('remove_keyword', 'remove_keywords'):  # removing a keyword is not having it (Gwent Seize takes Spying away):
                concept = tree.get(('act', act)) if s == 'enemy' else None  # it weakens an enemy; on my own unit it is no concept
            if act == 'cant' and not kref and pe in ('played', 'summoned'):
                concept = 'play_restriction'  # "can't be played here", "only one card here" limit plays, no attack (Crimson Cosmos)
            elif s == 'enemy': concept = ON_ENEMY.get(concept, concept)  # the same keyword used on an enemy (Ascend an enemy unit)
            elif act == 'counter' and k == 'effect' and p == 'it':
                concept = 'shield'  # cancels the next spell aimed at it (SpellShield): it guards one unit, it doesn't counter plays
            elif act == 'cant' and pe == 'given_keyword' and concept in HURTS:
                concept = 'immunity'  # "can't be Webbed" guards my unit (Into the Breach Flying)
            elif concept in STOPS and (s == 'mine' or p == 'self') and card not in kwname:
                concept = None  # a stop on my own unit is neither good nor bad (Recall, Iceflakes freezing itself); a keyword's own entry stays
            c.execute('insert into flat_do values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, via, aid, seq, act, concept, k, s, p, z, cref, kref, lasts, link, w, pe, ps, ez, tgt(to)[0], withs(to), tgt(to)[2], fl(tgt(to)[1])))
            if kref and act in ('keyword_action', 'give_keyword') and kref not in seen:  # the keyword's meaning on this target
                for (kab,) in c.execute('select id from ability where card=? and given_by_effect is null', (kref,)).fetchall():
                    ability_rows(card, kab, 'uses_keyword', kref, applied_to=(k, s, p, z, w), seen=tuple(seen) + (kref,), action=act == 'keyword_action')
            if act == 'keyword_action' and k == 'keyword' and w:  # "Channel 1 Lightning": the Orb put in play does what its entry
                # says (deals damage, gains Block or energy), and the card that put it in does that through it
                for put in {int(x) for x in re.findall(r'keyword (?:is|in) (\d+)', w)} - set(seen):
                    for (kab,) in c.execute('select id from ability where card=? and given_by_effect is null', (put,)).fetchall():
                        ability_rows(card, kab, 'uses_keyword', put, seen=tuple(seen) + (put,))
            for (sub,) in c.execute('select id from ability where given_by_effect=?', (eid,)).fetchall():  # abilities this effect gives
                ability_rows(card, sub, 'gives', eid, seen=seen, flip=(s == 'enemy') != flip)

    def keyword_conds(card, kw, aid, origin):
        own = c.execute('select test, of_target, op, n, span, event, attr from cond where keyword=?', (kw,)).fetchall()
        if not own and origin == 'uses_keyword':  # a keyword that is only tested (Predator, Symbiosis) has no rows of its own: the card's test still shows it
            c.execute('insert into flat_if values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, kw, aid, 'keyword_condition', None, tree.get(('test', 'keyword_condition')), *([None] * 17)))
        for test, of, op, n, span, cev, at in own:
            k, s, p, z = tgt(of); e, ek, es, ep, ew, ea = event_info(cev)
            c.execute('insert into flat_if values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                      (card, origin, kw, aid, test, e, (when_concept(e, ek, ew, None) if e else None) or tree.get(('test', test)),
                       k, s, p, z, withs(of), ek, es, ew, op, num(n), span, ep, at, tgt(ea)[2] if ea else None, tgt(ea)[0], tgt(ea)[1], withs(ea)))

    for (card,) in c.execute('select id from card').fetchall():
        for (aid,) in c.execute('select id from ability where card=? and given_by_effect is null', (card,)).fetchall():
            ability_rows(card, aid, 'own', None)
        for (kw,) in c.execute('select keyword from card_keyword where card=?', (card,)).fetchall():
            for (aid,) in c.execute('select id from ability where card=? and given_by_effect is null', (kw,)).fetchall():
                ability_rows(card, aid, 'has_keyword', kw)
            keyword_conds(card, kw, None, 'has_keyword')
    for card, aid, kw in c.execute("select a.card, a.id, cd.ref_keyword from cond cd join ability a on a.id=cd.ability "
                                   "where cd.test='keyword_condition' and cd.ref_keyword is not null").fetchall():
        keyword_conds(card, kw, aid, 'uses_keyword')


# Concepts derived from the shape of a row (Claude's rules from the concept tree's definitions, 28 Oct 2026). Each rule: concept,
# table, SQL condition on that table. A card gets the concept when any of its rows matches.
RULES = [
    ('permanent_growth', 'flat_do', "act='stat_change' and on_pick='self' and lasts in ('permanent','while') and params not like '%=-%' and not exists (select 1 from flat_when w where w.card=flat_do.card and w.ability=flat_do.ability and w.event in ('played','summoned','dies','killed') and w.obj_pick='self')"),
    ('permanent_growth', 'flat_do', "act='give_keyword' and concept in ('attack_gain','defence_gain','stat_gain') and lasts='permanent' and (on_pick='self' or (on_kind='player' and on_side='mine')) and coalesce(params,'') not like '%=-%' and not exists (select 1 from flat_when w where w.card=flat_do.card and w.ability=flat_do.ability and w.event in ('played','summoned','dies','killed') and w.obj_pick='self')"),  # Strength on the player (Slay the Spire Inflame)
    ('multi_attack', 'flat_do', "params like '%times=%' and params not like '%times=1.0%' and coalesce(on_side,'enemy')!='mine' and (act='strike' or (act='damage' and card in (select ct.card from card_type ct join type t on t.id=ct.type where t.name='Attack')))"),  # an attack that hits more than once (Twin Strike), not a spell's repeated damage (Gouge)
    # my unit strikes / fights enemy units because the card says so (Faeria Hunt Down, Runeterra Single Combat); a unit's own plain attack is no row, a keyword card's rows do not count
    ('fight_enemy', 'flat_do', "act in ('strike','start_attack') and origin='own' and to_side='enemy' and to_kind in ('unit','unit_or_structure') and coalesce(to_pick,'')!='nearest' and coalesce(on_side,'mine')!='enemy' and card in (select id from card where is_keyword=0 and id>0)"),
    ('aoe_damage', 'flat_do', "act in ('strike','start_attack') and origin='own' and to_side='enemy' and to_kind in ('unit','unit_or_structure') and coalesce(to_pick,'')!='nearest' and coalesce(on_side,'mine')!='enemy' and card in (select id from card where is_keyword=0 and id>0) and to_pick='all'"),  # Runeterra Judgment: one ally strikes all battling enemies
    ('multi_target_attack', 'flat_do', "act in ('strike','start_attack') and origin='own' and to_side='enemy' and to_kind in ('unit','unit_or_structure') and coalesce(to_pick,'')!='nearest' and coalesce(on_side,'mine')!='enemy' and card in (select id from card where is_keyword=0 and id>0) and to_pick in ('highest','lowest','chosen') and exists (select 1 from flat_do y where y.card=flat_do.card and y.ability=flat_do.ability and y.seq!=flat_do.seq and y.act in ('strike','start_attack') and y.origin='own' and y.to_side='enemy' and y.to_kind in ('unit','unit_or_structure') and y.to_pick in ('highest','lowest','chosen') and y.to_pick!=flat_do.to_pick and y.on_side is flat_do.on_side)"),  # Boomerang Blade: the strongest and the weakest enemy
    ('temporary_buff', 'flat_do', "act='stat_change' and lasts in ('this_round','next_round','n_rounds','next_own_turn') and coalesce(on_side,'mine')!='enemy' and params not like '%=-%'"),
    # stats by role, whatever a game calls them (Power / Health, or one strength stat that is both)
    ('attack_gain', 'flat_do', "act in ('stat_change','grow') and (params glob '*power=[1-9a-z]*' or params glob '*strength=[1-9a-z]*') and params not like '%=minus%' and coalesce(on_side,'mine')!='enemy' and (coalesce(on_kind,'')!='player' or " + BODY + ")"),
    ('defence_gain', 'flat_do', "act in ('stat_change','grow') and (params glob '*health=[1-9a-z]*' or params glob '*strength=[1-9a-z]*') and params not like '%=minus%' and coalesce(on_side,'mine')!='enemy' and (coalesce(on_kind,'')!='player' or " + BODY + ")"),
    ('player_attack_gain', 'flat_do', "act in ('stat_change','grow') and (params glob '*power=[1-9a-z]*' or params glob '*strength=[1-9a-z]*') and params not like '%=minus%' and coalesce(on_side,'mine')!='enemy' and on_kind='player'"),
    ('player_defence_gain', 'flat_do', "act in ('stat_change','grow') and (params glob '*health=[1-9a-z]*' or params glob '*strength=[1-9a-z]*') and params not like '%=minus%' and coalesce(on_side,'mine')!='enemy' and on_kind='player'"),
    ('stat_loss', 'flat_do', "(act='stat_change' and params like '%=-%') or (act='stat_set' and on_side='enemy')"),
    ('aoe_damage', 'flat_do', "act='damage' and on_pick='all'"),
    ('direct_damage', 'flat_do', "act in ('damage','excess_damage') and on_kind in ('player','any')"),
    ('ping', 'flat_do', "act='damage' and params like 'amount=1.0%' and not exists (select 1 from flat_when w where w.card=flat_do.card and w.ability=flat_do.ability and w.event in ('played','summoned','dies','killed') and w.obj_pick='self')"),  # can be dealt again: not a one-time hit when played or when it dies
    ('board_limit', 'flat_do', "act in ('stat_change','stat_set') and (params like 'size=%' or params like '%;size=%')"),  # the room a unit takes (Monster Train size, The Moon's whole side)
    ('self_destruct', 'flat_do', "act='kill' and on_pick='self'"),
    ('sacrifice', 'flat_do', "act='kill' and on_side='mine' and coalesce(on_pick,'')!='self' and coalesce(on_kind,'')!='player'"),
    ('evasion', 'flat_do', "act='cant' and param_event='blocks' and on_side='enemy'"),
    ('cant_block_self', 'flat_do', "act='cant' and param_event='blocks' and on_pick='self'"),  # my unit can't defend (Kaptain 30 Oct 2026)
    ('cant_attack', 'flat_do', "act='cant' and param_event='attacks' and coalesce(on_side,'')!='enemy'"),  # my own unit
    # the enemy stopped, by outcome (Kaptain 30 Oct 2026): can't attack or strike = deals no damage; can't attack and can't move,
    # or can't take its turn = can't act at all (Faeria "enemy creatures can't attack or move", Inscryption skips a turn)
    # (not Taunt or Provoke: "can't attack anything but this" only picks what it attacks; not "can't attack this": it guards itself)
    ('attack_lock', 'flat_do', "act='cant' and param_event in ('attacks','strikes') and on_side='enemy' and to_with is null and to_pick is null and to_kind is null and to_side is null"),
    ('disable', 'flat_do', "act='cant' and on_side='enemy' and to_with is null and to_pick is null and to_kind is null and to_side is null and (param_event in ('turn_start','acts') or (param_event='attacks' and exists (select 1 from flat_do d2 where d2.card=flat_do.card and d2.ability=flat_do.ability and d2.act='cant' and d2.param_event='moves' and d2.on_side='enemy')))"),
    # staying power (Kaptain 30 Oct 2026): healing itself or my units every turn; can't die, or coming back when it dies
    ('regeneration', 'flat_do', "act='heal' and (on_pick='self' or coalesce(on_side,'')='mine') and coalesce(on_kind,'unit')!='player' and exists (select 1 from flat_when w where w.card=flat_do.card and w.ability=flat_do.ability and w.event in ('turn_start','turn_end','round_start','round_end'))"),
    ('cheat_death', 'flat_do', "(act='cant' and param_event='dies' and coalesce(on_side,'mine')!='enemy') or (act in ('summon','revive','copy') and (card_ref=card or on_pick='self') and coalesce(to_side,'mine')!='enemy' and coalesce(eff_zone,'board') not in ('hand','discard','deck','deck_top','deck_bottom') and not (act='summon' and card_ref is not null and card_ref!=card and card in (select id from card where game='into_the_breach')) and exists (select 1 from flat_when w where w.card=flat_do.card and w.ability=flat_do.ability and w.event='dies' and w.obj_pick='self'))"),
    ('cant_move', 'flat_do', "act='cant' and param_event='moves' and on_pick='self'"),
    ('immobilize', 'flat_do', "act='cant' and param_event='moves' and on_side='enemy'"),
    ('bounce_enemy', 'flat_do', "act='return_to_hand' and (on_side='enemy' or (on_side is null and on_pick in ('chosen','all','random')))"),  # a unit of either side (Will of Ionia)
    ('polymorph', 'flat_do', "act='transform' and on_side='enemy'"),
    ('information', 'flat_do', "act in ('reveal','look')"),
    ('random_effect', 'flat_do', "on_pick='random' or act='give_random_keyword'"),
    ('junk_cards', 'flat_do', "act in ('create','keyword_action') and on_side='enemy' and coalesce(on_zone,eff_zone,'') in ('deck','hand','deck_top')"),
    ('hand_disruption', 'flat_do', "act in ('discard','obliterate','steal','draw') and on_side='enemy' and coalesce(on_zone,'') in ('hand','deck','deck_bottom')"),
    # more or faster of the base resource (mana, spell mana, Ember, faeria, Energy), every game alike; a second resource
    # (Bones, gems, Echo) is not it (Kaptain, 29 Oct 2026)
    ('base_resource_gain', 'flat_do', "(act in ('mana_gain','max_mana_change','harvest') and (coalesce(on_kind,'mana') in ('mana','spell_mana','player') or (on_kind in ('gem','secondary_resource') and " + SEVERAL_SUPPLIES + ")) and coalesce(on_side,'mine') in ('mine','any')) or (act='cant' and param_event='mana_spent' and on_kind='mana' and coalesce(on_side,'mine')='mine')"),
    ('cost_increase', 'flat_do', "act='cost_change' and params like 'cost=%' and params not like 'cost=-%' and on_side='enemy'"),
    # Claude's rules from the concept tree's definitions, 30 Oct 2026 (concepts no card had)
    ('disruption', 'flat_do', "on_side='enemy' and ((act in ('max_mana_change','mana_gain') and params like '%=-%') or act='spend_mana' or (act='cant' and on_kind='player' and param_event in ('played','drawn','mana_spent','harvests')))"),  # enemy mana or plays (Malicious Wisp, Fifth Canopic)
    ('board_clog', 'flat_do', "act='summon' and (to_side='enemy' or (on_side='enemy' and card_ref is not null))"),  # a unit put on the enemy side (Brood Parasite, Dubious Hags)
    ('board_wipe', 'flat_do', "act in ('kill','obliterate','capture','return_to_hand','transform') and on_pick='all' and coalesce(on_kind,'unit') in ('unit','any','unit_or_structure') and coalesce(on_side,'any')!='mine'"),
    ('mill', 'flat_do', "act in ('discard','obliterate','kill') and on_side='enemy' and coalesce(on_zone,eff_zone,'') in ('deck','deck_top','deck_bottom')"),
    ('friendly_fire', 'flat_do', "(act in ('damage','kill') and on_pick='all' and coalesce(on_side,'any')='any' and coalesce(on_kind,'unit') in ('unit','any','unit_or_structure')) or (act='damage' and on_side='mine' and coalesce(on_pick,'')!='self' and coalesce(on_kind,'unit')!='player')"),
    ('life_payment', 'flat_do', "act='damage' and on_kind='player' and on_side='mine'"),
    ('random_target', 'flat_do', "on_pick='random' and act in ('damage','kill','stat_change','give_keyword','stun','transform','return_to_hand','obliterate','move','heal','strike','silence') and coalesce(on_kind,'unit') in ('unit','player','any','unit_or_structure','position')"),
    ('multi_target_attack', 'flat_do', "act='damage' and coalesce(on_pick,'') not in ('all','self') and coalesce(on_side,'enemy')!='mine' and exists (select 1 from flat_do y where y.card=flat_do.card and y.ability=flat_do.ability and y.act='damage' and y.seq!=flat_do.seq and coalesce(y.on_pick,'') not in ('all','self') and coalesce(y.on_side,'enemy')!='mine' and (coalesce(y.on_pick,'')||coalesce(y.on_kind,'')!=coalesce(flat_do.on_pick,'')||coalesce(flat_do.on_kind,'') or y.on_pick='chosen'))"),
    ('in_hand_buff', 'flat_do', "act in ('stat_change','cost_change','give_keyword') and coalesce(on_zone,eff_zone,'') in ('hand','deck','deck_top') and coalesce(on_side,'mine')='mine'"),
    ('symmetric_effect', 'flat_do', "on_side='any' or (on_kind='player' and on_pick='all')"),
    ('condition_life', 'flat_if', "(coalesce(of_with,'')||coalesce(ev_obj_with,'')) like '%damaged%' and (coalesce(of_with,'')||coalesce(ev_obj_with,'')) not like '%not damaged%'"),
    ('condition_life', 'flat_do', "on_with like '%state i_ damaged%' or on_with like '%state in %damaged%'"),
    ('condition_life', 'flat_when', "obj_with like '%state i_ damaged%' or obj_with like '%state in %damaged%'"),
    ('low_life', 'flat_if', "of_kind='player' and of_side='mine' and attr='health' and op in ('le','lt')"),
    ('cost_condition', 'flat_if', "(attr='cost' and test in ('stat','have','count','event_count')) or (coalesce(of_with,'')||coalesce(ev_obj_with,'')) like '%cost %'"),
    ('hand_size', 'flat_if', "of_zone='hand' and test in ('count','amount_count')"),
    ('once_per_game', 'flat_when', "lim='once_per_game'"),
    ('reactions', 'flat_when', "actor_side='enemy' and event in ('played','targeted','activated')"),
    ('on_enemy_enter', 'flat_when', "(event in ('summoned','moves_onto') and obj_side='enemy') or (event='played' and actor_side='enemy' and obj_kind='unit')"),
    ('aura', 'flat_do', "origin in ('own','has_keyword') and act in ('stat_change','give_keyword') and on_pick='all' and lasts in ('while','permanent') and ability in (select a.id from ability a join event v on v.id=a.event where v.event='always')"),
    ('tribal', 'flat_do', "on_with like '%type is%' or on_with like '%type in%' or on_with like '%name_has%' or to_with like '%of:type i%'"),
    ('tribal', 'flat_when', "obj_with like '%type is%' or obj_with like '%type in%' or obj_with like '%name_has%'"),
    ('tribal', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%type i%'"),
    # board positions (any game with a grid, lanes or rows): any position = positional; neighbours = adjacency; columns = lanes
    ('positional', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position %'"),
    ('positional', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%position %'"),
    ('positional', 'flat_when', "obj_with like '%position %'"),
    ('adjacency', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % bordering%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % surrounding%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % sides%'"),
    ('adjacency', 'flat_if', "coalesce(of_with,'') like '%position % bordering%' or coalesce(of_with,'') like '%position % surrounding%' or coalesce(of_with,'') like '%position % sides%'"),
    ('lanes', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % ahead%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % first_in_front%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % same_column%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % behind%'"),
    # one lane against the other ("the creature opposing it", "on this floor"), formations (circuits), the lanes beside the
    # opposing one (Bifurcated Strike): every game alike (Inscryption, 29 Oct 2026)
    ('lanes', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % same_lane%'"),
    ('lanes', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%position % same_lane%'"),
    ('lanes', 'flat_when', "obj_with like '%position % same_lane%'"),
    ('link_formation', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % in_circuit%'"),
    ('link_formation', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%position % in_circuit%'"),
    ('rows', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % same_row%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % furthest_row%'"),
    ('variable_stats', 'flat_do', "act='stat_change' and on_pick='self' and params glob '*=[a-z]*'"),
    # damage, then the same amount to my side (Runeterra Drain: heal the Nexus; Stormbound drain: strength to the drainer)
    ('lifesteal', 'flat_do', "act in ('heal','stat_change') and link='then' and params like '%=event_amount%' and exists (select 1 from flat_do d2 where d2.ability=flat_do.ability and d2.card=flat_do.card and d2.act='damage' and d2.seq<flat_do.seq)"),
    ('death_count', 'flat_if', "event='dies' and test in ('event_count','amount_event_count','amount_count')"),
    ('combo_sequence', 'flat_if', "test='first_card' or (event='played' and span in ('this_round','last_round'))"),
    ('adjacency', 'flat_do', "on_pick in ('right_of_self','left_of_self')"),
    ('movement', 'flat_do', "act in ('swap','move') and coalesce(on_zone,eff_zone,'board')='board' and coalesce(on_kind,'') not in ('card','keyword','spell') and coalesce(on_side,'mine')!='enemy'"),
    ('forced_movement', 'flat_do', "act in ('swap','move') and coalesce(on_zone,eff_zone,'board')='board' and coalesce(on_kind,'') not in ('card','keyword','spell') and on_side='enemy'"),
    ('board_presence', 'flat_if', "test in ('count','amount_count') and of_zone='board' and of_side='mine'"),
    ('count_payoff', 'flat_if', "test='amount_event_count'"),
    ('condition_count', 'flat_if', "test='amount_count'"),  # an amount counting what is there now (Rakoan Champion)
    # conditions and kinds of card that any game can have (29 Oct 2026, Kaptain's review of the Runeterra keyword concepts)
    ('countdown', 'flat_do', "act='countdown_advance'"),
    ('countdown', 'flat_when', "event in ('counts_down','countdown_done')"),
    ('play_timing_condition', 'flat_if', "test='first_card'"),
    ('spells_played_condition', 'flat_if', "event='played' and test in ('event_count','amount_event_count') and span in ('this_round','last_round','this_turn','last_turn') and (ev_obj_kind='spell' or coalesce(ev_obj_with,'') like '%spell%' or coalesce(ev_obj_with,'') like '%skill%')"),
    ('combat_damage_threshold', 'flat_if', "event='strikes' and test in ('event_count','amount_event_count') and (attr in ('damage','power') or coalesce(ev_obj_with,'') like '%power %')"),
    ('nexus_damage_condition', 'flat_if', "event='nexus_damaged' and test in ('event_count','amount_event_count') and coalesce(ev_obj_side, of_side, 'enemy')='enemy'"),
    ('max_mana_condition', 'flat_if', "test='max_mana'"),
    ('card_presence_condition', 'flat_if', "test='have' and coalesce(op,'') not in ('not')"),
    # board ground (Faeria lands): changing, moving or taking a space's ground; entering or standing on enemy ground
    ('terrain', 'flat_do', "act='set_terrain' or (act in ('move','steal','kill') and on_kind='position')"),
    ('territory_trigger', 'flat_when', "event='moves_onto' and obj_with like '%same_space of position enemy%'"),
    ('territory_trigger', 'flat_if', "coalesce(of_with,'') like '%same_space%' and of_kind='position' and of_side='enemy'"),
    # the board as a research tool (29 Oct 2026, positional pass; any grid, hex or lane game): what a space is, who holds it,
    # where units may enter, shapes of areas, neighbours in triggers
    ('positional', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%terrain %' or coalesce(on_with,'') || coalesce(to_with,'') like '%distance %'"),
    ('positional', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%terrain %' or coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%distance %'"),
    ('positional', 'flat_when', "obj_with like '%terrain %' or obj_with like '%distance %'"),
    ('adjacency', 'flat_when', "obj_with like '%position % bordering%' or obj_with like '%position % surrounding%' or obj_with like '%position % sides%'"),
    ('terrain', 'flat_if', "coalesce(of_with,'') || coalesce(ev_obj_with,'') like '%terrain %'"),
    ('terrain', 'flat_when', "event='terrain_changed' or obj_with like '%terrain %'"),
    ('area_templates', 'flat_do', "origin='own' and act not in ('can','cant','move') and (coalesce(on_with,'') || coalesce(to_with,'') like '%position % straight_line%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % area_%' or coalesce(on_with,'') || coalesce(to_with,'') like '%distance %' or coalesce(on_with,'') || coalesce(to_with,'') like '%position in %' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % corner%' or coalesce(on_with,'') || coalesce(to_with,'') like '%position % starting_side%')"),
    # grid shapes any board game can have (v39, Duelyst): attacking from behind and getting behind an enemy are flanking; the
    # diagonal neighbours are adjacency; the centre column is a column (lanes)
    ('flanking', 'flat_if', "coalesce(of_with,'') like '%position is behind of it%'"),
    ('flanking', 'flat_do', "act in ('move','swap') and coalesce(to_with,'') like '%position is behind of % enemy%'"),
    ('adjacency', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % diagonal%'"),
    ('lanes', 'flat_do', "coalesce(on_with,'') || coalesce(to_with,'') like '%position % center_column%'"),
    ('placement_rules', 'flat_do', "origin in ('own','has_keyword') and act in ('can','cant') and param_event in ('summoned','played') and to_kind='position'"),
    ('zone_control', 'flat_do', "act='steal' and on_kind='position'"),
    # holding spaces of the map (Kaptain 30 Oct 2026), every game alike: making ground that is mine or works for me (Faeria lands,
    # Duelyst mana and summon spaces), placing units where cards normally can't go (anywhere: Airdrop; random tiles push the
    # Stormbound front line), harvesting wells, shielding my buildings (Into the Breach grid). Landmarks are cards, not spaces.
    ('zone_control', 'flat_do', "act='set_terrain' and (coalesce(to_with,'') || coalesce(on_with,'')) glob '*terrain is *' and (coalesce(to_with,'') || coalesce(on_with,'')) not like '%damage_space%' and (coalesce(to_with,'') || coalesce(on_with,'')) not like '%ocean%' and (coalesce(to_with,'') || coalesce(on_with,'')) not like '%chasm%' and (coalesce(to_with,'') || coalesce(on_with,'')) not like '%lava%' and (coalesce(to_with,'') || coalesce(on_with,'')) not like '%cracked%'"),
    ('zone_control', 'flat_do', "act='can' and ((param_event in ('summoned','played') and to_kind='position') or param_event='harvests') and coalesce(on_side,'mine')!='enemy'"),
    ('zone_control', 'flat_do', "act in ('summon','move') and to_kind='position' and coalesce(to_pick,'')='random' and coalesce(to_with,'') not like '% of %' and coalesce(to_with,'') not like '%surrounding%' and coalesce(to_with,'') not like '%bordering%'"),
    ('zone_control', 'flat_do', "on_kind='landmark' and coalesce(on_side,'mine')='mine' and act in ('give_keyword','heal','negate_damage','damage_reduction')"),
    ('control_reward', 'flat_when', "event='harvests' and obj_side='enemy'"),
    ('control_reward', 'flat_if', "event='harvests' and ev_obj_side='enemy'"),
    ('territory_trigger', 'flat_if', "coalesce(of_with,'') like '%same_space%' and coalesce(of_with,'') like '%enemy%'"),
    ('removal', 'flat_do', "act in ('kill','obliterate','capture') and (on_side in ('enemy','any') or (coalesce(on_side,'')='' and on_pick in ('all','random','chosen','lowest','highest') and on_kind in ('unit','unit_or_structure','anything','landmark')))"),
]


def derive(c):
    """flat_concept: concepts of the rows themselves, the keywords' concepts, and the shape rules above."""
    # "summon a Flying Demon Wing": Flying is the made card's own keyword, not one this card gives (Demon Wrangler moves nothing)
    c.execute("""delete from flat_do where rowid in (select g.rowid from flat_do s join flat_do g on g.card=s.card and g.ability=s.ability
                 and g.origin=s.origin where s.act in ('summon','create') and s.card_ref is not null and g.act='give_keyword' and g.on_pick='it'
                 and g.seq>s.seq and exists (select 1 from card_keyword ck where ck.card=s.card_ref and ck.keyword=g.keyword_ref))""")
    # who a row acts on decides its concept: the player is not a unit; my own unit moved is not forced; a unit levelling up on
    # the board is not a card upgraded in the deck
    ks = ','.join(repr(k) for k in ON_PLAYER)
    c.execute(f"update flat_do set concept='player_' || concept where on_kind='player' and concept in ({ks}) and not {BODY}")
    c.execute(f"update flat_when set concept='player_damaged' where concept='on_damaged' and obj_kind='player' and not {BODY}")
    c.execute("update flat_do set concept='movement' where concept='forced_movement' and on_side='mine'")
    # removal and harm done to my own side are not removal (Kaptain 17 Nov 2026): my unit killed or banished is a
    # sacrifice (itself: self_destruct; a spell removing itself: drawback), my unit or itself damaged or weakened is friendly_fire, my player damaged is life_payment
    # (a game whose player is a unit on the board: friendly_fire), my cards or resources lost are a drawback
    own = "(on_side='mine' or (on_side is null and on_pick='self')) and concept in ('destroy','banish','damage','debuff','stat_loss')"
    unit = "coalesce(on_kind,'unit') in ('unit','unit_or_structure','landmark','any','minion','structure')"
    spell = "card in (select id from card where category='spell')"
    c.execute(f"update flat_do set concept='drawback' where {own} and concept in ('destroy','banish') and on_pick='self' and {spell}")
    c.execute(f"update flat_do set concept='self_destruct' where {own} and concept in ('destroy','banish') and on_pick='self'")
    c.execute(f"update flat_do set concept='friendly_fire' where {own} and concept in ('damage','debuff','stat_loss') and on_pick='self'")
    c.execute(f"update flat_do set concept='sacrifice' where {own} and concept in ('destroy','banish') and {unit} "
              "and coalesce(on_zone,eff_zone,'board')='board'")
    c.execute(f"update flat_do set concept='friendly_fire' where {own} and concept in ('damage','debuff','stat_loss') and ({unit} or {BODY})")
    c.execute(f"update flat_do set concept='life_payment' where {own} and concept='damage' and on_kind='player'")
    c.execute(f"update flat_do set concept='drawback' where {own}")
    # a card or an orb moved between piles or slots (Slay the Spire) is no unit moving on the board
    c.execute("update flat_do set concept=null where act in ('move','swap') and concept in ('movement','forced_movement') and "
              "(coalesce(on_kind,'') in ('card','keyword','spell') or coalesce(eff_zone,'board')!='board')")
    c.execute("update flat_do set concept='level_up' where act='level_up'")
    # a status that a repair or heal only takes off (Into the Breach Fire, A.C.I.D.) is no card that waits to be healed
    c.execute("update flat_when set concept=null where event='healed' and exists (select 1 from flat_do d where d.card=flat_when.card and "
              "d.ability=flat_when.ability) and not exists (select 1 from flat_do d where d.card=flat_when.card and d.ability=flat_when.ability "
              "and d.act!='remove_keyword')")
    # a thing made for the enemy (Kaptain 18 Nov 2026, roster tag check): a copy put into the enemy's deck or hand is given to the
    # opponent (drawback); a unit summoned onto the enemy's side clogs it (board_clog); a cost raised is cost_increase on the
    # enemy, a drawback on mine and no concept of its own on both sides (symmetric_effect); cards traded between the players' piles are hand_deck_swap
    c.execute("update flat_do set concept='drawback' where concept='copy' and to_side='enemy' "
              "and coalesce(on_zone,eff_zone,'') in ('deck','deck_top','deck_bottom','hand')")
    c.execute("update flat_do set concept='board_clog' where concept='summon' and to_side='enemy'")
    c.execute("update flat_do set concept=case when on_side='enemy' then 'cost_increase' when on_side='mine' or (on_side is null and on_pick in ('self','it')) "
              "then 'drawback' end where concept='cost_reduction' "
              "and params like 'cost=%' and params not like 'cost=-%' and params not like 'cost=minus%'")
    c.execute("update flat_do set concept='hand_deck_swap' where concept='swap' and act='swap' and coalesce(on_kind,'') in ('card','spell')")
    # my unit back to hand, by what its rows say (Kaptain 18 Nov 2026): when it dies or leaves play, or from the board by an
    # effect or its own ability; a row that says neither whose unit nor from where keeps return_to_hand
    mine_back = "concept='return_to_hand' and (on_side='mine' or (on_side is null and on_pick in ('self','left_of_self','right_of_self','chosen','all','random')))"
    c.execute(f"update flat_do set concept='return_on_leave' where {mine_back} and exists (select 1 from flat_when w where "
              "w.card=flat_do.card and w.ability=flat_do.ability and w.event in ('dies','killed','leaves_play'))")
    c.execute(f"update flat_do set concept='return_from_board' where {mine_back} and coalesce(on_zone,eff_zone,'board')='board' "
              "and coalesce(on_kind,'unit')!='spell'")  # a unit or landmark (Unworthy Soul)
    c.execute("update flat_do set concept='recycle' where concept='return_to_hand' and on_kind='spell' and on_side='mine'")  # a spell back to hand (Puzzling Signposts)
    # the second tag reading (Kaptain 19 Nov 2026): a stat gain whose amounts are all lowered is stat_loss (Disarm, Sap, Stinky); a buff
    # given to an enemy weakens it (Spirit Fire); a unit played from the enemy's discard pile comes back (revive); my own unit marked
    # is no mark for later hits; all units moved to the enemy's side are moved by force (Nivellen); an enemy unit shuffled or put on
    # top of a deck from the board is sent back (Riptide, Keeper's Verdict); a unit summoned for the enemy with no place named clogs
    # its board (Dubious Hags); a spell aimed at it cancelled guards the unit (SpellShield: protection, Claude's choice)
    lowered = "(params like '%=-%' or params like '%=minus%') and params not glob '*=[0-9]*' and params not glob '*=[a-ln-z]*'"
    c.execute(f"update flat_do set concept='stat_loss' where concept in ('stat_gain','attack_gain','defence_gain','buff') and act in ('stat_change','give_keyword') and {lowered}")
    c.execute("update flat_do set concept='debuff' where concept='buff' and act in ('give_keyword','give_ability') and on_side='enemy'")
    c.execute("update flat_do set concept='revive' where concept='free_play' and act='play_card' and coalesce(on_zone,eff_zone)='discard' and on_kind='unit'")
    c.execute("update flat_do set concept=null where concept='mark_target' and on_side='mine'")
    c.execute("update flat_do set concept='forced_movement' where concept='movement' and act='move' and on_side is null and on_pick='all' and to_side='enemy'")
    c.execute("update flat_do set concept='bounce_enemy' where concept in ('recycle','tutor') and act in ('shuffle_into_deck','put_on_top') and on_side='enemy' "
              "and on_kind='unit' and coalesce(on_zone,'board')='board'")
    c.execute("update flat_do set concept='board_clog' where concept='summon' and on_side='enemy' and to_side is null and on_pick is null")
    c.execute("update flat_do set concept='protection' where concept='shield' and act='counter'")
    # "can": a card may do what is normally forbidden (Kaptain 18 Nov 2026). A rule for everyone (on all units of both sides, a
    # location's "cards can move here") is rule_change; a "can" a keyword brings takes that keyword's concept (Flying: movement);
    # the card's own "can" takes the concept of what it may do (Prime Spear may hit 3 tiles away: ranged; Push Beam any number of
    # times: multi_attack); a "can" no concept says stays without one (Mighty Leap blocks flyers: blocking)
    everyone = "on_pick='all' and on_side is null"
    c.execute(f"""update flat_do set concept=(select v.tree from vocab v join card k on k.id=flat_do.via where v.field='keyword' and
                 v.value in (k.game || ':' || k.name, k.name) and v.tree!='' order by v.value=k.name limit 1)
                 where act='can' and origin in ('has_keyword','uses_keyword') and not ({everyone})""")
    c.execute(f"""update flat_do set concept=case
                 when param_event='moves' then 'movement'
                 when param_event in ('attacks','strikes') and to_kind in ('position','landmark') then 'ranged'
                 when param_event in ('attacks','strikes') then 'multi_attack'
                 when param_event in ('summoned','played') and to_kind='position' then 'placement_rules'
                 when param_event='harvests' then 'zone_control'
                 when param_event='challenges' then 'target_choice'
                 when param_event='blocks' then 'blocking'
                 when param_event='activated' then 'activated'
                 else null end where act='can' and origin='own' and not ({everyone})""")
    c.execute("update flat_do set concept=null where act='become_leader'")  # a unit made the leader binds no player (Grandmaster Z'ir)
    # a stat set takes its concept by what is set (Kaptain 17 Nov 2026): on an enemy it is stat_loss;
    # doubled or halved, or equal to a count; otherwise a number or another unit's stat (stat_fixed)
    c.execute("update flat_do set concept='stat_loss' where act='stat_set' and on_side='enemy'")
    c.execute("update flat_do set concept='stat_multiply' where act='stat_set' and coalesce(on_side,'')!='enemy' and (params like '%=double%' or params like '%=half%')")
    c.execute("update flat_do set concept='variable_stats' where act='stat_set' and coalesce(on_side,'')!='enemy' and (params like '%=count%' or params like '%=event_count%' or params like '%=event_amount%' or params like '%=distinct%' or params like '%=sum%' or params like '%=lane_power%')")
    # a stat raised by itself (power +X equal to its own power) is doubled
    c.execute("""update flat_do set concept='stat_multiply' where act='stat_change' and coalesce(on_side,'')!='enemy' and exists (
                 select 1 from effect e join param p on p.effect=e.id join amount a on a.id=p.amount join target t on t.id=a.of_target
                 where e.ability=flat_do.ability and e.seq=flat_do.seq and e.act='stat_change' and a.attr=p.param and t.pick in ('self','it'))""")
    # hits that grow from its own health or armour: power set to or raised by it, damage equal to it (Formidable's look-alikes)
    c.execute("""update flat_do set concept='strikes_with_defence' where coalesce(on_side,'')!='enemy' and exists (
                 select 1 from effect e join param p on p.effect=e.id join amount a on a.id=p.amount join target t on t.id=a.of_target
                 where e.ability=flat_do.ability and e.seq=flat_do.seq and e.act=flat_do.act and a.attr in ('health','armor') and t.pick in ('self','it')
                 and ((e.act in ('stat_set','stat_change') and p.param in ('power','strength')) or (e.act='damage' and p.param='amount' and t.pick='self')))""")
    # Gwent Spying given to a unit that already stands on the enemy side (Treason, a seized unit) gives the opponent nothing
    c.execute("update flat_do set concept=null where concept='donate' and act in ('can','give_keyword') and coalesce(on_pick,'')!='self' "
              "and coalesce(on_side,'')!='mine' and card in (select id from card where game='gwent')")
    c.execute("insert into flat_concept select distinct card, concept, 'row' from flat_do where concept is not null and concept!=''")
    c.execute(f"insert into flat_concept select distinct card, 'player_' || concept, 'row' from flat_do where on_kind='player' and concept in ({ks}) and {BODY}")
    c.execute(f"insert into flat_concept select distinct card, 'player_damaged', 'row' from flat_when where concept='on_damaged' and obj_kind='player' and {BODY}")
    c.execute("insert into flat_concept select distinct card, concept, 'row' from flat_when where concept is not null and concept!=''")
    c.execute("insert into flat_concept select distinct card, concept, 'row' from flat_if where concept is not null and concept!=''")
    c.execute("insert into flat_concept select distinct ck.card, v.tree, 'keyword' from card_keyword ck join card k on k.id=ck.keyword "
              "join vocab v on v.field='keyword' and v.value=coalesce((select s.value from vocab s where s.field='keyword' and s.value=k.game || ':' || k.name), k.name) where v.tree!=''")
    # a keyword condition the card uses (Plunder, Reputation, Allegiance ...) gives the card that keyword's concept
    c.execute("insert into flat_concept select distinct a.card, v.tree, 'keyword condition' from cond cd join ability a on a.id=cd.ability "
              "join card k on k.id=cd.ref_keyword join vocab v on v.field='keyword' and v.value=coalesce((select s.value from vocab s where "
              "s.field='keyword' and s.value=k.game || ':' || k.name), k.name) where cd.test='keyword_condition' and v.tree!=''")
    for concept, table, cond in RULES:
        c.execute(f"insert into flat_concept select distinct card, ?, ? from {table} where {cond}", (concept, 'rule ' + concept))
    # drain whose life goes to the player (Runeterra's Nexus) is player_lifesteal; to my unit it stays lifesteal; a game whose
    # player is a unit on the board keeps both
    to_player = ("select card from flat_do where on_kind='player' and coalesce(on_side,'mine')!='enemy' and act in ('heal','stat_change','grow')")
    c.execute(f"insert into flat_concept select distinct card, 'player_lifesteal', rule from flat_concept where concept='lifesteal' and card in ({to_player})")
    c.execute(f"delete from flat_concept where concept='lifesteal' and card in ({to_player}) and not {BODY}")
    c.execute(f"update flat_do set concept='player_lifesteal' where concept='lifesteal' and card in ({to_player}) and not {BODY}")
    # a tank: a unit with the top 10% of its game's unit health (concept tree tank: high defence that holds the line)
    for (g,) in c.execute("select distinct game from card where health is not null").fetchall():
        hp = sorted(x for (x,) in c.execute("select health from card where game=? and is_keyword=0 and category='unit' and health is not null", (g,)))
        if hp:
            c.execute("insert into flat_concept select id, 'tank', 'rule tank' from card where game=? and is_keyword=0 and category='unit' and health>=? and health>0",
                      (g, hp[int(len(hp) * 0.9)]))
    # the top 10% of a game's printed costs (concept tree high_cost)
    for (g,) in c.execute("select distinct game from card where cost is not null").fetchall():
        costs = sorted(x for (x,) in c.execute("select cost from card where game=? and is_keyword=0 and cost is not null", (g,)))
        if costs:
            c.execute("insert into flat_concept select id, 'high_cost', 'rule high_cost' from card where game=? and is_keyword=0 and cost>=? and cost>0",
                      (g, costs[int(len(costs) * 0.9)]))
