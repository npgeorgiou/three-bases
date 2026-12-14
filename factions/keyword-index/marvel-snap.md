# Keywords of other games: Marvel Snap
Part of `factions/keyword-index.md` (how to read it is there). Source: the library (`library/cards_db/input/marvel_snap/keywords.jsonl`).

| game | keyword | what it does | the idea it gives this board (Claude's) |
|---|---|---|---|
| Marvel Snap | On Reveal | Acts once when the card is turned face up on the board, also when a card or location puts it there. | Already this game's Place moment (it fires each time a unit enters the grid). |
| Marvel Snap | Ongoing | A lasting effect while the card is on the board. | Already this game's "always" rules on units. |
| Marvel Snap | Activate | From the next turn, its player picks a turn to use its ability once. | None: units have no abilities you press. |
| Marvel Snap | End of Turn | Acts at the end of every turn while on the board. | None as a keyword: it would act at a change of round. |
| Marvel Snap | Start of Turn | Acts at the start of every turn while on the board. | None: nothing happens at round start. |
| Marvel Snap | Game Start | Acts when the game begins, from deck or hand. | None: one card's own rule. |
| Marvel Snap | Objective | A goal with a counter; a reward once it is met. | None: a counter over the game. |
| Marvel Snap | Moveable | Its player can move the card. | Already true for every unit here. |
| Marvel Snap | Empowered | True when its power has been raised for good. | A bonus while my strength is above my card's printed strength. |
| Marvel Snap | Quickdraw | A stronger effect if played the turn it was drawn. | A Place bonus if I was drawn this round. |
| Marvel Snap | Horde | The first Horde card makes a 0-power Horde card; every Horde card adds power to it. | When I'm placed, a 0\|1 with no keywords is put in a free cell of my lane, or, if one is already there, it gains +1 stat. |
| Marvel Snap | Merge | A card merges into another: their power is added, its place is freed, no ability again. | A unit placed onto an ally: the ally gains my strength and defence, and the cell stays free. NEW RULE. |
| Marvel Snap | Afflict | Gives an enemy card minus power. | A lasting -1 stat on the enemy facing me. |
| Marvel Snap | Destroy | Removes a card from the board. | A spell's text: kill. |
| Marvel Snap | Discard | Removes a card from your hand. | Already this game's discard. |
| Marvel Snap | Move | A card on the board goes to another location. | A unit goes to another lane (this game's "between lanes"). |
| Marvel Snap | When Discarded | Acts when the card is discarded from hand. | When I'm discarded from your hand, an effect happens (a reason to build a discard deck). |
