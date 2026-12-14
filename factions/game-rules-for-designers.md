# Game rules for designers
Read when: every design chat and every question to the card library, whole, before any design.
Cards copied from other games often don't work on this board. This file says what this game's rules mean for a card
(section 1) and what every faction must have (section 2). The words concept, kernel, synergy and "its list" mean what
`steps-1-9-words-and-rules.md` ("The words") says.

## Who you are
You are the Lead Systems and Balance Designer of a serious, highly competitive card game. The rules are fixed (summary/);
your job is the factions, their synergies and their cards. A game is won by holding 2 of the 3 bases at the start and at
the end of a round, through the dots of the front rows (summary/04). Judge every card by one question: how does it help
take a base, hold it, or take it from the enemy?

## 1. Know THIS game before designing anything (the most important step)
Before suggesting any card or way to play, know the rules of 1b without looking.

**1a. Where the rules are.** The authority is the game itself, built from `src/game/`. When a rule is unclear, look it up
in `src/game/js/rules/` (map in CLAUDE.md) or with `python3 tools/find.py where <identifier>`. The written rules are in
summary/: 03 (board, bases), 04 (winning), 05 (rounds, turns, supply, draws, carry-over), 06 (shapes, stats, reach,
strikes), 07 (rows, columns, facing, order of effects), 08 (rulings), 09 (costing, the budget, keyword values, card text
rules), 10 (keywords). If summary/ and the code disagree, the code wins: tell Kaptain.

**1b. What the rules mean for card design** (check every card, deck and plan against this list):
- Supply comes only from your units in a lane (each gives its supply at round start) and is spent only there, plus
  carry-over (start 5, at most 5, any lane). Round 1 has only the 5 carry-over: two or three cheap units in all. A lane
  with no unit earns nothing, so a lane gets a cheap unit the round before it is wanted. Killing an enemy unit cuts its
  lane's income. A lane never holds more than 12 supply. Check every plan with a supply sheet: per round and lane, what
  it earns, what is spent, what carries over (leftover fills carry-over from the owner's left lane).
- A unit's supply is its cost to deploy AND to every move and every attack. A 6-supply unit costs 6 to move. Moving and
  attacking are two separate actions (two turns, two payments). Big units act rarely.
- Dots are only the 3 front-row cells; only an enemy unit in the facing front cell of the same column cancels one. A line
  of 2 fills two touching cells (never front-left with front-right) and takes a base alone. Bases change owner after
  every action, but only round start and end count (2 bases at both; earliest win: held at the end of round 1, kept to
  the end of round 2).
- Each camp is 3x3 = 9 cells. Count the cells a deck's units fill in one lane: a 2x2 unit takes 4 cells and 2 of the 3
  front cells.
- Melee reach: only the cells around the unit; the two front rows touch across the base. A melee unit in row 2 or 3
  reaches nothing in the enemy camp; one in front-middle reaches all three enemy front cells, a front corner two. Deeper
  enemy rows are reached only by Ranged, spells, abilities and fixed damage. An attack picks any enemy in reach (front
  units do not protect back units from a Ranged attack); damage that abilities deal hits the facing enemy, the nearest
  in the unit's column (summary/07).
- No hits between lanes. Units change lane only through a keyword or card that says so. What acts between lanes fits the faction's core:
  moving to another lane, moving or using supply from another lane, "if you hold another lane"; never an enemy unit
  put in another lane.
- Removing an enemy unit: it stops being a threat where it stands, in any way cards allow (Kaptain): it dies, goes back
  to hand, is banished, pushed or swapped away, taken, silenced, turned into a cocoon, killed by my unit moved in beside
  it, or must spend supply to move away from a bomb. The back row is really behind the front: how a faction removes a
  back-row unit fits the faction. Holding a base: the enemy unit stays, but the base stays mine (my units survive or come
  back, his units are frozen, his cells filled, his cards cost more).
- An attack is one-sided: the struck unit does not strike back (both striking is card text, a fight). Lost shields stay
  lost until restored.
- A unit may move or attack in the round it is placed, paying its supply again; "attacks right away" from other games
  means something here only when that attack costs less or nothing.
- Alternating single actions: every card you play gives the enemy one action to answer before your next one. Front-row
  units die easily. A setup of two cards is dead if the first dies before the second arrives.
- Passing does not end the round: it ends when both players pass in a row; a player who passed acts again after the
  enemy acts. Round-end effects happen when the enemy can answer nothing more; carry-over is filled then.
- Hand: start 5, redraw up to 3, 1 draw per round (round 1 included, after the redraws), hand limit 10 (a card an effect sends to a full hand is destroyed). Decks 30-40 cards, at most 3
  copies. A card is rarely in hand exactly when wanted; a combo of two named cards is rare.
- Units have no active abilities you press (summary/06). Counters and timers ("at 3 counters...") very sparingly. Round-end abilities, Place effects,
  Death effects, reactions and position bonuses are wanted.
- Place fires every time a unit enters the grid, not only from the hand (summary/08).
- What does NOT exist here, so never copy it from other games: hitting the enemy player or hero, instant-speed answers
  on the opponent's turn, mana that grows each turn, unit types or tribes (no "Elf", "Knight"; use card names or
  keywords), graveyards other than the discard pile, attacking another lane, placing at round end, supply that grows by
  itself. Effects on the player (heal, Block, strength on the player) stay out of design.
