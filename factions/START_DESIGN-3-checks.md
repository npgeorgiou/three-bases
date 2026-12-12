# Start design, part 3: lessons, library, player view, before sending
Part of `factions/START_DESIGN.md` (read that first, whole; then parts 2, 3 and 4, whole).

## 2b. Lessons from Kaptain's critiques (each one failed once; sources in `factions/10-outside-design-guides.txt`)
**The faction**
- A thin theme gives no cards. "Clockwork" alone gave only winding; the clock city's guilds, apprentices, spare parts,
  commissions and fear of rust each could have given a different kind of card.
- A synergy is broad: in Runeterra, Shadow Isles' "units die" is made by 103 and used by 55 of its 221 cards. Measure a
  real faction of the same kind (`analyze`, section 3) and match it. If a synergy could not be used on 30+ cards, it is only
  an interaction between a few cards.
- Synergies are built on the game's basic things: units die, damage, supply and carry-over, cells, rows, the front row,
  dots, round end, cards in hand, the discard pile, moves, spells cast. Buffs and stats alone are not synergies.
- Before any card, count how many cards each synergy can give: 100 must fit without filler.
- Never turn each fact of the theme into its own small rule. "Bombs" and "gears" are a few cards inside a synergy.
- No unit types or card kinds that split the deck (no "crew", no Yin/Yang).
- Kaptain's own ideas (Projectiles, Mark, back-in-time) are a few cards or one mechanic of a faction, never a whole faction.
  A faction holds together because several mechanics from different synergies feed each other, never because one idea is
  on every card.
- A synergy that limits the player (an order to follow, a card kind, a position) must pay back a lot, or nobody plays it.
- Strong at / a little / weak at, written in the entry. No card gives the faction what its weak list says (a spell faction
  with "weak at melee" gets no melee buffs).
- Conditions come from the identity: "the enemy with the least defence" only in a faction about hunting weak units.

**The cards**
- Every effect changes something that would not happen anyway. Empty example: in a faction whose units all act at
  round end, "when one acts at round end, the touching ones act too" adds nothing.
- A main removal is never "this round" only.
- Worth on this board: "this round" penalties (-1 strength, can't attack) are worth almost nothing (the enemy waits);
  "can't move" is near nothing (units rarely move). Effects that last or act now are worth something.
- Rule-bending keywords (moving between lanes) sit on a few cards only. A keyword is on a card only if
  something on it uses the keyword (a keyword twice on one card with nothing using it: wrong).
- Costing: a drawback buys more stats than the curve; Immobile's -2 is small (a cost-1 unit with 0|5 is too much
  defence); a card paid twice (placed, then thrown) is cheaper for it.
- Only the game's own words ("dies", not "breaks"; no "wall"). No flavour text.
- How does it actually happen? For each effect, say how it works with the existing rules. "A card in the enemy's hand
  gives him supply": how? If the game can't do it, mark it NEW RULE.
- Every need of every card has a maker in the same faction, and in every deck made from it: a card that needs enemies
  in the back row needs cards that put them there or reach them.

