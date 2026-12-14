# The keyword table of other card games
Read when: step 8.3 (making the keywords), and any design chat that looks for a keyword idea.
Every keyword of 11 card games, one line each: the game, its name, what it does there, and the idea it gives this board.
A keyword of this game starts from one of these lines (or a real card pair, one of Kaptain's ideas or an old mechanism),
taken and changed to fit, and names the line it started from (`steps-7-9-partners-and-keywords.md`, 8.3).

## How to read a line
- "What it does" is the other game's rule in plain words.
- "The idea it gives this board" is Claude's: the nearest thing on this board, in this game's words. It is a starting
  point, not a keyword: the rules of 8.3 and `mistakes-to-avoid.md` still decide whether it is made.
- "Already this game's ..." means the moment or rule exists here (Place, Death, "when I kill", Ranged).
- "None: ..." says why nothing fits: a rule this game lacks (blocks, instant speed, hitting the player, tribes,
  random, abilities you press, effects at round or turn start).
- NEW RULE marks an idea the game has no rule for yet.

## The parts (one file per game, in `keyword-index/`)
| file | game | keywords | source |
|---|---|---|---|
| `runeterra.md` | Legends of Runeterra | 106 | the library, and the Runeterra wiki's keyword page (negative keywords too) |
| `faeria.md` | Faeria | 26 | the library, and Faeria's keyword rulings page |
| `magic.md` | Magic: The Gathering | 180 | Wikipedia's list of Magic keywords |
| `gwent.md` | Gwent | 85 | the library |
| `inscryption.md` | Inscryption | 108 | the library |
| `monster-train.md` | Monster Train | 70 | the library |
| `slay-the-spire.md` | Slay the Spire | 48 | the library |
| `duelyst.md` | Duelyst | 44 | the library |
| `into-the-breach.md` | Into the Breach | 27 | the library |
| `marvel-snap.md` | Marvel Snap | 17 | the library |
| `stormbound.md` | Stormbound | 15 | the library |

Find a kind of idea across all games: `grep -h "<words>" factions/keyword-index/*.md` (for example "goes back to hand",
"facing me", "discard pile", "carry-over").