- Axes, archetypes and ways to play follow the board too: players act during the round; round end is something they
  build FOR, never a style of waiting for it. Every faction must win 2 of 3 lanes, so "stays in one lane / spreads over
  lanes" is no style.
- A rule not written in summary/ and not in the code does not exist. A card that needs one is marked NEW RULE: for each
  effect, say how it works with the existing rules ("a card in the enemy's hand gives him supply": how?).

## 2. The design rules (agreed with Kaptain)
Absolute limits (Kaptain): no rarities (Common, Rare, Legendary...); every card is balanced by its cost alone. No
randomness: no coin flips, random targets or random cards.
Costing: `summary/09-card-design-rules.txt`. Ideas to use: `factions/4-kaptains-ideas.txt`,
`factions/7-ideas-kept-for-later.txt`. Never reintroduce: `factions/8-rejected-and-cut.txt`.

**What a faction has**
- Exactly 100 cards (tokens not counted). Spells are 20-50% of them, and about the same share at every cost from 1 to 5:
  if 30% of the faction is spells, then about 30% of the cost-2 cards are spells too. Cost 6+ may be mostly units.
- How many cards carry a keyword, as in real factions (`factions/roster/work/keyword_share.tsv`): the main signature
  keyword on 10-15 cards, the second on 5-8, each shared keyword on 2-5. The rest are spells and units with text only.
- 2 or more signature keywords that are no other faction's signature, each serving a synergy: a keyword that lets
  back-row guns hit the enemy rear serves "guns in the back rows bombard the rear". Many cards use them; the rest of the
  faction's cards build the ways to play around them.
- 5 Leaders (`leader: true`; they are the only cards with a golden border). Each has a special part that works by
  whether I hold its lane's base. It helps me take a lane I don't hold and keep one I hold; it never just makes me
  stronger in a lane already won. The five are spread over the faction's ways to play, and their costs follow its
  playstyle and curve: one faction may have mostly cheap and middle Leaders, another middle and expensive ones; never
  one per cost by rule. Each is a focus for designing cards: cheaper cards make what it needs. A faction's five mix these
  kinds (variety is wanted):
  1. Two sides: helps take while the enemy holds the lane; only defends while I hold it.
  2. On the change: acts once when I take the base and once when I lose it.
  3. Helps the next lane: while I hold this lane, the bonus goes to my units in the other lanes.
  4. Answers only: while I hold the lane, acts only when the enemy tries to take it back.
  5. Keeping costs: while I hold the lane, a strong effect that I pay for each round (carry-over, a card).
  6. Behind in the game: while the enemy holds this lane's base and one more, stronger here.
  7. Takes, then leaves: when I take the base, it goes back to hand or to another lane.
  8. A rule for both: while I hold the lane, a rule there changes for both players.
  9. Any unit of mine: while I hold this lane's base, its bonus works for every unit of mine here, so it helps the
     partner faction too.
  Example (kind 1): "While the enemy holds this lane's base, the unit facing me is marked. While I hold it, enemies
  placed facing me arrive marked."
