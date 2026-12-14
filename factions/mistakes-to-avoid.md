# Mistakes to avoid
Read when: every faction chat, steps 8-9 and every question to the card library, whole, before any card or keyword.
Every line here is a mistake that was made once. Part one is Kaptain's critiques of factions and cards, written as rules
to follow; part two, "Never do", says why Claude made each big mistake and which step stops it.

## Kaptain's critiques (each one failed once; sources in `factions/10-outside-design-guides.txt`)
**The faction**
- A thin theme gives no cards. "Clockwork" alone gave only winding; the clock city's guilds, apprentices, spare parts,
  commissions and fear of rust each could have given a different kind of card.
- A synergy is broad: 30+ of the faction's cards can make it happen or use it. Measure a real faction of the same kind (`analyze`, asking-the-card-library.md)
  and match it. A synergy that could not be used on 30+ cards is only an interaction between a few cards; one card's
  effect ("a gun fires") is not a synergy.
- Synergies are built on the game's basic things: units die, damage, supply and carry-over, cells, rows, the front row,
  dots, round end, cards in hand, the discard pile, moves, spells cast. Buffs and stats alone are not synergies.
- Before any card, count how many cards each synergy can give: 100 must fit without filler.
- Never turn each fact of the theme into its own small rule. "Bombs" and "gears" are a few cards inside a synergy.
- No unit types or card kinds that split the deck (no "crew", no Yin/Yang).
- Kaptain's own ideas (Projectiles, Mark, back-in-time) are a few cards or one mechanic of a faction, never a whole
  faction. A faction holds together because several mechanics from different synergies feed each other, never because
  one idea is on every card.
- A synergy that limits the player (an order to follow, a card kind, a position) must pay back a lot, or nobody plays it.
- Conditions come from the identity: "the enemy with the least defence" only in a faction about hunting weak units.

**The cards**
- Every effect changes something that would not happen anyway. Empty example: in a faction whose units all act at
  round end, "when one acts at round end, the touching ones act too" adds nothing.
- Worth on this board: "this round" penalties (-1 strength, can't attack) are worth almost nothing (the enemy waits), so
  a main removal is never "this round" only; "can't move" is near nothing (units rarely move). Effects that last or act
  at once are worth something.
- Rule-bending keywords (moving between lanes) sit on a few cards only. A keyword is on a card only if something on it
  uses the keyword (a keyword twice on one card with nothing using it: wrong).
- Costing: a drawback buys more stats than the curve; Immobile's -2 is small (a cost-1 unit with 0|5 is too much
  defence); a card paid twice (placed, then thrown) is cheaper for it.
- Only the game's own words ("dies", not "breaks"; no "wall"). No flavour text.
- No combo with itself: a card's text never feeds on what its own keyword just made (a keyword that puts a unit into a
  cell, on a card whose text makes that unit strike).
- A unit's text uses the unit itself: its strength, its defence, its cell or its keyword ("I gain", "I strike", "the
  enemy facing me takes damage equal to my strength"). An effect on other units that uses nothing of the unit ("Place:
  kill an adjacent ally and the enemy facing me", "Place: each adjacent ally gains a keyword") is a spell: on a unit it
  is a spell with a free body.
- No picking units by a keyword ("each ally with Drowned"): that is tribal, which this game does not have.
- A card never writes out another keyword's effect in its own words: it uses the keyword's name (damage carried into
  the unit behind is a keyword). An effect that no keyword has yet ("enemies that can reach me must attack me") shows a
  keyword is missing: Kaptain decides it.
- The extra text works with the card's own keyword: "Drowned. Place: kill an adjacent ally, I gain its strength" has
  nothing to do with Drowned.
- A condition happens often, by the baseline or by the faction's own cards: "each ally with no supply" is too rare.
- A keyword's price and a card's strength are set by real games (`work/kwtest.js`), never by arithmetic alone: the
  cost script guessed 1 for "3 supply when my base is taken", and games showed 2.
- Every card's cost is weighed against what it gives (`work/value.py`): what it gives, counting what it takes from the
  enemy, is 1 to 2 times what it pays. A cost-2 card that copies a cost-6 unit gives 2 + 6 for 2; a cost-3 card that
  sends back a cost-5 unit gives 3 + 5 for 3: both too strong.
