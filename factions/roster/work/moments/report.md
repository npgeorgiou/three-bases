# How often each moment happens in play: the four sets
Made by `node factions/roster/work/moment_counts.js report` from the four files in this folder. For the chat that makes the
keywords (step 8.3): a keyword is made only at a moment that happens often in these games, or that the faction's own
cards make happen often. Each set's file has the same counts per round (r1 to r8+).

## plain
- set: plain — plain units of every cost and shape, today's game
- decks: plain small, plain middle, plain big, plain mixed
- games: 100 (10 deck pairs x 10; 0 stopped by an error of that version and left out), Benchmark depth 2, 555 s
- ends: 100 won, 0 both lose, 0 no winner, 0 stopped at round 30 or 4000 actions; rounds per game 9.6; actions per game 80.6, choices inside cards per game 0.0
- games reaching round 1 to 7, then rounds played from 8 on: 100 100 99 94 92 85 68 318

## three
- set: three — Tagma, Ashfang Horde, Exanimati (game of 3 November)
- decks: Tagma — Shield Line, Tagma — Riders and Archers, Tagma — Guard and Envoys, Ashfang Horde — Warhorns, Ashfang Horde — Blood Rites, Ashfang Horde — Sacrifices, Exanimati — The Mist, Exanimati — The Returned, Exanimati — Plague and Withering
- games: 90 (45 deck pairs x 2; 0 stopped by an error of that version and left out), Benchmark depth 2, 872 s
- ends: 89 won, 0 both lose, 1 no winner, 1 stopped at round 30 or 4000 actions; rounds per game 7.8; actions per game 75.2, choices inside cards per game 2.8
- games reaching round 1 to 7, then rounds played from 8 on: 90 90 90 84 73 57 50 166

## five
- set: five — Siegeworks, Arcanists, Wanderers, Echoes, Monoliths (game of 4 November)
- decks: Siegeworks — Big Guns, Siegeworks — Walls and Sappers, Arcanists — Spark College, Arcanists — Golems and Wards, Wanderers — Riders of the Steppe, Wanderers — Caravans and Exiles, Echoes — Mirror Host, Echoes — Chroniclers, Monoliths — Waking Spirits, Monoliths — The Stone Line
- games: 108 (55 deck pairs x 2; 2 stopped by an error of that version and left out), Benchmark depth 2, 2655 s
- ends: 104 won, 0 both lose, 4 no winner, 4 stopped at round 30 or 4000 actions; rounds per game 9.9; actions per game 116.1, choices inside cards per game 0.0
- games reaching round 1 to 7, then rounds played from 8 on: 108 108 106 96 90 78 68 415

## seven
- set: seven — Horologers, Sunfeeders, Impi, Hospice Knights, Star Priests, Rootkin, The Long Guns (game of 4 November)
- decks: Horologers — The Gear Train, Horologers — The Scrap Yard, Sunfeeders — The Cutting Rain, Sunfeeders — The Temple Steps, Impi — The Wave, Impi — Horns and Loins, Hospice Knights — The Bastion, Hospice Knights — The Thorn Hedge, Star Priests — Fire from the Ziggurat, Star Priests — The Omen Guards, Rootkin — The Thicket, Rootkin — The Old Grove, The Long Guns — The Grand Battery, The Long Guns — Spot and Strike
- games: 105 (105 deck pairs x 1; 0 stopped by an error of that version and left out), Benchmark depth 2, 1986 s
- ends: 97 won, 1 both lose, 7 no winner, 7 stopped at round 30 or 4000 actions; rounds per game 9.5; actions per game 91.1, choices inside cards per game 0.0
- games reaching round 1 to 7, then rounds played from 8 on: 105 105 104 102 95 78 60 353

## Each moment, per game (both players together)