- No combo with itself: a card's text never feeds on what its own keyword just made ("the unit my Wake puts strikes",
  "the units my Spawn puts gain Wake"); a card works with other cards ("Burst. Allies with Burst beside me have +1
  strength" is fine).
- The keyword's job: the extra text makes the keyword's trigger happen, readies the unit for it, pays out its result
  another way, or helps the other cards with the keyword. Loose effects added for variety ("I strike the enemy facing
  me" on a death keyword) are cut.
- No condition the keyword already guarantees ("if an ally died to it" on Offer, which always kills one).
- Two keywords on one card only when the card does something neither does alone, shown in a played sequence. Each
  keyword is checked from the cell the card is played in: Guard in the back row is reached only by enemy Ranged units,
  so it guards nothing against the melee units that attack the front row.
- The extra text comes from a concept other than the keyword's two (from the faction's list).
- Every card names the decision a player makes with it; a card with no decision is cut. Slots are never filled to reach
  a number. A bonus for a row or a neighbour (+1 defence in the back row) only when the game plan walks through why.
- Nobody acts at a death or at round end: text that happens then is automatic, names who gets it ("my lane", "the ally
  behind me") and has no choice.
- A card never marks a unit: its text uses only what the board shows (place, strength, defence, supply, keywords).
- An effect that hits many units never uses added-up stats (the combined defence of dead allies): it uses the card's
  own strength or defence, or a count of units (cards: Salt Banker, Grasp Priest, Reaper Choir).
- A keyword's own effect (damage, supply, units put) grows with the card (its defence, its cost, the number of units):
  never a flat 1. A small stat bonus to allies is fine. Numbers stay plain: no halves, no rounding.
- A card and a keyword work on every unit shape; size changes where a unit stands and what it covers, nothing else.
- Two keywords in one faction that do nearly the same thing (both put units into cells) are one idea twice: one of them
  belongs to another faction.

**Working**
- When Kaptain points out an error on one card or faction, find and fix the same error in all the others first.
- Network tags are specific ("ally-dies-this-round", not "death"); a vague tag makes everything look connected.
- Before sending, go through every line of the START_DESIGN files and know which part of the design passes it.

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
4. **The library not read card by card** (although the old card design method said so). Why: reading is slow and shows no
   output, so Claude skipped it and took only mechanic names, almost only from Runeterra, the game it knows best.
   Stops it: step 16 and the library file the gate checks.
5. **A whole faction was one mechanic** (one faction was only one keyword and what it touched). Why: Claude took the first idea
   of the theme and made it everything. Stops it: step 15.
6. **Spells all "+strength" and "kill"**. Why: as in 1. Stops it: step 18 on spells too; `ask.py all spells`
   shows what real factions' spells do (bring back, give cards, weaken for later, give units to the enemy...).
7. **Round-end damage on many cards**: too strong, the enemy can't answer at round end (START_DESIGN-2, 1b). Stops it: step 18.
8. **Stats changed off the budget** (+1 / -1 defence) to move Benchmark win rates. Why: a number is the fastest fix.
   Stops it: the budget of summary/09 is exact (the gate checks it); balance by changing what cards do.
9. **A crash shipped**: removed cards were still used in the code, and the only test loaded the page without playing.
   Why: Claude counted "it builds and loads" as "it works". Stops it: `find.py` every removed name; `node tools/playtest.js`.
10. **Invented words** ("break" for dies) **and rule words without hover** (wind without [[Wind]]). Stops it: only the
   game's words; the gate checks every keyword word is linked.
11. **Leaders marked only in the design files.** Stops it: `leader: true` on the card (the gate checks it).
12. **Spells piled at cost 1-2, units at 3-4.** Stops it: START_DESIGN-2 section 2, the spell share at every cost (the gate checks it).
13. **Answers that deflect.** "Because I did X" is no reason: say why Claude did X and what Claude can't do.
14. **Rules in docs get skipped.** Stops it: what must happen is a check in `tools/design_gate.py`; the pre-commit hook
   refuses commits that change how a faction's cards play while it fails. Never commit with `--no-verify`.
15. **A rule for the example instead of the cause.** Kaptain named round-end damage; Claude added "at most 10 round-end
   damage cards", which stops nothing else from repeating. Why: patching the named example is quick and looks like a
   fix. Stops it: when Kaptain names one example, find why it happened and fix that (here: step 18).
16. **Vague docs** ("synergies feed each other", "a real job for rows 2-3"): lines that can't be checked, so Claude can
   always claim to follow them. Stops it: every rule is a check or a concrete sentence with an example from this game.
17. **Earlier texts steered a redo.** Asked to redo the keywords, Claude started from the old rules and fixed them, and
   kept files with them. Why: what Claude has read stays in its chat and pulls the new work toward it. Stops it:
   research notes hold findings only; a redo deletes everything made from what it redoes (git keeps the old version).
18. **A step read too wide.** "On one faction" was read as "on every faction"; 48 cards were made that nobody needed.
   Stops it: before a long job, say in one line what the step asks and how many, quoting its words.

## 3. Search the library (all games, card by card)
How to ask: part 4, `START_DESIGN-4-asking.md`. Run from `library/cards_db/`.
- For a faction: `ask.py all ways "<faction>"` (its groups of linked cards), `curve` (its cards by cost, each as
  when -> what -> on whom), `spells` (its spells by what they do), `removal` and `protect` (how it removes enemies and
  protects its own), `analyze` on its whole card list (what its cards make happen and which cards use it).
- For a trigger: `ask.py all palette <trigger> [faction]` (everything cards do on Place, death, round end... grouped).
  Use it at step 18: it lists WHATs you haven't used yet.
- For boundaries: `ask.py all only <game>` (what only one faction has: its monopolies), `ask.py all lacks "<faction>"`
  (what a faction never has: its blind spots).
- For a synergy: `compare`, `factions`, `fed`, `feeds`, `together`, `chains`, `both`. Look at the cards' rows before
  trusting a count; open texts only within the 100 (below).
- Reading cards = opening a card's text. Lines from `ask.py` output (a card's rows: when -> what -> on whom) are not
  reading and are free. At most 100 card texts per faction, for its keywords (the roster's step 8) and its ways to play (steps 15-16) together;
  the key cards of the closest real factions' ways first (`ask.py all ways` shows what each key card does). First
  look up `factions/read-cards.tsv` (made with the first card read): a card listed there is never read again, its line says which way it showed. Every
  card read gets a line there (game, card, faction it was read for, the way it showed). When a card's text shows
  something its database rows or links get wrong or leave out, the database or the link script is fixed in the same
  chat, with a test case for that card and every card with the same error (`library/cards_db/START_DATABASE.md`).
- Factions per game: `select game, regions, count(*) from card group by 1,2` in cards.sqlite. Board games first
  (Duelyst, Faeria, Stormbound, Into the Breach, Inscryption), then Runeterra, Gwent, Monster Train, Slay the Spire.
- Translate every card into Three Bases (START_DESIGN-2, 1b) and say what changed. Example: Runeterra's "Strike the enemy
  Nexus" has no meaning here (no player to hit); the nearest thing is a strike on the unit cancelling your dot.

## 4. Think like a player (every card, every combo)
Part 4, "Think it through like a player" (hand, board, enemy, timing, worth, what a combo is).

## 5. Before sending
- `python3 tools/network_check.py factions/designs/<faction>.txt factions/designs/<faction>-cards.txt`: 0 problems. It
  checks that every need has a maker and counts each card's partners (cards that make what it needs or need what it
  makes). Each leader must have many partners and gather its own way to play; other cards also link to each other.
- `node tools/cardstats.js <letter>`: Benchmark games with the faction's premades; cards that are never played or never
  fire are changed or cut. Never fix a win rate by changing stats off the budget.
- `python3 tools/design_gate.py <letter>`: PASS (it runs the network check and the browser play test too).
- The separate agent's line-by-line check against the START_DESIGN files.
- Tell Kaptain, per synergy, which library cards it came from and which parts are Claude's own. If the library could
  not answer something the design needed, say so. Talk as CLAUDE.md says: short, plain, one question at a time, last.
