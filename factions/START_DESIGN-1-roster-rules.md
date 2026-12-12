# Roster rules: the words and the rules of steps 1-9
Read when: every roster chat (steps 1-9), before its step, after `START_DESIGN-1-roster.md`'s opening.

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
- A faction is one idea, never fruit salad and never two archetypes. Its kernel is what it does ("can't be broken",
  "kills brutally", "thrives on spells"), never a trigger or a condition. Concepts count by outcome, not by mechanism;
  card links and decks both count (a faction that protects has few card links, but it protects). No "2+ games" rule
  for a kernel: few games have moving units, and Three Bases is a moving game.
- Real factions inspire and are never copied: only general ideas; anything specific to one game (planeswalkers) is
  off. Hatching from an egg is not a summon; first strike is not in the game.
- The play styles of drawing, creating, copying and searching cards, spells, repeats, stealing, silencing and
  disrupting the enemy's plans stay in the roster.
- Combos (step 7) come before the game plan and keywords (step 8). Step 7 counts only links between concepts the two
  factions do not share. Combos are judged once, on this board (STRONG, OK, WEAK, NONE, AGAINST; partners are STRONG
  or OK); `combos.tsv` has a test column, and a combo that does not work in play is removed.
- Shared keywords make factions combo. The keywords are a faction's backbone, not all its 100 cards. A keyword that
  fits the theme but grows from no synergy of the factions that carry it is never made.
- How many cards each placed concept gets is decided in each faction's chat; each keyword's budget value is set when
  the faction's cards are made (summary/09).
- The pages of step 9 are easy and lively to read: one line per answer, one line per partner saying how the combo plays. The
  check script fails on words that break the game's rules ("move first", "strikes first", "placed at round end").
- After a change to the library's records, `vocab.tsv` or `flat.py`: `python3 check_all.py <any game>` (about 14
  minutes), then `PYTHONHASHSEED=0 python3 links.py` (about 6); tell Kaptain the time and wait for his OK.
- A link counts for two concepts only through what of each card made it (Ghost Rider brings a card back, Vibro-Shock
  Gauntlets give it +2 Power: revive with +2 Power, never revive with supply). Cases: `cases/roster.tsv`. Two concepts
  expected to work together that show 0 links are checked by script on that one pair before the count is trusted.
- Card pairs that look wrong are library errors: they are read, fixed in the library with test cases, and never
  filtered out by a rule.
- Chats stay short; scripts first.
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