| moment | plain | three | five | seven |
|---|---|---|---|---|
| 2 or more units die in one action | 0 | 0.87 | 0.30 | 0.39 |
| 2 or more units die in one action (at round end and the next round start) | 0 | 0.32 | 0.18 | 0.29 |
| 3 or more units die in one action | 0 | 0.11 | 0.04 | 0.01 |
| 3 or more units die in one action (at round end and the next round start) | 0 | 0.11 | 0.04 | 0.03 |
| a base changes owner | 16.41 | 11.47 | 15.23 | 11.11 |
| a base changes owner (at round end and the next round start) | 0 | 0.34 | 0.78 | 0.55 |
| a card is drawn by a card, mine | 0 | 1.12 | 0.82 | 2.19 |
| a card is drawn by a card, mine (at round end and the next round start) | 0 | 0.21 | 0.48 | 0.02 |
| a card is drawn by a card, the enemy's | 0 | 0.51 | 0 | 0 |
| a card is drawn by a card, the enemy's (at round end and the next round start) | 0 | 0.07 | 0.20 | 0.03 |
| a card is made and put in hand, mine | 0 | 0.29 | 2.12 | 1.99 |
| a card is made and put in hand, mine (at round end and the next round start) | 0 | 0 | 0.31 | 0.42 |
| a card is made and put in hand, the enemy's | 0 | 0.01 | 0.33 | 0.19 |
| a card is made and put in hand, the enemy's (at round end and the next round start) | 0 | 0 | 0.19 | 0.18 |
| a card leaves the discard pile, mine | 0 | 0.21 | 0 | 0 |
| a card leaves the hand without being played (discarded), mine | 0 | 0.03 | 0 | 0 |
| a card leaves the hand without being played (discarded), mine (at round end and the next round start) | 0 | 0.13 | 0.15 | 0.03 |
| a card leaves the hand without being played (discarded), the enemy's | 0 | 0.01 | 0 | 0 |
| a card leaves the hand without being played (discarded), the enemy's (at round end and the next round start) | 0 | 0.09 | 0.19 | 0.04 |
| a choice inside a card (pick, place, done) | 0 | 2.77 | 0 | 0 |
| a lane gains supply from a card, mine | 0 | 0.74 | 1.15 | 0.32 |
| a lane gains supply from a card, the enemy's | 0 | 0.22 | 0.01 | 0 |
| a player passes | 30.52 | 28.52 | 38.65 | 35.60 |
| a round ends | 8.56 | 6.79 | 8.94 | 8.61 |
| a spell is cast | 0 | 4.88 | 10.71 | 9.41 |
| a unit attacks | 20.32 | 12.49 | 27.92 | 15.77 |
| a unit changes lane, mine | 0 | 0.04 | 2.90 | 0 |
| a unit changes lane, the enemy's | 0 | 0 | 0.67 | 0 |
| a unit changes side | 0 | 0.40 | 0 | 0 |
| a unit dies, mine | 0 | 2.04 | 0.10 | 0.38 |
| a unit dies, mine (at round end and the next round start) | 0 | 1.11 | 0.38 | 0.57 |
| a unit dies, the enemy's | 13.46 | 9.52 | 14.75 | 11.53 |
| a unit dies, the enemy's (at round end and the next round start) | 0 | 0.41 | 0.46 | 0.84 |
| a unit gains defence, mine | 0 | 3.27 | 7.22 | 5.88 |
| a unit gains defence, mine (at round end and the next round start) | 0 | 0 | 0.40 | 4.48 |
| a unit gains defence, the enemy's | 0 | 0.04 | 0.36 | 2.76 |
| a unit gains defence, the enemy's (at round end and the next round start) | 0 | 0 | 0.05 | 4.54 |
| a unit gains strength, mine | 0 | 3.28 | 6.44 | 9.94 |
| a unit gains strength, mine (at round end and the next round start) | 0 | 0.29 | 0.44 | 5.06 |
| a unit gains strength, the enemy's | 0 | 0.47 | 0.51 | 3.36 |
| a unit gains strength, the enemy's (at round end and the next round start) | 0 | 0.27 | 0.08 | 5.54 |
| a unit is healed or gets lost defence back, mine | 0 | 0.20 | 0.68 | 0.68 |
| a unit is healed or gets lost defence back, mine (at round end and the next round start) | 0 | 0.13 | 0.71 | 0.52 |
| a unit is healed or gets lost defence back, the enemy's | 0 | 0.16 | 0.19 | 0.05 |
| a unit is healed or gets lost defence back, the enemy's (at round end and the next round start) | 0 | 0.07 | 0.34 | 0.88 |
| a unit is hit and survives, mine | 0 | 1.28 | 0.25 | 0.20 |
| a unit is hit and survives, mine (at round end and the next round start) | 0 | 0.90 | 0.67 | 0.80 |
| a unit is hit and survives, the enemy's | 6.86 | 4.86 | 18.68 | 8.03 |
| a unit is hit and survives, the enemy's (at round end and the next round start) | 0 | 0.59 | 0.52 | 0.80 |
| a unit is moved by a card (a chosen move) | 0 | 0.30 | 0 | 0 |
| a unit is moved by a card or an effect, mine | 0 | 0.39 | 0.06 | 0.05 |
| a unit is moved by a card or an effect, the enemy's | 0 | 0.44 | 0.54 | 0.10 |
| a unit is placed from hand | 25.34 | 24.00 | 28.14 | 24.55 |
| a unit is put into play by a card, mine | 0 | 1.48 | 5.81 | 1.66 |
| a unit is put into play by a card, mine (at round end and the next round start) | 0 | 0.07 | 0.74 | 0.59 |
| a unit is put into play by a card, the enemy's | 0 | 1.03 | 0.38 | 0.39 |
| a unit is put into play by a card, the enemy's (at round end and the next round start) | 0 | 0.02 | 1.11 | 0.51 |
| a unit leaves the board another way (banished, changed, tokens), mine | 0 | 0.54 | 0.17 | 0.10 |
| a unit leaves the board another way (banished, changed, tokens), mine (at round end and the next round start) | 0 | 0.06 | 1.42 | 0.06 |
| a unit leaves the board another way (banished, changed, tokens), the enemy's | 0 | 1.57 | 3.36 | 1.63 |
| a unit leaves the board another way (banished, changed, tokens), the enemy's (at round end and the next round start) | 0 | 0.03 | 0.98 | 0.10 |
| a unit loses defence (not damage), mine | 0 | 0.27 | 1.01 | 0.71 |
| a unit loses defence (not damage), mine (at round end and the next round start) | 0 | 0.21 | 2.39 | 0.52 |
| a unit loses defence (not damage), the enemy's | 0 | 0.23 | 0.65 | 0.30 |
| a unit loses defence (not damage), the enemy's (at round end and the next round start) | 0 | 0.06 | 0.80 | 0.18 |
| a unit loses strength, mine | 0 | 0.39 | 1.21 | 0.56 |
| a unit loses strength, mine (at round end and the next round start) | 0 | 0.29 | 2.20 | 2.77 |
| a unit loses strength, the enemy's | 0 | 0.41 | 0.95 | 0.27 |
| a unit loses strength, the enemy's (at round end and the next round start) | 0 | 0.09 | 0.56 | 1.65 |
| a unit moves (its own move action) | 4.43 | 4.98 | 10.48 | 5.77 |
| a unit returns to hand, mine | 0 | 0.21 | 0 | 0 |
| a unit returns to hand, mine (at round end and the next round start) | 0 | 0.13 | 0.15 | 0.05 |
| a unit returns to hand, the enemy's | 0 | 0.52 | 0 | 0 |
| a unit returns to hand, the enemy's (at round end and the next round start) | 0 | 0.11 | 0.19 | 0.05 |
| a unit throws another unit | 0 | 0 | 0.22 | 0 |
| actions in which a unit dies | 13.46 | 11.63 | 15.14 | 12.61 |
| units that die in one action, when any die | 13.46 | 13.09 | 15.69 | 13.32 |

