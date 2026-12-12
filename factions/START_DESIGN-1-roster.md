# The roster chat: all factions designed together, with their combos

Read `factions/START_DESIGN.md` and its parts 2-4 whole first, then `factions/roster/HANDOFF.md` (which step is next,
Kaptain's standing decisions) and this file, which holds every rule of the roster. The command of each step is in
`factions/roster/PIPELINE.md`. The roster writes no cards, no stats and no game code.

Three Bases is a game of combos: decks mix 2 factions, and every faction combines well with 5 others (its
partners). Every number comes from the library by script; anything with no library source is marked as Claude's. Faction text uses plain
words Kaptain uses ("small hits", "the rest of the hit goes into the unit behind"), never library names.

## The words
- **Concept**: a tag the library gives an effect ("revive": a unit comes back; "attack_gain": gains strength).
- **Concept instance**: one effect of one card that gives a concept (one row in the database). "Deal 2 to an enemy,
  then draw a card" is two instances: one of damage, one of drawing.
- **Card link**: two real cards of one game where an effect of one sets off or feeds an effect of the other
  (`links.sqlite`). Each link keeps which effect of each card made it, so it counts only for those effects' concepts.
- **Strong link**: two concepts joined by the step 4 rule through real card pairs: `cards` 1.2+, or `rare` 3+ with a
  `level` of 1+. A pair joined only by real decks is not a strong link.
- **Built on, holds**: step 3. A deck is **built on** a concept when it has so many more cards with it than its game's
  decks that chance can't explain it (score 1.96 or more: 8 heal cards where its game's decks average 2). A deck
  **holds** a concept when its share of cards with it is twice its game's average.
- **Signature concept**: what a real faction does clearly more than its game: a usable concept on 5+ of its cards,
  on at least 1.5 times its game's share (both numbers Claude's). Never a trigger or a condition ("when another unit
  dies"): those are how its cards work. Never a drawback, unless the faction is about spending its own side.
- **Kernel**: 6 signature concepts, the ones real cards or decks link with each other most (play styles count as one
  more link). It is what the faction does; nothing placed later replaces them. Its other signatures are placed like every
  other concept (step 6.4).
- **Card link, deck link**: two concepts are card linked when real cards link them at 1.2 times chance or more; deck
  linked when real decks of one game hold both at 1.2 times chance or more (each game alone, then averaged). Decks
  always count: they show what players of top decks choose to put together.
- **Card score, deck score**: how strongly two concepts go together, each 0 to 1 on a log scale where 8 times chance
  is 1; used only to break ties.
- **Fit**: the share of the concepts a faction has at that moment that a concept is card or deck linked with, the kernel
  counting 3 times. A share, so a faction does not pull concepts just by being big.
- **Identity**: what the faction does, in plain words, read from its kernel.
- **Partner**: one of the 5 factions a faction combines with best, by the combo ratings of step 7.
- **The faction's list**: every concept of the library (usable, helpers and out) except what it is about, each with its
  score for how strongly it links with it.
- **Helper**: a concept that only says when or how a card acts, one of the game's own things, or a thing for single
  cards (step 2). Never in a faction.
- **Synergy**: a strong link between two of the faction's concepts, shown by real card pairs, never written by hand:
  "makes your units die: the other card brings them back (in 7 of 10 games, 3.1 times chance)".
- **Design marker**: what a set of decks is like as a whole, read from their cards' type, cost, stats and text
  against their game's decks ("many spells", "cheap units", "low curve"; step 3). Never a concept.
- **Keyword** (in industry words, a mechanic): a word on many cards that stands for one rule (Magic's Exploit,
  Hearthstone's Overload).
- **The seven answers**: how a faction wins, removes a front unit, MAINLY removes back-row units, MAINLY acts between
  lanes, holds a base, which of the game's own things it cares about most, its blind spot (what none of its concepts
  give: "never draws cards"). They are written in design, from the faction's own concepts and the game's things
  (ranged units, rows, supply, lanes), as freely as cards allow; no script picks them. Removing: the enemy unit
  stops being a threat where it stands, in any way cards allow (Kaptain): it dies, goes back to hand, is banished,
  pushed or swapped away, taken, silenced, turned into a cocoon, killed by my unit moved in beside it, or must spend
  supply to move away from a bomb. Holding: the
  enemy unit stays, but the base stays mine (my units survive or come back, his units are frozen, his cells filled,
  his cards cost more).

## Rules for every step (Kaptain)
- Every game counts the same in every number: worked out in each game alone, then averaged. Games with no factions
  (Marvel Snap, Inscryption, Into the Breach, Slay the Spire, Monster Train) count in every number about concepts and
  their links.
- How well two things link is judged by how much more often than chance real cards link them, worked out per game;
  ties are broken by how many games show it. The linked pairs themselves count only as a level that grows slowly
  (`level`: 1 pair = 1, 10 = 2, 100 or more = 3), so a big game cannot drown the others and a pairing rare in the ten
  games is never lost.
- A concept needs 5+ real cards in the library (all games together).
- A script that counts concepts on cards or links uses the whole concept list (`roster_links.concepts`): a parent concept
  keeps only the cards none of its children carry, so a shorter list gives other counts. A script that walks card links
  walks them as `concept_tags.pair_links` does (`work/synergy_cards.py` is an example).
- Scripts, no reading agents. Card texts are read only where a card's rows can't answer: at most 500 cards for the
  whole roster, by a low-cost model, within the budget Kaptain gives each time; logged in `factions/read-cards.tsv`,
  never read twice. A reading agent is told its budget and every card already in `read-cards.tsv`, and never runs a
  command that prints the texts of cards it did not name (a search over texts): it can print many texts at once.
- A faction is built from two kinds of proof at once: card links (how its cards work through each other) and real
  decks (what is played with it although no card links them: removal, protection). A link of either kind counts.
- Every concept is looked at: it goes to the factions it fits best, or it is listed with the reason no faction has it.
- A card's concept is judged with the rules of its keywords, not its printed text alone (Monster Train's Offering plays
  the card for free when it is discarded), and with the rows that gave it the concept.
