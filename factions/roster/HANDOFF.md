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
| 6. The factions, from the real factions | done: 12 factions | `work/kernel_factions.md`, `.tsv`, `work/lists/` |
| 7. Combos and partners | done: all 66 pairs rated; each faction picked 5 partners, all STRONG or OK | `combos.tsv` |
| 8. Seven answers, game plan, keywords | 8.1-8.2 done: the seven answers and the game plans, checked; the baseline played (four sets of games). 8.3 drafted: 36 keywords pass `keyword_check.py 8.3`; real games priced 34 (Studied and Ward can't be played by plain decks): 14 pass, 20 fail | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `work/moments/report.md`, `tools/roster_table_check.py`, `work/keyword_prices.txt` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work: step 8, from 8.3
1. 8.3: 25 of 36 keywords pass the price test (`work/keyword_prices.txt`). Still failing: Searing (too strong at 1.5,
   too weak at 2), Last Word, Recall, Studied (drawing is worth little while hands are full), Swallow, Rampage, Overflow
   (kill keywords), Stride (units move 1.6 times a game), Butcher, Toughen, Tend (not yet tested in the third run).
   Each is fixed or remade, then priced again.
2. 8.4: who carries them, in `work/keywords_assign.py`; then `work/keyword_check.py`.
3. 8.5: a separate agent reads them.
4. 8.6: a fresh agent makes the cards of one faction with exactly 3 signature keywords, each played in real games
   (`kwtest.js card <letter> <name>`); Kaptain judges.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