## The board at round end, rounds 1 to 8+

| state | plain | three | five | seven |
|---|---|---|---|---|
| units on the board, each player | 1.5 / 1.9 / 2.6 / 3.3 / 4.1 / 4.9 / 5.7 / 7.8 | 1.8 / 2.6 / 3.3 / 4.1 / 4.8 / 5.3 / 5.9 / 6.9 | 2.2 / 3.4 / 4.6 / 5.7 / 6.8 / 7.4 / 8.1 / 9.4 | 2.0 / 3.0 / 3.8 / 4.6 / 5.4 / 6.0 / 6.6 / 8.8 |
| front cells filled, each player (of 9; a cancelled dot counts) | 1.8 / 2.3 / 3.1 / 4.0 / 4.7 / 5.1 / 5.5 / 5.7 | 2.0 / 2.8 / 3.4 / 4.0 / 4.5 / 4.7 / 4.6 / 4.9 | 2.2 / 3.4 / 4.3 / 5.2 / 5.8 / 6.1 / 6.2 / 5.8 | 2.0 / 2.9 / 3.6 / 4.3 / 4.7 / 4.9 / 4.9 / 4.6 |
| lanes with a unit, each player (of 3) | 1.4 / 1.4 / 1.6 / 1.8 / 2.1 / 2.2 / 2.3 / 2.5 | 1.6 / 1.6 / 1.7 / 1.9 / 2.1 / 2.1 / 2.3 / 2.4 | 1.7 / 1.7 / 2.0 / 2.3 / 2.5 / 2.6 / 2.7 / 2.6 | 1.7 / 1.8 / 1.9 / 2.1 / 2.2 / 2.3 / 2.3 / 2.3 |
| supply a lane gave at round start, each lane | 0.0 / 1.0 / 1.4 / 2.0 / 3.0 / 4.2 / 5.6 / 8.6 | 0.0 / 1.2 / 1.6 / 2.2 / 3.0 / 3.8 / 4.4 / 5.9 | 0.0 / 1.3 / 2.1 / 3.0 / 4.1 / 5.2 / 5.9 / 7.6 | 0.0 / 1.2 / 1.7 / 2.4 / 3.2 / 4.1 / 4.7 / 6.6 |
| supply left unspent at round end, each player | 0.0 / 1.2 / 1.9 / 2.5 / 3.5 / 4.7 / 6.1 / 7.8 | 0.1 / 1.2 / 1.9 / 2.5 / 3.4 / 4.1 / 4.9 / 9.1 | 0.0 / 0.9 / 2.2 / 3.3 / 4.5 / 6.3 / 6.8 / 13.6 | 0.0 / 1.1 / 1.8 / 2.9 / 4.1 / 5.4 / 6.7 / 14.9 |
| cards in hand at round end, each player | 3.5 / 4.9 / 6.0 / 6.9 / 7.5 / 7.6 / 7.6 / 6.5 | 3.1 / 3.8 / 4.4 / 4.7 / 4.6 / 4.3 / 3.9 / 3.6 | 3.0 / 3.4 / 3.6 / 3.4 / 2.9 / 2.5 / 2.2 / 1.9 | 2.9 / 3.5 / 3.8 / 3.8 / 3.8 / 3.3 / 3.0 / 4.4 |
| cards left in the deck, each player | 32.3 / 30.3 / 28.3 / 26.2 / 24.3 / 22.7 / 21.0 / 12.0 | 27.3 / 25.3 / 23.2 / 21.2 / 19.2 / 17.1 / 15.1 / 8.1 | 28.8 / 26.8 / 24.7 / 22.7 / 20.6 / 18.5 / 16.4 / 7.0 | 32.0 / 30.0 / 28.0 / 26.0 / 23.8 / 21.8 / 19.8 / 11.8 |
| bases held at round end (of 3, both players) | 0.4 / 0.8 / 1.4 / 1.7 / 1.9 / 2.0 / 1.8 / 1.9 | 0.4 / 1.1 / 1.3 / 1.7 / 1.8 / 1.7 / 1.8 / 1.9 | 0.3 / 0.9 / 1.2 / 1.3 / 1.4 / 1.2 / 1.2 / 1.3 | 0.2 / 0.9 / 1.3 / 1.6 / 1.7 / 1.8 / 1.7 / 1.4 |
