# How often each moment happens in play: the two sets
Made by `node factions/roster/work/moment_counts.js report` from the two files in this folder. For the chat that makes the
keywords (step 8.3): a keyword is made only at a moment that happens often in these games, or that the faction's own
cards make happen often. Each set's file has the same counts per round (r1 to r8+).

## plain
- set: plain — plain units of every cost and shape, played by the Benchmark
- decks: plain small, plain middle, plain big, plain mixed
- games: 100 (10 deck pairs x 10; 0 stopped by an error and left out), Benchmark depth 2, 253 s
- ends: 100 won, 0 both lose, 0 no winner, 0 stopped at round 30 or 4000 actions; rounds per game 8.4; actions per game 62.9, choices inside cards per game 0.0
- games reaching round 1 to 7, then rounds played from 8 on: 100 100 97 96 93 82 66 203

## fifteen
- set: fifteen — the 15 test factions, their 2 best decks of the deck search, played by the network Tabula rasa 65
- decks: Tagma random 3, Tagma — Shield Line, Ashfang Horde — Warhorns, Ashfang Horde random 3, Exanimati — The Returned, Exanimati random 1, Siegeworks — Walls and Sappers, Siegeworks — Big Guns, Arcanists — Spark College, Arcanists — Golems and Wards, Wanderers random 2, Wanderers — Caravans and Exiles, Echoes — Chroniclers, Echoes — Mirror Host, Monoliths — Waking Spirits, Monoliths — The Stone Line, Horologers random 4, Horologers — The Gear Train, Sunfeeders — The Cutting Rain, Sunfeeders random 2, Impi — Horns and Loins, Impi — The Wave, Hospice Knights random 1, Hospice Knights random 4, Star Priests — Fire from the Ziggurat, Star Priests random 2, Rootkin — The Old Grove, Rootkin random 3, The Long Guns — The Grand Battery, The Long Guns random 3
- games: 930 (465 deck pairs x 2; 0 stopped by an error and left out), played by the network tabula_rasa_65.json, 468 s
- ends: 893 won, 0 both lose, 37 no winner, 37 stopped at round 30 or 4000 actions; rounds per game 8.8; actions per game 70.6, choices inside cards per game 0.2
- games reaching round 1 to 7, then rounds played from 8 on: 930 914 878 814 727 608 493 2807

## Each moment, per game (both players together)

| moment | plain | fifteen |
|---|---|---|
| 2 or more units die in one action | 0 | 0.21 |
| 2 or more units die in one action (at round end and the next round start) | 0 | 0.06 |
| 3 or more units die in one action | 0 | 0.03 |
| 3 or more units die in one action (at round end and the next round start) | 0 | 0.01 |
| a base changes owner | 13.03 | 13.18 |
| a base changes owner (at round end and the next round start) | 0 | 0.48 |
| a card is drawn by a card, mine | 0 | 1.35 |
| a card is drawn by a card, mine (at round end and the next round start) | 0 | 0.18 |
| a card is drawn by a card, the enemy's | 0 | 0.24 |
| a card is drawn by a card, the enemy's (at round end and the next round start) | 0 | 0.05 |
| a card is made and put in hand, mine | 0 | 1.95 |
| a card is made and put in hand, mine (at round end and the next round start) | 0 | 0.17 |
| a card is made and put in hand, the enemy's | 0 | 0.15 |
| a card is made and put in hand, the enemy's (at round end and the next round start) | 0 | 0.09 |
| a card leaves the discard pile, mine | 0 | 0.21 |
| a card leaves the discard pile, the enemy's | 0 | 0.01 |
| a card leaves the hand without being played (discarded), mine | 0 | 0.01 |
| a card leaves the hand without being played (discarded), mine (at round end and the next round start) | 0 | 0.02 |
| a card leaves the hand without being played (discarded), the enemy's | 0 | 0.06 |
| a card leaves the hand without being played (discarded), the enemy's (at round end and the next round start) | 0 | 0.04 |
| a choice inside a card (pick, place, done) | 0 | 0.22 |
| a lane gains supply from a card, mine | 0 | 0.17 |
| a lane gains supply from a card, the enemy's | 0 | 0.17 |
| a player passes | 25.70 | 24.75 |
| a round ends | 7.37 | 7.83 |
| a spell is cast | 0 | 5.12 |
| a unit attacks | 13.70 | 13.67 |
| a unit changes lane, mine | 0 | 0.82 |
| a unit changes lane, the enemy's | 0 | 0.27 |
| a unit dies, mine | 0 | 0.20 |
| a unit dies, mine (at round end and the next round start) | 0 | 0.25 |
| a unit dies, the enemy's | 9.31 | 8.64 |
| a unit dies, the enemy's (at round end and the next round start) | 0 | 0.51 |
| a unit gains defence, mine | 0 | 3.08 |
| a unit gains defence, mine (at round end and the next round start) | 0 | 1.28 |
| a unit gains defence, the enemy's | 0 | 0.91 |
| a unit gains defence, the enemy's (at round end and the next round start) | 0 | 1.13 |
| a unit gains strength, mine | 0 | 4.87 |
| a unit gains strength, mine (at round end and the next round start) | 0 | 1.25 |
| a unit gains strength, the enemy's | 0 | 0.97 |
| a unit gains strength, the enemy's (at round end and the next round start) | 0 | 1.25 |
| a unit is healed or gets lost defence back, mine | 0 | 0.52 |
| a unit is healed or gets lost defence back, mine (at round end and the next round start) | 0 | 0.69 |
| a unit is healed or gets lost defence back, the enemy's | 0 | 0.06 |
| a unit is healed or gets lost defence back, the enemy's (at round end and the next round start) | 0 | 0.71 |
| a unit is hit and survives, mine | 0 | 0.36 |
| a unit is hit and survives, mine (at round end and the next round start) | 0 | 0.42 |
| a unit is hit and survives, the enemy's | 4.39 | 7.84 |
| a unit is hit and survives, the enemy's (at round end and the next round start) | 0 | 0.64 |
| a unit is moved by a card or an effect, mine | 0 | 0.03 |
| a unit is moved by a card or an effect, mine (at round end and the next round start) | 0 | 0.00 |
| a unit is moved by a card or an effect, the enemy's | 0 | 0.35 |
| a unit is moved by a card or an effect, the enemy's (at round end and the next round start) | 0 | 0.00 |
| a unit is placed from hand | 19.34 | 20.11 |
| a unit is put into play by a card, mine | 0 | 2.67 |
| a unit is put into play by a card, mine (at round end and the next round start) | 0 | 0.59 |
| a unit is put into play by a card, the enemy's | 0 | 0.57 |
| a unit is put into play by a card, the enemy's (at round end and the next round start) | 0 | 0.71 |
| a unit leaves the board another way (banished, changed, tokens), mine | 0 | 0.11 |
| a unit leaves the board another way (banished, changed, tokens), mine (at round end and the next round start) | 0 | 0.31 |
| a unit leaves the board another way (banished, changed, tokens), the enemy's | 0 | 2.47 |
| a unit leaves the board another way (banished, changed, tokens), the enemy's (at round end and the next round start) | 0 | 0.35 |
| a unit loses defence (not damage), mine | 0 | 0.25 |
| a unit loses defence (not damage), mine (at round end and the next round start) | 0 | 0.51 |
| a unit loses defence (not damage), the enemy's | 0 | 0.44 |
| a unit loses defence (not damage), the enemy's (at round end and the next round start) | 0 | 0.29 |
| a unit loses strength, mine | 0 | 0.42 |
| a unit loses strength, mine (at round end and the next round start) | 0 | 1.26 |
| a unit loses strength, the enemy's | 0 | 0.59 |
| a unit loses strength, the enemy's (at round end and the next round start) | 0 | 0.71 |
| a unit moves (its own move action) | 4.13 | 6.97 |
| a unit returns to hand, mine | 0 | 0.03 |
| a unit returns to hand, mine (at round end and the next round start) | 0 | 0.02 |
| a unit returns to hand, the enemy's | 0 | 0.15 |
| a unit returns to hand, the enemy's (at round end and the next round start) | 0 | 0.04 |
| a unit throws another unit | 0 | 0.01 |
| actions in which a unit dies | 9.31 | 9.29 |
| units that die in one action, when any die | 9.31 | 9.60 |