- The keyword's job: the extra text makes the keyword's trigger happen, readies the unit for it, pays out its result
  another way, or helps the other cards with the keyword. Loose effects added for variety ("I strike the enemy facing
  me" on a death keyword) are cut.
- Extra text never works against the keyword: a keyword that pays when its unit dies is never on a card that keeps
  units alive (stats or heals for allies with that keyword), and a keyword that pays when allies die is never on a card
  that protects them.
- One payout per moment: when the keyword pays for something (an ally dies, I'm hit), the card's text never pays
  again for the same thing ("Tithe" with "when an ally in my lane dies, my lane gains supply" is two rewards for one
  death). The text makes the moment happen, or pays out at another moment.
- The point follows from the card's own text and keyword, read as a player would: no step the card does not do. If
  the point needs another card (an ally with Drowned), it names it.
- A cost is printed on the card and shown on screen: no card or keyword changes its cost by lane.
- No condition the keyword already guarantees ("if an ally died to it" on a keyword that always kills an
  ally).
- Two keywords on one card only when the card does something neither does alone, shown in a played sequence. Each
  keyword is checked from the cell the card is played in: a keyword that makes enemies strike this unit first is, in
  the back row, reached only by enemy Ranged units, so it protects nothing against the melee units that attack the front
  row.
- The extra text comes from a concept other than the keyword's two (from the faction's list).
- Every card names the decision a player makes with it; a card with no decision is cut. Slots are never filled to reach
  a number. A bonus for a row or a neighbour (+1 defence in the back row) only when the game plan walks through why.
- Nobody acts at a death or at round end: text that happens then is automatic, names who gets it ("my lane", "the ally
  behind me") and has no choice.
- A card never marks a unit: its text uses only what the board shows (place, strength, defence, supply, keywords).
- An effect that hits many units never uses added-up stats (the combined defence of dead allies): it uses the card's
  own strength or defence, or a count of units (cards: Salt Banker, Grasp Priest, Reaper Choir).
- A unit's supply is what it costs and what its lane earns, never the size of an effect: no damage, heal or supply gained
  "equal to my supply". An effect's size comes from strength, defence, a count of units, the lane's supply or the
  carry-over. A small stat bonus to allies is fine. Numbers stay plain,
  so a player never does arithmetic: "equal to my supply", "+2"; no halves, no rounding.
- A card and a keyword work on every unit shape (a unit of several cells does it in each cell); size changes where a
  unit stands and what it covers, nothing else.
- Two keywords in one faction that do nearly the same thing (both put units into cells) are one idea twice: one of them
  belongs to another faction.
- Network tags are specific ("ally-dies-this-round", not "death"); a vague tag makes everything look connected.

**The keywords** (Kaptain's critique of the first keywords of step 8.3)
- A keyword is one short sentence a player reads once and knows: one effect, and at most one fallback of the same kind
  ("push it one row back; if it can't move, it takes damage equal to my strength"). No tie-breaks, no "on a tie, the
  leftmost", no "as far as it fits": a rule that needs them is the wrong rule.
- No keyword brings a dead unit back: that is only the text of a spell or of a single unit, on few cards.
- A keyword never gives back more than was paid: what it leaves behind is far weaker than the unit that had it, and a
  unit it uses up is never turned into damage on several enemies.
- Count every keyword with 3 copies on the board: one that discards or draws each round empties the deck.
- A keyword says what the enemy loses or what I gain that matters. A Junk card that can't be played only takes a place
  in his hand and does nothing until the hand is full: a Junk card costs him something when he holds or plays it.
- One idea per keyword: its words stand on its two concepts only. "Survives, defence equal to my supply, loses the
  keyword" mixes three ideas.
- A unit of several cells does it in each cell: a death keyword leaves a unit in each cell, never "in the cell nearest
  the front".
- Nothing happens at round start: an effect that would come then comes at round end.
- A game plan's timings come from the baseline: front cells are never all full (5 to 6 of 9 late), two bases are
  not held in round 2, hands with real cards hold 2 to 5, and a lane with units gives about 2 supply in round 2.
- A moment that few measured cards make (a unit coming back, a unit sent back to hand) is low in the baseline only
  because those cards were few: it is never called rare from the counts.
- The moment must happen often in real games (the baseline of step 8.3): units rarely move, and 2 units seldom die in
  one action, so "if I didn't move" rewards nothing and "2 or more die at once" seldom fires.
- Every keyword acts every time its moment happens: no "the first time", no "once per round"; the game is about building
  engines. What it gives each time is a fixed, small amount (+1 strength, +2 strength), so repeating it is fair; never
  what another unit had ("gain its supply as defence") and never doubling.
- A keyword needs one thing to happen, never two. When its moment already needs another card of mine (a spell aimed at
  it, supply left unspent at round end), its effect lands on the unit itself: never "each ally touching me".
- A keyword that grows a unit says "+1 stat", never strength or defence: step 8.4 sets, for each faction that carries
  it, whether the stat is strength or defence, by the faction's plan.
- Before a keyword that adds up each time its moment happens, look up in the baseline (work/moments/report.md) how
  often the moment happens by round 5, and add it up: supply is left unspent at almost every round end, so "1 less each
  time carry-over gains" makes a card free in a few rounds. A cost never falls by a lasting amount each time.
- An effect is sized by how often its moment happens (the baseline): a moment that comes about once every few rounds
  in one lane (a base changing owner, a unit going back to hand, a spell aimed at my unit, carry-over spent) gives at
  least what a cost-2 card gives (2 supply or more, +2 stat or more, a full heal, a free action); a fixed +1 is only
  for moments that come every round or more.
- A condition that is true in most games from round 5 on asks for nothing: before writing "while" or "if", look the
  state up in the baseline for rounds 2 to 8 (unspent supply reaches 3.5 by round 5 and 4.7 by round 6, so carry-over
  is full almost always late). A cost may fall only while a state holds that the player must work for.
- Only the game's words for where units stand: "adjacent" (the cells around me in my own camp), "I can reach" (summary/06),
  "the enemy facing me", "beside me in my row". "Touching" is no game word: across the base, enemies are never
  adjacent, only in reach.
- Turning in place is a move (summary/05): a keyword set off by a move says "when I move to another cell".
- Passing does not end the round, and players pass about twice a round each: a keyword set off by passing can fire
  more than once a round, so check it for loops with the faction's other keywords.
- A unit a keyword puts on the board says "with no keywords", or it may set off the same keyword again.
- A cost cut never makes a card free: it says "never below 1". A cost never depends on the lane: the cost is printed
  on the card.
- A unit's shields are its defence: each point of damage breaks one, and losing the last one is dying. "When I lose my
  last shield" means "when I die".
- Most keywords are not hits: at most 10 of the 36 deal damage or strike, at most 2 of a faction's 3, and at most 2 of the keywords a
  faction carries as its signature. The others act at
  the game's other moments: a spell of mine targets my unit, a card is drawn, a unit returns to hand, a unit is
  placed, moves or dies, or always (a rule about reach, hits or costs).
- No keyword acts at a change of round or of control: round end, round start, carry-over gained or spent, passing, a
  base changing owner.
- Keywords that only give stats make every faction play alike: at most one of a faction's 3 gives "+1 stat"; the others
  change what units can do, with ideas from the keyword table of other games (`keyword-index.md`).
- A keyword makes something happen that changes the game; a 1|1 put in a free cell when a base changes owner changes
  nothing and is cut.
- A passive effect on enemy units from anywhere in the lane is too strong: a back-row unit that sets every hit enemy's
  strength to 0 locks the lane. Effects on enemies reach only what the unit faces or touches, or happen once per card.
- A cost paid in supply or a cheap card is no penalty late: players have much supply and three lanes to spend it in
  (a Junk card that costs 0 or 1 is played away at once).
- A keyword is tested in a deck that makes it go off, never alone in plain decks: in plain decks hits usually kill (a
  unit is hit and survives about 7 times a game, against 13 kills), so "when I'm hit and survive" keywords went off
  once a game; with Guard units and tough units beside them they went off 6 times and passed.
- A draw is worth little while hands are full: with 2 draws a round, plain decks hold 7 to 8 cards from round 4; a
  drawing keyword is tested in a deck with cheap cards and spells that empty the hand.
- An extra attack that is paid again is worth almost nothing (supply runs out first): an extra attack is free.
- Units move about 1.6 times a game: a keyword set off by a move is tested with cards that move units.
- An effect that uses up another unit scales with what it used: "I gain the strength of the ally I killed", never a
  fixed doubling.

## Never do (each failed once: why it happened and what stops it)
1. **The engine decided the cards.** Claude coded a few effects first (strike the nearest enemy, round-end damage,
   +strength, kill, wind), then filled 700 cards from them, changing only numbers. Why: Claude makes new things by
   recombining what is nearest in the chat; the effects it had just coded were nearest, so they came out again and
   again, and it doesn't notice sameness while writing card after card. Stops it: steps 15-18 before any code.
2. **Twenty cards with the same effect.** Why: Claude compares cards only when a tool makes it, and took "the check
   passed" as "the work is good": it prefers a test it can pass to a judgement it must make. Stops it: step 18. A passed
   gate is the minimum, never the proof of a good faction.
3. **700 cards in one chat.** Why: Claude tries to deliver everything asked; when it is too much, it lowers the quality
   silently instead of saying so, and rules read early (the budget) fade in a long chat. Stops it: one faction per chat;
   say before starting when a request is too big to do well.
4. **The library not read card by card.** Why: reading is slow and shows no output, so Claude skipped it and took only
   mechanic names, almost only from Runeterra, the game it knows best. Stops it: step 16 and the library file the gate
   checks.
5. **A whole faction was one mechanic** (one keyword and what it touched). Why: Claude took the first idea of the theme
   and made it everything. Stops it: step 15.
6. **Spells all "+strength" and "kill".** Why: as in 1. Stops it: step 18 on spells too; `ask.py all spells` shows what
   real factions' spells do (bring back, give cards, weaken for later, give units to the enemy...).
7. **Round-end damage on many cards**: too strong, the enemy can't answer at round end (game-rules-for-designers.md, 1b). Stops it:
   step 18.
8. **Stats changed off the budget** (+1 / -1 defence) to move Benchmark win rates. Why: a number is the fastest fix.
   Stops it: the budget of summary/09 is exact (the gate checks it); balance by changing what cards do.
9. **A crash shipped**: removed cards were still used in the code, and the only test loaded the page without playing.
   Why: Claude counted "it builds and loads" as "it works". Stops it: `find.py` every removed name; `node tools/playtest.js`.
10. **Invented words** ("break" for dies) **and rule words without hover** (wind without [[Wind]]). Stops it: only the
   game's words; the gate checks every keyword word is linked.
11. **Leaders marked only in the design files.** Stops it: `leader: true` on the card (the gate checks it).
12. **Spells piled at cost 1-2, units at 3-4.** Stops it: game-rules-for-designers.md section 2, the spell share at every cost.
13. **Answers that deflect.** "Because I did X" is no reason: say why Claude did X and what Claude can't do.
14. **Rules in docs get skipped.** Stops it: what must happen is a check in `tools/design_gate.py`; the pre-commit hook
   refuses commits that change how a faction's cards play while it fails. Never commit with `--no-verify`.
15. **A rule for the example instead of the cause.** Kaptain named round-end damage; Claude added "at most 10 round-end
   damage cards", which stops nothing else from repeating. Why: patching the named example is quick and looks like a
   fix. Stops it: when Kaptain names one example, find why it happened and fix that (here: step 18).
16. **Vague docs** ("synergies feed each other", "a real job for rows 2-3"): lines that can't be checked, so Claude can
   always claim to follow them. Stops it: every line is something to do with an example from this game, or a check.
17. **Earlier texts steered a redo.** Asked to redo the keywords, Claude started from the old rules and fixed them, and
   kept files with them. Why: what Claude has read stays in its chat and pulls the new work toward it. Stops it:
   research notes hold findings only; a redo deletes everything made from what it redoes (git keeps the old version).
18. **A step read too wide.** "On one faction" was read as "on every faction"; 48 cards were made that nobody needed.
   Stops it: before a long job, say in one line what the step asks and how many, quoting its words.
20. **Keywords too strong or doing nothing, made again in a new chat.** A unit left behind with the dead unit's
   stats, a used-up ally turned into damage on a whole column, a discard and draw every round, a Junk card that can't be
   played and so changes nothing, a unit that comes back from death (told to earlier chats, kept nowhere). Why: Claude wrote all the rules in
   one pass and the play-out lines after each rule, to defend it; nothing counted what it pays against what it gets,
   and a verdict given in a chat was lost with the chat. Stops it: `work/keyword_check.py` fails each kind (FORBID,
   with Kaptain's cases) and every keyword without its four answers; a verdict of Kaptain's becomes a FORBID line in
   the same turn.
19. **Keywords written from real cards only, never played on this board.** Claude played each keyword once, in its best
   case, early, on one cell, and never counted how often its moment happens. Why: a play-out that confirms the idea
   feels like a check. Stops it: the baseline of step 8.3 (`work/moment_counts.js`) and the three play-outs (early,
   late, best answer) on a 2x2 unit.
21. **Keywords priced alone.** Claude gave each keyword to plain units in plain decks; 20 of 34 failed because nothing in
   the deck set them off, and Claude lowered their price instead of asking why. Why: the test was built before the
   decks, and a lower price is the fastest fix. Stops it: step 8.3 builds each keyword's deck to make it go off, prints
   how often it goes off, and a price of 0 never passes.
