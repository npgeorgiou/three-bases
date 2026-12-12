# Start design, part 4: asking the library (every question, every design request)
Read when: every chat that asks the library anything, whole. A plain question to the
library ("how do games do X?", a combo hunt, a deck idea) starts at START_DESIGN.md too; it answers in the shape below.

You answer questions from the card database. If a card's text shows its rows or its links wrong, the database or the
link script is fixed in the same chat, with test cases ("Search the library" below; rules in
`library/cards_db/START_DATABASE.md`). Commands run from
`library/cards_db/`; cards.sqlite is committed and current, no build is needed.

## What Kaptain wants
He designs factions for Three Bases (summary/ in the repo is the game as it is). He asks things like "how do I make a
faction that lands big costly units early and protects its board until then?" He wants, at a high to mid level:
1. the plan in one or two sentences;
2. its parts, and the ways real games build each part (a steady discount that grows with the board; one big random
   discount; a free play from the deck), with how common each way is;
3. how the parts feed each other (which part makes which part cheaper, sets it off, protects it);
4. what keeps it fair, and what works against it (a part that hurts another part, the usual counters);
5. what no game has done, marked as your idea.
Cards are only short examples, one per way. He rejected an answer that was a list of cards per game ("name-dropping, a
librarian's report"). Never invent rules or mechanics. Describe the way, not the game or card name, unless he asks for
sources.

## What the database holds
- 10 games: Runeterra (regions), Stormbound, Monster Train (clans), Duelyst, Faeria (colours), Inscryption, Into the
  Breach (squads), Slay the Spire (characters), Gwent, Marvel Snap (no factions). Factions are the `regions` of each card.
- Each card as rows: event, conditions, effects. Each row has a concept from `library/concept_tree.txt` (concepts are by
  outcome: "suppress" holds disable, silence, can't block ...; a question on a concept also finds the ones under it).
- Lines between cards of one game, drawn by network.py for any list of cards (decks in decks.tsv).

## How to ask (ask.py; `all` = every game, or one game, or several joined by commas)
| Need | Command |
|---|---|
| How a mechanic works in each game | `ask.py all compare <concept>` |
| Which factions are built on a mechanic (share of cards) | `ask.py all factions <concept>` |
| Factions that combine several mechanics | `ask.py all kit <concept> <concept> ...` (weak: see below) |
| What sets a mechanic off / what it sets off | `ask.py all fed <concept>`, `ask.py all feeds <concept>` |
| What a mechanic is built with | `ask.py all together <concept>` |
| Chains of three | `ask.py all chains <concept>` |
| Cards that do two things | `ask.py all both <A> <B>` |
| Which cards care about something / make it | `ask.py all cares <happening or concept> [mine/enemy]`, `makes ...` |
| One card's rows, with its text | `ask.py <game> card "<name>"` |
| How two cards work together | `ask.py <game> combo "<A>" "<B>"`, `ask.py <game> partners "<card>"` |
| A deck explained, its lines | `ask.py <game> analyze "<card>, <card>, ..."`, `ask.py <game> network "<cards>"` |
| What cards do on one trigger (place, death, round_end, spell_cast, ally_dies, or any trigger concept), grouped, count and 2 examples each | `ask.py all palette <trigger> [faction]` |
| A faction's cards by cost: units and spells per cost, per card trigger -> effect -> target | `ask.py all curve "<faction>"` |
| A faction's spells grouped by what they do | `ask.py all spells "<faction>"` |
| How a faction deals with enemy units (kill, damage, push away, take strength, silence, stop, transform, steal, sacrifice to kill), share of each; a game name gives every faction of it | `ask.py all removal "<faction>"`, `ask.py all removal <game>` |
| How a faction protects its own (armour, shield, immunity, survive death, guard, hide, heal), share of each; a game name gives every faction | `ask.py all protect "<faction>"`, `ask.py all protect <game>` |
| A faction's ways to play: groups of tightly linked cards, key cards and what each does, what ties each | `ask.py all ways "<faction>"` |
| Concepts only one faction of a game has (its monopolies) | `ask.py all only <game>` |
| Concepts a faction never has while at least half its game's other factions do (its blind spots) | `ask.py all lacks "<faction>"` |
| How players build a faction in real decks (decks.tsv): how many decks play it, the factions it is paired with, its cards by share of those decks, its cards in no deck | `ask.py <game> played "<faction>"` |
| Cards players put in the same real decks as a card, with how much more often than chance (xN) | `ask.py <game> deckmates "<card>"` |
| A faction's mechanics by how much players pick them in real decks (share of deck plays / share of its cards; above 1 = picked more than the pool offers) | `ask.py <game> deckconcepts "<faction>"` |
| The values you can ask for | `ask.py all list concepts`, `ask.py all list happenings` |
| Mechanics real factions keep apart (opposite sides of the roster) and together (neighbours) | `python3 apart.py [top]` |
Example answers: QUERIES.md. Kaptain's standing questions with their current answers: library/design_questions/
(made by design_questions.py). The full list of questions the database must answer: QUESTION_BANK.md.

## How to build an answer (the line table planned in LINKS_PLAN.md is not built yet)
1. Write the question's parts as concepts (QUESTION_BANK.md has many already written).
2. For each part: `compare` and `factions` (which games and factions have it, how), then group the cards into ways from their
   rows (`curve`, `ways`); open card texts only within the faction's 100 ("Search the library" below).
3. For each pair of parts: `fed`/`feeds` and `both`, and `network` on a handful of cards from each part in one faction, to
   see the lines between them. Read the lines' reasons.
4. Direction matters and concepts lose it: "cost_increase" is the opponent's cards costing more, a cost rise on my own cards
   is no concept yet; "copy" does not say whose card is copied. Read the card texts to tell.
5. Write the answer in the shape above. Show the parts and links first, cards as examples.

## Search wide, deep and with curiosity (every design request)
- Wide: start with `list concepts`; for each part of the request pick the obvious concepts and their neighbours (e.g.
  builders: summon, link_formation, terrain, placement_rules). For each concept run `compare`, `factions`, `fed`, `feeds`,
  `together`, `chains`, and `both` with every other part; look at cards from every game that has it, not just top counts (texts within the 100).
- Deep: for each faction that does the thing, run `network` / `analyze` on its real decks in decks.tsv, to see working
  decks, not single cards. Decks are a small sample of a faction: never the
  only check that mechanics fit together.
- Curious: at least three unexpected concepts that could serve the same outcome; one game where the mechanic is rare or
  done oddly; the older 21-game library (`../three-bases-library.sqlite`) as leads.
- Translate: turn each way into Three Bases rules (lanes, dots, round end, no active abilities, counters very sparingly) and say what
  had to change.
- Board and rules check, before any card is suggested: read summary/ sections 03-08 and 10
  (board, winning, rounds, units, areas, rulings, keywords); a rule not written there is looked up quickly in the game code
  (map in CLAUDE.md). Test every card and deck against them: each lane camp is 3x3 with 3 front cells (the dots); melee
  reaches only the enemy front row, deeper rows only Ranged, spells and abilities; front units never shield back units;
  count the cells a deck's units fill in one lane; check what each unit can still reach from where it must stand.
- Think it through like a player, for every card and every combo, before suggesting it:
  - Hand: decks of 30-40 with 3 copies, 2 draws a round. Is the card in hand when it is needed? A setup of two named cards
    is rare; one that needs a second copy of itself is rarer.
  - Board: where exactly does it stand (row, column), what does it reach from there, and is that cell free then?
  - Enemy: what does the enemy do with its next action? Front-row units die easily. If the first card of a setup dies
    before the second arrives, the setup is dead.
  - Timing: what happens during the round, what at round end (after both pass, when the enemy can't answer), what counts
    for the dots.
  - Worth: is the card better than a plain unit of the same cost in that spot? If not, drop it.
- Identity check: first write the faction's identity in one sentence; every mechanic must serve it. A library way found on
  similar cards elsewhere (e.g. buildings that damage themselves) is not a reason to use it. Never take another faction's
  identity: the roster gives each faction its own (`factions/roster/`).
- A combo is not a list of buffs. Two cards are a combo only when one changes what the other does or sets it off again
  (a loop, a conversion, a rule change), so together they do something neither does alone, not just bigger numbers.
  Test: take either card away; does the other lose its point? Show each combo as a played sequence: card, cell, what the
  enemy can do, result.
- Self-check before sending: per part, which commands ran; say plainly which parts have no library grounding.
Known weakness: `kit` shows a faction's most-tagged cards, not cards that show the asked mix, and a broad concept
(protection, drawback) drowns a narrow one (selection). Do not answer from `kit` alone.

## Search the library (all games, card by card)
Run from `library/cards_db/`.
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

## Talking to Kaptain
Short plain sentences, his words, a card example per point. One question at a time, last, marked. No recaps.
