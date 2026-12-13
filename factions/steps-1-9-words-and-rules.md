# Steps 1-9: the words and the rules
Read when: every chat of steps 1-9, whole, after `steps-1-6-making-the-factions.md`.
The first part explains each word the steps use, once, with an example; the docs use these words in this sense only.
The second part holds the rules every step of 1-9 follows (Kaptain's).

## The words
- **Card library**: the database of 10 real card games (`library/cards_db/`); every card's effects are written there as rows.
- **Concept**: one thing a card does, as the library names it ("revive": a unit comes back; "attack_gain": a unit gains
  strength). A card that deals 2 damage and draws a card has two concepts: damage and drawing.
- **Linked cards**: two real cards of one game where an effect of one sets off or feeds an effect of the other (one
  kills a unit, the other grows when a unit dies). A link counts only for the two effects that made it.
- **Strongly linked concepts**: two concepts whose cards are linked far more often than chance (step 4 has the test).
  Concepts that only show up in the same decks are not strongly linked.
- **Built on**: a deck is built on a concept when it has far more cards with it than its game's decks usually have
  (8 healing cards where decks usually have 2).
- **Signature**: something a real faction does clearly more than the rest of its game: on 5 or more of its cards, and
  on at least 1.5 times the share its game has. Never a "when" ("when another unit dies": that is how its cards work)
  and never a drawback, unless the faction is about spending its own side.
- **Kernel** (or core): the 6 concepts a faction is built on, what it does. A real faction's are the 6 signatures real
  cards and decks put together most; an old idea's are its heart, the concepts its mechanisms are about, filled up to 6
  by Claude with concepts real cards link with that heart.
- **Fits**: how well a concept goes with a faction: the share of the faction's concepts that it is strongly linked with
  or shares decks with, the kernel counting 3 times.
- **Identity**: what the faction does, in one plain sentence, read from its kernel ("can't be broken"); an old idea's
  is its own "Idea:" line.
- **Part**: an old idea that is one strong twist, or too narrow to fill a faction, taken whole by a faction (step 6.5).
- **Its list**: every other concept, ranked by how well it goes with the faction (step 6.9). Cards draw on it.
- **Synergy**: two of a faction's concepts that real card pairs show working together: "my units die -> the other card
  brings them back (in 7 of 10 games)". Never written by hand.
- **Partner**: one of the 5 factions a faction combines with best (step 7).
- **Deck style**: what a group of real decks is like as a whole ("many spells", "cheap units", "low curve"; step 3).
  Never a concept.
- **Keyword**: a word on many cards that stands for one rule (Hearthstone's Overload).
- **The seven answers**: how a faction wins, removes a front unit, mainly removes back-row units, mainly acts between
  lanes, holds a base, which of the game's own things it cares about most, and its blind spot (what none of its
  concepts give: "never draws cards"). They are written by hand from the faction's concepts; what removing and holding
  mean: `game-rules-for-designers.md`, 1b.

## Rules for every step (Kaptain)
- A faction is one idea, never fruit salad and never two archetypes. Its kernel says what it does ("kills brutally",
  "thrives on spells"), never a "when". Concepts count by what they end in, not how ("can't attack" and "strength 0"
  both mean "deals no damage").
- Two kinds of proof count, each alone: real cards working together, and real decks playing things together that no
  card links (removal and protection, which rarely link).
- A kernel needs no "seen in 2+ games": few games have moving units, and Three Bases is a moving game.
- Real factions give general ideas and are never copied; anything only one game has (planeswalkers) is off. Hatching
  from an egg is not a summon; first strike is not in the game.
- Keywords make factions combo when they share them. Keywords are a faction's backbone, not all its 100 cards. A
  keyword that fits the theme but grows from no synergy is never made.
- How many cards each concept gets is decided in the faction's own chat; a keyword's cost value when its cards are made
  (summary/09).
- Every concept goes to the factions it fits best, or is listed with the reason no faction has it. A concept needs 5
  or more real cards in the library.
- Every game counts the same: every number is worked out in each game alone, then averaged, so a big game can't drown
  the others. Marvel Snap (no factions) and Monster Train (clans not measured) still count in every number about
  concepts. How many linked pairs a game has counts only a little (a slow level: 1 pair, 10 pairs, 100 or more), so a
  pairing that is rare in the ten games is never lost.
- A link counts only for what each card did in it: Ghost Rider brings a card back and Vibro-Shock Gauntlets give it +2
  Power, so the link is "revive with +2 Power", never "revive with supply". Test cases: `cases/roster.tsv`. Two concepts
  expected to work together that show 0 links are checked by script before the count is trusted.
- Card pairs that look wrong are mistakes in the library: they are read and fixed there with test cases, never hidden
  by a rule.
- A card's concepts are judged with its game's keyword rules, not its printed text alone (Monster Train's Offering
  plays the card for free when it is discarded).
- A script that counts concepts uses the whole concept list (`roster_links.concepts`) and walks links as
  `concept_tags.pair_links` does (`work/synergy_cards.py` is an example); a shorter list gives other counts.
- Scripts first; chats stay short. Card texts are read only where a card's rows can't answer: at most 500 for all of
  steps 1-9, by a low-cost model, within the budget Kaptain gives each time; every card read is logged in
  `factions/read-cards.tsv` and never read twice. The reader is told its budget and the cards already read, and never
  runs a search that prints the texts of cards it did not name.
