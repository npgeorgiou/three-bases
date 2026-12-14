# The roster: where it stands
Read when: first in every roster chat, whole; then the files `factions/how-factions-are-made.md` names for the step. Clone with the
library and run `gunzip -kf links.sqlite.gz` in `library/cards_db`. At the end of each step, its line
below is updated, and this whole file is read again and every line that is false goes.

## The steps
| step | state | what it made |
|---|---|---|
| 1. Fix the library's concepts | done | `cards.sqlite`, `links.sqlite` |
| 2. The usable concepts | done: 131 usable, 44 helper, 33 out | `work/concepts.tsv`, `.md` |
| 3. The real decks' scores | done: 3027 decks of 10 games | `work/deck_scores.json` |
| 4. The links between concepts | done: 10660 concept pairs | `library/cards_db/roster/concept_links.tsv` |
| 5. The map | done (a page only; made after step 6) | `factions/roster-map.html` |
| 6. The 12 factions | agreed by Kaptain (8 from the old ideas, 4 real factions kept by hand); 6.8 open, below | `work/kernel_factions.md`, `.tsv`, `work/lists/`, `work/old_ideas.py` |
| 7. Combos and partners | done: 5 partners each, Claude's verdict at Kaptain's word | `combos.tsv` |
| 8. Seven answers, game plan, keywords | 8.1 and 8.2 done; 8.3 to make again under the rules below | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `work/keywords_make.py`, `work/keyword_prices.tsv`, `work/moments/report.md`, `tools/roster_table_check.py` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work
1. The game plays Kaptain's start (5 supply, 5 cards, 1 draw every round, round 1 included, after the redraws), with
   the 15 old factions as test factions (2 premade decks each) for the AI; every keyword on their units has its line in
   `js/ai/keyword-worth.js`, so the lab tunes a value for each. `work/moment_counts.js` gives the old versions the same
   start. Claude's own checks of the Benchmark on 2 cores (400 games each at depth 1: keyword values from the card
   budget, the worth of a card in hand doubled, the worth of carry-over halved) all came out even, so its values stay
   as they are. Next, Kaptain in the AI lab page: he trains the learning AI against the Benchmark until it beats it,
   tunes the Benchmark against that AI, trains the AI again against the better Benchmark, and makes good decks per
   faction in the Decks tab; then gives Claude the AI. Then Claude plays the four sets of `work/moments/` (plain, three,
   five, seven) again with Kaptain's AI through `work/moment_counts.js` and remakes their report.
2. `../keyword-index.md`: the keyword table of other card games, one line per keyword (game, name, what it does, the
   idea it gives this board). Kaptain's sources: https://wiki.leagueoflegends.com/en-us/LoR:Keywords (negative
   keywords too), https://www.faeria.com/the-hub/guide/443-keyword-rulings, Magic's keywords, and other card games.
   Kaptain: keywords must be varied, not "+stat" growth on every faction.
3. 8.3 again: 36 keywords by `../steps-7-9-partners-and-keywords.md` (no change of round or of control, at most one
   giving stats per faction), given to Kaptain to agree before any test game; then priced by real games.
4. 6.8, still open: Menders and Ascendants have no deck style that stands out; it blocks nothing.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
