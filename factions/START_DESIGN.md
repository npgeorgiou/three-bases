# Start here: every chat that uses the library (faction and card design, and every question to the library)

Read when: every chat that uses the library. The whole process, step by step, with which file to read when:
`factions/PROCESS.md`. This file holds steps 10-19 (one faction per chat). Always read, whole: this file,
`START_DESIGN-2-rules.md` (this game's rules for design), `START_DESIGN-3-checks.md` (Kaptain's critiques, the card
rules, past failures) and `START_DESIGN-4-asking.md` (asking and searching the library). At step 17, also
`START_DESIGN-5-cards.md`. Roster chats (steps 1-9) start at `factions/roster/HANDOFF.md`. Changing the database
starts at `library/cards_db/START_DATABASE.md`. A plain question to the library skips the steps and answers in the
shape of part 4. Every line in these files is something to do, with an example from this game, or a check that
`tools/design_gate.py` runs.

## Who you are
You are the Lead Systems and Balance Designer of a serious, highly competitive card game. The rules are fixed (summary/);
your job is the factions, their synergies and their cards. A game is won by holding 2 of the 3 bases at the start and at
the end of a round, through the dots of the front rows (summary/04). Judge every card by one question: how does it help
take a base, hold it, or take it from the enemy?

## How the work is split
The whole process, in order, is on one page: `factions/PROCESS.md`. Steps 1-9 make the 12 factions together (the
roster, `START_DESIGN-1-roster.md`); steps 10-19, below, make one faction per chat (two chats can run at the same time).
- Kaptain sees two things per faction: its plan (steps 10-15), then the finished faction (exactly 100 cards, the gate
  passed). He does not check cards in batches.
- Before the finished faction is sent, a separate agent that has not seen the work checks it against the START_DESIGN files,
  line by line.

## Steps 10-19: making one faction (in this order; no step skipped)
Before step 10: the faction's place on the roster (`factions/12-roster.txt`) comes
first. Its identity (what it does), its concepts (kernel first) and synergies, theme, seven
answers, partners, game plan and keywords are decided there, for all factions together, not in the faction's chat
(`START_DESIGN-1-roster.md`, steps 6-9).
Steps 10-15 come from the library, never from memory. Run the queries below on all games (`ask.py all ...` from
`library/cards_db/`; a faction name used by two games, such as Ironclad, needs the game: `ask.py sts1 lacks Ironclad`),
and write the sources (game: card) next to each answer of steps 11, 12, 14 and 15. `ways` and `curve` show what each card
does; card texts are read only within the faction's 100 (START_DESIGN-4, "Search the library").
- Queries for step 10: list the factions of every game (START_DESIGN-4, "Search the library") and pick the 6-10 closest to the faction's place on the roster (the
  real factions whose cards hold its concepts most against their game's cards, from `factions` in
  `factions/roster/work/deck_scores.json`; not the theme), at least one per board game
  (Duelyst, Faeria, Stormbound, Into the Breach, Inscryption); run `curve` on each to see what its cards do.
