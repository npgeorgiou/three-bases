# START_DESIGN part 5: the 100 cards (step 8 of START_DESIGN.md)
Done after Kaptain agreed steps 1-6 (Stop 2), with the library lines of step 7 in hand. Each part is written down in
`factions/designs/<faction>.txt` before the next one starts, and no card is written before parts 1-3 are done.

## 1. Cards per way to play
- Each of the three ways to play gets about a third of the 100 cards. A card that serves two ways counts for both.
- Each way alone fills a deck of 30 to 40 cards (summary/12), so it can be one of the premades.
- Write for each way: how many cards, how many of them units and spells, and which cells and rows its units fill.

## 2. Costs
- Before any card, write how many cards the faction has at each cost, 1 to 6 and more, from the real factions closest
  to it (`ask.py all curve`, START_DESIGN-3 section 3).
- Each way to play gets its own opening (cost 1-4), middle (4-6) and finish (6+), as step 6 says.

## 3. Keywords and spells
- The keyword counts of START_DESIGN-2 ("How many cards carry a keyword"): the main signature keyword on 10-15 cards,
  the second on 5-8, each shared keyword on 2-5.
- Spells are 20-50% of the cards, with about the same share at every cost from 1 to 5 (START_DESIGN-2).
- Every other card is a unit with text only, or a plain unit where the faction needs bodies.
- Write the table: cost by cost, how many units with each keyword, units with text only, and spells.

## 4. Filling the slots
- Each slot of the table is filled from a library line of step 7 or from Claude's own idea, marked `src`.
- Each card follows the template of step 8, the rules of START_DESIGN-2 and step 9 ("Not the same card again").
- Every card names the decision a player makes with it; a card with no decision is cut.

## 5. Testing by playing
- Each way to play gets short game positions, written as scenarios in `src/scenarios/`: one where the way should win
  the position, and one where the enemy's answer should beat it.
- A script plays each position and checks that the result is the one written. The script is made with the first
  faction's cards.
- A position that ends the wrong way means a card or a number is wrong: fix the card, never the position.

## 6. Then the checks
Step 10 of START_DESIGN.md: the rule checks, the design gate until it prints PASS, and the faction check.