- A concept that means two things in different games is a library error: it is split in the library, with test cases,
  never limited to some games in a list.

## The stops
- **Kaptain agrees the factions** (step 6: identities and concepts; step 7: partners) and **Stop 1: Kaptain agrees
  the factions** (step 9).
- Then one chat per faction (two can run at once): steps 1-6 of `START_DESIGN.md`. **Stop 2: Kaptain agrees them.**
  Then cards, the gate, the faction check (the cards against the faction's concepts), a separate agent's
  review. **Stop 3: Kaptain gets the finished faction.**
- Pilot: the first two factions are partners with a STRONG combo; their premades play each other (`cardstats.js`) and
  one mixed deck shows whether the combo fires. **Stop 4: Kaptain decides whether the rest is built.**

## Steps 1-9, in this order (each uses only what the steps before made)
1. **The library's concepts** are fixed: a concept that means two things in different games is a library error, split
   in `flat.py` derive with test cases (`library/cards_db/START_DATABASE.md`), never limited to some games in a list.
   A rule of a game that no card text says is a record in its `game_rules.jsonl`. After a library change, `check_all.py`
   and `links.py` are rebuilt (`roster/PIPELINE.md`), Kaptain's OK first, and steps 2-6 are made again.
2. **The usable concepts** (`work/concept_catch.py` -> `work/concepts.tsv`, `work/concepts.md`). Every concept with
   5+ real cards, with its card count (`card_count`) and its games, sorted into three kinds
   (`work/concept_verdicts.tsv`: kind and reason, each marked Kaptain's or Claude's; a concept not in it is usable):
   - Usable: a faction can build on it. It says what a card does ("brings back a dead unit"), or reacts to something
     other cards make happen or build up ("when a card is drawn", "when another unit dies", "if your hand holds 5
     cards"). Where cards are placed and what they stand next to (neighbours, formations, position, long reach),
     auras, attaching, stacking counters, bonuses for this turn, expensive cards and my units that can't attack are
     usable too (Kaptain).
   - Helper: it only says when or how a card acts: every "when" about the card itself ("when played", "when it dies",
     "when it leaves play", "when it attacks", "when it is damaged", "when it becomes a target"; the effect after it
     counts by its own concept), "at end of round", "once per game", "choose one of two effects"; or it is one of the
     game's own things (lanes, bases, carry-over, rows); or it is a thing for single cards (used once, a drawback,
     choosing the target).
   - Out: it is not in this game (player health, blocking, answers on the enemy's turn, unit types, shops, supply that
     grows by itself) or Kaptain ruled it out (randomness).
   A parent in the concept tree keeps only the cards none of its children carry, so no effect counts twice; a parent
   left with under 5 cards, and every player_<concept>, is out.
   `work/concepts.md` shows the kinds in plain words for Kaptain.
3. **The real decks' scores** (`work/deck_scores.py` -> `work/deck_scores.json`), read by step 6 and the map. Real
   factions are never copied.
   1. Concepts: the usable concepts (step 2); a card counts each concept once (Claude's). Five unit measures are added,
      each against the card's game: unit, cheap unit, expensive unit, strong for its cost, tough for its cost (above
      the game's straight line of strength or defence by cost, Claude's).
   2. Scores: every deck of `decks.tsv` (the whole deck, all its cards, neutrals and staples too, never split by
      faction) and every real faction (43; Monster Train's clans are not measured), per concept: its cards with it,
      and the log-odds ratio with a prior (Monroe et al. 2008) against all the cards of its game (Claude's), as a
      z-score; 1.96 or more: the deck is built on it. Deck cards the library does not know are counted and reported,
      never guessed. Monster Train and Marvel Snap decks are in (Claude's).
   3. Design markers, per deck. Each is one number per deck against its game's decks: a deck has the marker when
      its number is in the top quarter of its game's decks, its mirror when in the bottom quarter; a set of decks
      carries a marker when its decks have it at least twice as often as their games' decks (both Claude's). The
      markers, each with its mirror: many units / many spells (share of units, of spells); many buildings, cards that stay in play
      and never move (Immobile here; no mirror: almost every deck has few); low curve / high curve (the deck's average
      cost); cheap units / expensive units; cheap spells / expensive spells; few big units / many small units (how many
      units and their cost); strong for its cost / weak for its cost; tough for its cost / fragile for its cost (the
      units against their game's straight line of strength or defence by cost); hits more than it lasts / lasts more
      than it hits (strength against defence); plain cards / busy cards (effects per card); mostly summoned units /
      mostly units played from hand (cards that summon against its unit cards). "Many spells", "few big units" and
      "mostly summoned units" are Kaptain's, the rest Claude's.
4. **The links between concepts** (`roster_links.py links --concepts` -> `roster/concept_links.tsv`). For every two
   concepts of `work/concepts.tsv` (usable, helpers and out): `cards` = how much more often than chance their cards are
   linked, counted only through what of each card made the link (a concept a card has only from a "when..." part
   counts only when the other card makes that happen); `games` = in how many games real cards link them; `level` = the linked pairs as the slow level; `rare` for a pair chance gives under 5 linked pairs in every game (all linked pairs over all chance);
   `makes` (the share of the pair's links where a's card sets off or feeds b's card); the three most common link
   texts. Joined: `cards` 1.2+, or `rare` 3+ with a `level` of 1+. `apart.py` lists the concept pairs
   real factions keep apart.
5. **The map** (`work/roster_map.py`, run after step 6 -> `factions/roster-map.html`): a page for Kaptain to look at;
   no later step reads it. Every usable concept is a dot. Two concepts sit close when real decks hold both more often
   than chance (a deck holds a concept when it has 2 or more cards with it and their share is twice its game's
   average); springs lay the dots out. The groups: concepts real decks play together (held together 1.5 times chance
   or more by 10 or more decks, found by Louvain); with no faction ticked each dot has its group's colour, the groups
   are listed on the right, and a concept in no group (grey) sits beside the 3 grouped concepts real decks hold with it most, or, when no
   decks do, the 3 real cards link it with most, or else beside its parents and children in the concept tree, or the concepts that share a parent with it. Ticking factions lights their
   kernel (big dots) and the other concepts it is about (middle), draws in the faction's colour the
   strong card links between what it is about, and shows its deck style (its design markers).
6. **The factions, from the real factions** (by script, with nothing to approve on the way; one sheet per faction for
   Kaptain). Every tie is broken by the concept key in alphabetical order, so every run gives the same result. In order:
   1. **Signatures**: for each real faction of the library (Monster Train's clans are not measured), its signature
      concepts, each with its number of cards out of 100: the real faction's own share. One real faction gives one
      faction; real factions are never merged into groups.
   2. **Kernel**: the 6 of its signatures that real cards or decks link with each other most (pairs linked 1.2 times
      chance or more). Card drawing, creating, copying and searching, spells, repeats, stealing, silencing and every
      way of disrupting the enemy's plans each count as one more link, so these play styles stay in the roster
      (Kaptain). The most cards above normal break a tie.
   3. **Which factions stay**: Slay the Spire's Watcher is no faction (Kaptain). A real faction with fewer than 6
      signatures is no faction (Claude's); its concepts still reach other factions through point 4. Of two that share half or more of their signatures, the one with more cards
      above normal in its kernel stays. Then 12 factions are kept (Kaptain), chosen one at a time:
      the strongest first, then each time the one with the most cards above normal minus its biggest share of
      signatures and of kernel concepts with the ones already chosen, so the factions are strong and different.
   4. **The other concepts, placed one by one** (Kaptain): 3 rounds; in each round every usable concept that is not a
      trigger or a condition goes, one at a time in alphabetical order, to the faction it fits best that does not have
      it yet. It goes only to a faction whose kernel has at least 2 concepts linked with it and where its fit is at
      least a half, so a set stays tight as it grows. A placed concept counts at once in the fit of the next one. So a
      concept is in at most 3 factions, and a faction has no cap. A faction never takes a concept that would make it
      share more than 3 tenths of the smaller one's concepts with a faction that has it; the concept then goes to its
      next best faction. A concept no faction has is listed in the sheet with its reason. Triggers and conditions come
      later, from the faction's list; "attack right away" and "act the turn it arrives" are neither.
   5. **Its name and people**: named after its kernel is known; its people come from one new world (Veyl), never a real
      place or people.
   6. **What of it acts on enemy units**: what it is about that the concept tree puts under "hurts the enemy". A
      faction with none is flagged, so design gives it a way to remove units.
   7. **Its decks and deck style**: the decks whose cards with what it is about make up twice the share its game's
      decks average or more; their design markers.
   8. **Its list** (`work/concept_list.py`): every concept with 5+ cards except what it is about, each with its score:
      in each game alone, (real links with what it is about + 1) / (links chance gives + 1), averaged over the games
      where both appear.
   **Kaptain agrees the factions**, seeing per faction its name, people, kernel with its cards out of 100, the concepts
   placed in it, what of it acts on enemy units and its deck style. `work/make_faction.py` makes one more faction from
   concepts Kaptain gives, placed the same way beside the roster.
7. **Combos and partners** (by script, `work/combo_rate.py` -> `roster/combos.tsv`). For every two factions, the strong
   links between a concept of one and a concept of the other that the other does not have, seen in 2 or more games.
   Each link counts 1 when one card sets off or feeds the other, 0.5 when it only makes a card stronger (0.25 under 3
   times chance). STRONG: 10 or more, with 3 or more links whose two halves are each on 10+ of the 100 cards; OK: 4 or
   more, with 1 or more such link; WEAK: less; NONE: no link (all numbers Claude's). AGAINST (one's kernel works
   against the other's) is not found by the script; it is marked by hand when seen. A faction's partners are its 5 best
   pairs, STRONG before OK (Kaptain: 5 partners); a pair is a partner when either faction picks it. Each pair shows its
   three strongest links in the library's words; how a combo plays on the board is walked through in step 8. A test
   column is filled by playtests, and what does not work in play is removed.
8. **Game plan, then keywords** (`roster/plans.tsv`, `roster/keywords.tsv`).
   1. Each faction's game plan: how it takes and holds 2 bases over a few turns with its synergies, walked through on
      the board (which cell, what happens, what the enemy does with his one action between). Each plan is checked with a
      supply sheet: per round and lane, what the lane earns, what is spent there and what carries over (START_DESIGN-2,
      1b); a lane with no unit earns nothing.
   2. The keywords of all factions are made together, as one pool, on this game's own things (dots and front cells,
      rows, columns, lanes, the 3x3 camp, unit size, supply per lane, carry-over, round start and end, one action per
      turn, moving, reach, strikes and fixed damage, the hand, the discard pile, Immobile). Each grows from a synergy
      and names the real card pairs of that synergy (2+ games) as its sources. A keyword's rule is written from
      research, never from the names of its two concepts: for each of its two concepts, on all 10 games
      (`ask.py all compare`, `palette`, `curve`, `ways`, `factions`, `fed`, `feeds`, `together`, `chains`, `both`;
      START_DESIGN-4), find how real cards do it, what sets it off, what it sets off, which neighbouring concepts
      serve the same outcome, and how the effect grows with the game (a fixed 1 damage is nothing late). The findings
      (ways with their share, the cards' rows as examples) are saved in `roster/keyword_research.md` and its parts:
      findings only, never a keyword's rule, so a later chat writing the rules is steered by the findings alone. Each rule
      is written from the findings and says which finding it comes from; an earlier rule text is never read first. A
      keyword's effect scales with the card that has it (its defence, its cost, the number of units it touches); a flat
      number never stands alone. Numbers stay plain, so a player never does arithmetic: "equal to my supply", "+2";
      never halves or rounding.
      A keyword never depends on a unit size: it works on every shape (a unit of several cells does it in each cell).
   3. A keyword is a signature of the factions that have its synergy: they carry it on many cards. Any other faction
      carries it on a few cards where it fits: it has one of the keyword's two concepts, and the other is among the 30
      concepts of its list that link most with it (seen in 2+ games; the 30 is Claude's). No keyword is barred from a faction by rule; one that doesn't fit is simply not there
      (Wake, "when I die, a unit takes my cell", fits a faction that puts units into play, not one that burns from afar).
      Two keywords of one faction never give nearly the same result (Wake and Spawn both put units into cells): the one
      that fits another faction's identity better (Spawn: the faction that spams units) is not the first faction's
      signature, and is not carried by it either; `work/keywords_make.py` lists these as "not for".
      Where it can, one faction makes what a keyword needs and a partner gains from it. Every faction has at least 2
      signature keywords that are no other faction's signature.
   4. A script checks (`work/keyword_check.py`): every faction has 2 or more signature keywords that are no other
      faction's signature; the signature factions of a keyword are exactly those with its synergy, except the factions it is "not for"; every faction that
      carries it a little fits it as point 3 says. A lane never holds more than 12 supply. A rule the game lacks is marked NEW RULE.
   5. Once, on one faction only, to judge the method (the factions' real cards are made after Stop 1, one chat per
      faction, by `START_DESIGN.md`): each of its keywords carries 12+ different cards (cost 1 to 6, never the same card
      with other numbers); Kaptain judges. Each card's extra text is made from what the keyword needs, from the faction's
      list and from the library's cards (`src` names the real card, else `own` with the reason); it never fills a slot.
      Checks on every card, run by a script made with the cards (`work/keyword_cards_make.py <letter>`: the cards as data in `work/keyword_cards/<letter>.py`, their tsv and page, the checks):
      - No combo with itself: the extra text never feeds on what the same card's own keyword just made; a card
        works with other cards, never alone. Bad: "the unit my Wake puts strikes the enemy facing it", "a second unit is
        put behind me" on Wake, "the units my Spawn puts gain Wake", "carry-over gains 1 for each unit my Spawn puts".
        Fine: the text uses other cards on the board: "Offer. A 1-cost 1|2 unit is put in the cell of the ally that
        died", "Burst. Allies with Burst beside me have +1 strength".
      - The keyword's job: the extra text does a job of the keyword's own plan: it makes the keyword's trigger happen,
        readies the unit for it, pays out its result another way, or helps the other cards that have the keyword
        ("Burst. Allies with Burst beside me have +1 strength"). It is never a loose effect added for variety
        ("I strike the enemy unit facing me" on a death keyword with no reason in the plan).
      - No condition the keyword already guarantees ("if an ally died to it" on Offer, which always kills one).
      - Two keywords on one card only when the card does something neither does alone, shown in a played sequence.
      - Another concept: the extra text comes from a concept other than the keyword's two (from the faction's list).
      - The point: each card names the decision a player makes with it, and a card with no decision is cut. A bonus
        for a row or a neighbour (+1 defence in the back row) is written only when the faction's game plan walks through why.
      - Nobody acts at a death or at round end: text that happens then is automatic, names who gets it ("my lane", "the ally behind me") and never has a choice.
      - A card never marks a unit. Its text uses only what the board already shows (place, strength, defence, supply, keywords); no lasting "chosen" or "cursed" state, no new sign on a unit.
      - An effect that hits many units never uses added-up stats (the combined defence of dead allies); it uses the card's own strength or defence, or a count of units (the grid has 9 cells and a lane holds 12 supply, so a count stays small). Added-up stats hit one unit. Check by multiplying: amount times units hit, against a full lane.
      - The keyword's own effect (damage, supply, units put) grows with the card (its defence, its cost, the number of units): never a flat 1. A small stat bonus to allies is fine.
      - A card works on every unit shape.
      - Each keyword on a card is checked from the cell the card is played in: Guard in the back row is reached only by
        enemy Ranged units, so it guards nothing against the melee units that attack the front row.
9. **Stop 1** for all factions: the seven answers written from each faction's own concepts, game plan and keywords (every
   answer but which of the game's own things it cares about most differs from every other faction's; the blind spot
   is named from what none of its concepts give, "never draws cards"), the check script (`tools/roster_table_check.py`:
   each answer against the faction's concepts) and the Stop 1 pages (written at step 9 from `work/kernel_factions.tsv`, the plans and the keywords ->
   `roster/STOP1*.md`: per faction its identity, concepts and synergies, theme, game plan, keywords, the seven answers,
   and one line per partner saying how the combo plays). Files under 150 lines.