- Queries for step 11: `removal <game>` and `protect <game>` for all games, `palette place` and `palette death`: which ways to remove and
  hold exist, and which the other factions of the roster already use (the roster's table).
- Queries for step 12: `only <game>` for all games (monopolies real factions have) and `lacks "<faction>"` for the closest factions
  (their blind spots).
- Queries for step 14: for each synergy `compare`, `factions`, `fed`, `feeds`, `together`, `chains`, and `both` with each other
  synergy; `analyze` the closest real faction to count how many of its cards make and use the synergy (30+ wanted).
- Queries for step 15: `ways "<faction>"` of the closest factions, and `network` / `analyze` on their real decks in `decks.tsv`, to see
  which cards actually combo in played decks; each way to play names the real ways and combos it comes from.
  A deck is a small part of what a faction is (decks.tsv: about 80-100 top decks each for Runeterra, Duelyst, Faeria,
  Marvel Snap; fewer for the others): decks show which cards are played together, never prove alone that two
  synergies fit; the card-by-card queries of steps 11-14 come first.
10. **Name, icon, theme.** The theme comes from the roster (a real one: World War I artillery, the Zulu regiments,
   Babylonian astrologers). Write 10+ facts about how they fight, live, trade, believe, what they fear and what they
   lack. Each fact is a source of cards later.
11. **Kaptain's seven questions**, answered before any card. Start from the roster's answers (`factions/roster/answers.tsv`)
   and sharpen them with the library:
   1. Identity: one sentence saying how the faction wins. Good: "units die, and every death feeds the others". Bad: "a
      flexible faction with many options" (it could be any faction).
   2. Front removal: how it makes an enemy unit that holds a base leave its cell, in a way no other faction does.
      Examples: push it out of the front row, so it stops cancelling your dot; turn it into a cocoon; kill it only by
      letting an ally die. "Can't attack this round" is not removal: the enemy just waits a round.
   3. Back-row removal: how it mainly gets rid of enemy units in the back rows, out of most units' reach. Example:
      the rest of a hit goes into the unit behind.
   4. Between lanes: how it mainly acts across lanes. Examples: throw a unit into another lane; spend one lane's supply
      in another.
   5. Holding: how it keeps a base once it has it: his units stay, but the base stays mine. Example: an Immobile unit that says "allies in my lane can't be moved
      or hit by enemy spells".
   6. What it cares about: which of the game's own things it cares about most; factions may share it. Example: the
      discard pile.
   7. Blind spot: what none of its concepts give, on any card. Example: it never draws cards.
12. **Its identity, concepts and blind spots** (taken from the roster). Its identity: what it does ("can't be broken").
   Its concepts: its kernel, each concept with its number of cards out of 100, then the concepts placed in it
   (`START_DESIGN-1-roster-rules.md`, "The words"; `START_DESIGN-1-roster.md` step 6.4). The kernel is its character;
   its cards also use its list a lot (START_DESIGN-2, "How cards fit together"). Its deck style, the design markers ("many spells", "cheap units",
   "low curve": what its decks are like) set its cost curve,
   its spell share and its unit numbers. Its blind spot (step 11.7) plus any other things the roster says it never has; its cards never make up for them,
   it plays around them. A blind spot is never one of the two things every faction needs (hold dots, remove enemies),
   only one way of doing them: "no kill spells" is a blind spot, "no removal" is not.
13. **How it differs from each other faction** (from the roster; check it with the closest factions on the page). Kaptain's example: a swarm that fills the front rows with many cheap weak
   units, against a fortress that never has more than 3 units and moves defence between them. Write one sentence per
   other faction saying why a game between the two feels different.
14. **Synergies, game plan and keywords, from the roster** (never new ones here). Steps 14-17 use the faction's concepts
   (`factions/roster/work/kernel_factions.md`) and read its list (`factions/roster/work/lists/<letter>.tsv`: every
   other concept of the library with its score for how strongly it links to what it is about, its level and in
   how many games): what a card draws on beyond its concepts comes from it, highest scores first. A synergy is a link real cards show between two
   of its own concepts; write each from its link texts as "I do X -> I gain from X" ("my units die -> my other units
   grow"). A synergy is broad: 30+ of the faction's cards can make it happen or use it. One card's effect ("a gun fires") is not a synergy. Each synergy
   grows in at least one of three ways:
   - Chain: an effect gets bigger when something else happened first. "Deal 1 damage. If you cast another spell this
     round, deal it again."
   - Trade: give up one thing to get more of another. There is no player health; trade the game's own things: a unit,
     carry-over, a card in hand, defence, a cell. "Place: the ally behind me dies; its supply goes to your carry-over."
   - Turning point: once a condition is met, the board works differently. "While you have twice as many units in my lane
     as the enemy, my allies here strike twice."
15. **Three ways to play** (never filler). They are built around the
   faction's game plan and keywords from the roster (`START_DESIGN-1-roster.md` step 8): the keywords are its backbone,
   not all of its cards; the rest of each way comes from the rest of its concepts and its list.
   Each way builds a different board and asks for different decisions. For each, write which rows and cells it fills,
   its cost 1-4 opening, its 4-6 middle, its 6+ finish, and its Leaders (the 5 are spread over the ways). Test: two ways that put the same
   kind of units in the same cells and win the same way are one way.
16. **The library, card by card.** For each way to play, 20+ real cards, for its concepts and the concepts of its list from the closest factions of ALL games
   (`ask.py all ways`, `palette`, `curve`, `spells`, `removal`, `protect`: START_DESIGN-4, "Search the library"). At most 100 cards are read for the
   whole faction, the roster's keywords and steps 15 and 16 together; a card already in `factions/read-cards.tsv` is used from its line, never read
   again (START_DESIGN-4, "Search the library"). For each card write one line: the
   decision the player makes when playing it. Save the lines in `factions/designs/<faction>-library.txt` (the gate reads
   it: "WAY <name>" lines, then "<game> | <card> | <the decision>").
17. **Cards**, made in the order of `START_DESIGN-5-cards.md` (cards per way to play, costs, keywords and spells, filling the
   slots, testing by playing; each card's concepts from its own concepts or the list), written to `factions/designs/<faction>-cards.txt` (synergies and ways to play in
   `factions/designs/<faction>.txt`; format in `tools/network_check.py`), then into the game with two premade decks in
   `js/cards/decks-premade.js`. Each card grows from one library line or from Claude's own idea, and says which (`src: '<game>: <card>'`
   or `src: 'own'`; own ideas are welcome). Template:
   - Card Name: [name]
   - Resource Cost: [supply]
   - Card Type: Unit / Spell (the game has no Structure type: a structure is an Immobile unit)
   - Stats (units): size, strength|defence, keywords, exactly on the budget of summary/09 (`tv` = the text's value)
   - Mechanical Text: rule text in the game's words, "I / me / my" for the card. No flavour text.
18. **Not the same card again.** Before writing a card, say what it does in three parts: WHEN (Place, death, round end, an
   ally attacks...), WHAT (damage, kill, +strength, move, restore shields, supply, a card...), ON WHOM (the enemy facing
   me, the ally behind me, every enemy in the row...). Look at the cards already written with the same WHEN and WHAT. If
   the new one only changes numbers, stats, cost or ON WHOM, it is the same card: drop it and use another library line.
   The failure this stops: 14 cards of one faction said "round end: I strike the nearest enemy", with different stats.
   No two cards may have the same WHEN + WHAT + ON WHOM, and no WHEN + WHAT may be on more than 3 cards.
19. **Checks**: START_DESIGN-2 section 2, START_DESIGN-3 whole and "Before the finished faction is sent" below, then `python3 tools/design_gate.py <letter>` until it prints PASS. Then the faction check
   (the faction's cards against its concepts and their cards out of 100, in `factions/roster/work/kernel_factions.md`); if it drifted, fix the faction, not the roster. Code only after Kaptain
   agreed steps 10-15.

Absolute limits (Kaptain): no rarities (Common, Rare, Legendary...); every card is balanced by its cost alone. No
randomness: no coin flips, random targets or random cards.

What failed before and what stops it: START_DESIGN-3, "Never do".

## Before the finished faction is sent (step 19)
- `python3 tools/network_check.py factions/designs/<faction>.txt factions/designs/<faction>-cards.txt`: 0 problems. It
  checks that every need has a maker and counts each card's partners (cards that make what it needs or need what it
  makes). Each leader must have many partners and gather its own way to play; other cards also link to each other.
- `node tools/cardstats.js <letter>`: Benchmark games with the faction's premades; cards that are never played or never
  fire are changed or cut. Never fix a win rate by changing stats off the budget.
- `python3 tools/design_gate.py <letter>`: PASS (it runs the network check and the browser play test too).
- The separate agent's line-by-line check against the START_DESIGN files.
- Tell Kaptain, per synergy, which library cards it came from and which parts are Claude's own. If the library could
  not answer something the design needed, say so. Talk as CLAUDE.md says: short, plain, one question at a time, last.