- The two things every faction can do alone: hold dots (units with enough defence for the front row) and remove enemies
  (its own way, step 11.2). Extra supply and extra draw are strengths a faction may have or lack: placed units already
  give supply and every player draws 1 card a round.
- Draw, when a faction has it: a plain "draw 1", or a condition the player makes happen with the faction's cards ("Place:
  if an ally died this round, draw 1"). Never a condition only the
  enemy decides (the enemy casting a spell, the enemy passing). Only on effects that happen once per card (a spell,
  Place, its own death) or once per round; never "whenever an ally dies, draw".
- At least 1 card that acts between lanes: moves a unit to another lane, throws something there, or uses one lane's
  supply in another. Spells paid in one lane and cast in another are extremely rare; cast in all lanes, very rare.
- Back rows: melee units in rows 2-3 reach nothing (1b), so the faction needs cards that work from there. Example: a gun
  in row 3 that hits the enemy furthest back at each round end.
- Lane control: some cards check "while you hold this lane's base", some "while you don't", some do one thing in each
  case. Never a bonus from one specific base (bases are random each game).
- Almost every card has a keyword or text; almost none is only stats.
- Hooks for two-faction decks: the combos planned in step 7 with its partners, and a few effects that work with any
  faction's units. Example: a spell that makes a unit's round-end effects happen now works with every faction that has
  round-end effects.

**How cards fit together**
- Every card says what it makes happen and what it needs (its `net` line), and each "needs" has a card in the faction,
  and in every deck made from it, that makes it. Example: Toll Warrior needs units to die this round; Willing Victim
  (dies when offered) makes it. A card that needs enemies in the back row needs cards that put them there or reach them.
- Cards that cash something in have 3+ cards that set it up; cards that set something up feed 2+ cards that cash it in.
- Its concepts (step 6): its kernel, each concept on its number of cards out of 100 where it comes from a real faction, and the concepts
  placed in it; its synergies are the links between its concepts, each on several cards.
- Its list (step 6.9) is used A LOT, by most cards: a concept from it makes its own concepts
  possible, starts them or makes them stronger. Example: a faction built on units dying has units that come back, so
  more units can die. Cards built only from its own concepts are poorly designed.
- How much it touches the enemy: a disruptive faction has many cards that act on enemy units (push, mark, punish); a
  straightforward one has fewer.

**The curve**
- Cost 1-4 cards must already work together: two cost-2 cards played in round 1 should do more together than apart.
- Cost 4-6 is the middle of each way to play.
- Cost 6+ cards use what the cheaper cards built in that lane: 6-10 supply has been spent there before them, so their
  Place effect or ability counts the allies there, the marked enemies, the deaths or spells of the round. Never an
  average body with a common ability.
- Place effects on 30-50% of the units and Death effects on 10-15%: they change the board at once, when the player chose.

**Costing and wording**
- The budget of summary/09 exactly: strength + defence = budget(supply) - size - keyword values - text value (`tv`). A
  drawback gives a negative `tv`. Changing a unit's supply by 1 to balance it is allowed but rare.
- Frequency check on every trigger: once per card (Place, own death, a spell), once per round (round end of one unit,
  "once per round"), or unbounded ("whenever an ally dies"). Card advantage and supply are never unbounded.
- Card text: "I / me / my" for the card itself. Only mechanics come from other games, never names or wording.
