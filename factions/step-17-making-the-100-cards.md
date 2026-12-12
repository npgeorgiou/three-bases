# Step 17: making the 100 cards
Read when: step 17 of `steps-10-19-making-one-faction.md`, whole, before any card.
The order in which a faction's 100 cards are made, after Kaptain agreed its plan (steps 10-15) and with the real cards
of step 16 in hand. Each part is written in `factions/designs/<faction>.txt` before the next one starts, and no card is
written before parts 1-3 are done.

## 1. Cards per way to play
- Each of the three ways to play gets about a third of the 100 cards. A card that serves two ways counts for both.
- Each way alone fills a deck of 30 to 40 cards (summary/12), so it can be one of the premades.
- Write for each way: how many cards, how many of them units and spells, and which cells and rows its units fill.

## 2. Costs
- Before any card, write how many cards the faction has at each cost, 1 to 6 and more, from the real factions closest
  to it (`ask.py all curve`, asking-the-card-library.md, "Search the library").
- Each way to play gets its own opening (cost 1-4), middle (4-6) and finish (6+), as step 15 says.

## 3. Keywords and spells
- How many cards carry each keyword, and the share of spells: game-rules-for-designers.md, "What a faction has". Every other card
  is a unit with text only, or a plain unit where the faction needs bodies.
- Write the table: cost by cost, how many units with each keyword, units with text only, and spells.

## 4. Filling the slots
- Read `factions/4-kaptains-ideas.txt` whole first: Kaptain's ideas are used where they fit a way to play.
- Each slot of the table is filled from a library line of step 16 or from Claude's own idea, marked `src`.
- Each card follows the template of step 17, the rules of game-rules-for-designers.md, the card rules of mistakes-to-avoid.md ("The
  cards") and step 18 ("Not the same card again").

## 5. Testing by playing
- Each way to play gets short game positions, written as scenarios in `src/scenarios/`: one where the way should win
  the position, and one where the enemy's answer should beat it.
- A script plays each position and checks that the result is the one written. The script is made with the first
  faction's cards.
- A position that ends the wrong way means a card or a number is wrong: fix the card, never the position.

## 6. Then the checks
Step 19 of steps-10-19-making-one-faction.md: the rule checks, the design gate until it prints PASS, and the faction check.