## The board at round end, rounds 1 to 8+

| state | plain | fifteen |
|---|---|---|
| units on the board, each player | 1.7 / 2.1 / 2.7 / 3.3 / 4.0 / 4.5 / 5.0 / 6.1 | 2.1 / 2.8 / 3.8 / 4.6 / 5.2 / 5.7 / 6.1 / 9.0 |
| front cells filled, each player (of 9; a cancelled dot counts) | 2.3 / 2.6 / 3.3 / 3.9 / 4.3 / 4.5 / 4.9 / 4.9 | 1.6 / 2.1 / 2.8 / 3.4 / 3.8 / 4.1 / 4.2 / 5.1 |
| lanes with a unit, each player (of 3) | 1.5 / 1.5 / 1.7 / 1.9 / 2.0 / 2.1 / 2.3 / 2.3 | 1.7 / 1.7 / 1.9 / 2.1 / 2.2 / 2.3 / 2.3 / 2.5 |
| supply a lane gave at round start, each lane | 0.0 / 1.3 / 1.7 / 2.4 / 3.4 / 4.4 / 5.3 / 7.2 | 0.0 / 1.3 / 1.9 / 2.8 / 3.6 / 4.3 / 4.7 / 6.8 |
| supply left unspent at round end, each player | 0.0 / 1.4 / 2.1 / 2.8 / 3.5 / 5.0 / 5.3 / 8.9 | 0.0 / 2.0 / 2.5 / 4.0 / 5.6 / 6.9 / 8.4 / 13.4 |
| cards in hand at round end, each player | 4.3 / 4.6 / 4.7 / 4.6 / 4.4 / 4.1 / 3.8 / 2.9 | 4.1 / 4.2 / 3.9 / 3.6 / 3.2 / 2.9 / 2.6 / 2.7 |
| cards left in the deck, each player | 31.3 / 30.3 / 29.2 / 28.3 / 27.3 / 26.3 / 25.2 / 21.4 | 26.6 / 25.5 / 24.3 / 23.1 / 22.0 / 20.9 / 19.8 / 11.9 |
| bases held at round end (of 3, both players) | 0.5 / 0.8 / 1.2 / 1.7 / 1.8 / 2.0 / 1.9 / 2.2 | 0.4 / 0.7 / 1.1 / 1.3 / 1.5 / 1.6 / 1.7 / 1.6 |
