# The roster chat: all factions designed together, with their combos

Read when: every roster chat (steps 1-9 of `factions/PROCESS.md`). Read `factions/roster/HANDOFF.md` first (which
step is next), then this file, `START_DESIGN-1-roster-rules.md` (the words and the rules of every step) and
`START_DESIGN-2-rules.md` (this game's rules for design). The command of each step is in
`factions/roster/PIPELINE.md`. The roster writes no faction cards, no stats and no game code (step 8.5's test cards are only a check of the keywords).

Three Bases is a game of combos: decks mix 2 factions, and every faction combines well with 5 others (its
partners). Every number comes from the library by script; anything with no library source is marked as Claude's. Faction text uses plain
words Kaptain uses ("small hits", "the rest of the hit goes into the unit behind"), never library names.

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
   3. Design markers, per deck, each against its game's decks (top quarter: the marker; bottom quarter: its mirror; a
      set of decks carries one at twice its games' rate): many units / many spells, many buildings, low / high curve,
      cheap / expensive units, cheap / expensive spells, few big / many small units, strong / weak for cost, tough /
      fragile for cost, hits more / lasts more, plain / busy cards, summoned / played from hand. The full rules are in
      `work/deck_scores.py`; "many spells", "few big units" and "mostly summoned units" are Kaptain's, the rest Claude's.
4. **The links between concepts** (`roster_links.py links --concepts` -> `roster/concept_links.tsv`). For every two
   concepts of `work/concepts.tsv` (usable, helpers and out): `cards` = how much more often than chance their cards are
   linked, counted only through what of each card made the link (a concept a card has only from a "when..." part
   counts only when the other card makes that happen); `games` = in how many games real cards link them; `level` = the linked pairs as the slow level; `rare` for a pair chance gives under 5 linked pairs in every game (all linked pairs over all chance);
   `makes` (the share of the pair's links where a's card sets off or feeds b's card); the three most common link
   texts. Joined: `cards` 1.2+, or `rare` 3+ with a `level` of 1+. `apart.py` lists the concept pairs
   real factions keep apart.
5. **The map** (`work/roster_map.py`, run after step 6 -> `factions/roster-map.html`): a page for Kaptain to look at;
   no later step reads it. Every usable concept is a dot, placed near the concepts real decks hold with it; groups of
   concepts real decks play together are coloured; ticking factions lights their concepts, their strong card links and
   their deck style. The full rules are in `work/roster_map.py`.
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
   2. Before any keyword, read `factions/4-kaptains-ideas.txt` whole: Kaptain's ideas are used where they fit a synergy.
      The keywords of all factions are made together, as one pool, on this game's own things (dots and front cells,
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
   5. Once, on one faction only, to judge the method (the factions' real cards are made after step 9, one chat per
      faction, in steps 10-19 of `START_DESIGN.md`): each of its keywords carries 12+ different cards (cost 1 to 6, never the same card
      with other numbers); Kaptain judges. Each card's extra text is made from what the keyword needs, from the faction's
      list and from the library's cards (`src` names the real card, else `own` with the reason); it never fills a slot.
      Checks on every card: the card rules of START_DESIGN-3 ("The cards"), run by `work/keyword_cards_make.py <letter>`
      (the cards as data in `work/keyword_cards/<letter>.py`, their tsv and page, the checks).
9. **Kaptain agrees the 12 factions.** For all factions: the seven answers written from each faction's own concepts, game plan and keywords (every
   answer but which of the game's own things it cares about most differs from every other faction's; the blind spot
   is named from what none of its concepts give, "never draws cards"), the check script (`tools/roster_table_check.py`:
   each answer against the faction's concepts) and the pages Kaptain reads to agree them (written from `work/kernel_factions.tsv`, the plans and the keywords ->
   `roster/agree-<letter>.md`, one per faction: per faction its identity, concepts and synergies, theme, game plan, keywords, the seven answers,
   and one line per partner saying how the combo plays). Files under 150 lines.
