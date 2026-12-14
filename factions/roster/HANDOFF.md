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
| 8. Seven answers, game plan, keywords | 8.1 to 8.3 done: 36 keywords, 3 a faction, each priced by real games (checks PASS); 8.4 to 8.6 to do | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `work/keywords_make.py`, `work/keyword_prices.tsv`, `work/moments/report.md`, `tools/roster_table_check.py` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work: step 8.4
1. Step 6, still open:
   - 6.8: Menders and Ascendants have no deck style that stands out; it blocks nothing.
2. 8.4 to 8.6 as `../steps-7-9-partners-and-keywords.md` says: which other factions carry each keyword
   (`work/keywords_assign.py`), strength or defence for each "+1 stat", then the checks and a fresh agent's reading,
   then the example cards of one faction.

## Open, for Kaptain to decide
- Cards drawn each round: 2 now. With 1, plain decks hold about 4 cards at round end from round 3 on, instead of 6 to 8 (`kwtest.js hands --draws 1`), so a drawn card counts more.
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
