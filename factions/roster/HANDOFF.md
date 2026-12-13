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
| 8. Seven answers, game plan, keywords | 8.1-8.2 done: the seven answers and the game plans, checked; the baseline played (four sets of games) | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `work/moments/report.md`, `tools/roster_table_check.py` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work: step 8, from 8.3, from scratch
1. 8.3: make the 36 keywords again from nothing, by `../steps-1-9-making-all-12-factions.md` 8.3, with a value line each
   (`work/value.py`) and effects for real games (`fx`), checked by `work/keyword_check.py 8.3`, then priced by real
   games (`node factions/roster/work/kwtest.js keyword <name> --price`, about a minute each). Run
   `node factions/roster/work/kwtest.js samples` once first (about a minute): it must print "all PASS". The first try is in git (commit 6944675:
   `factions/roster/keywords.tsv`, `factions/roster/work/keywords_make.py`); its mistakes are all in
   `../mistakes-to-avoid.md` and the checks, so its rules are not copied.
2. 8.4: who carries them, in `work/keywords_assign.py`; then `work/keyword_check.py`.
3. 8.5: a separate agent reads them.
4. 8.6: a fresh agent makes the cards of one faction with exactly 3 signature keywords, each played in real games
   (`kwtest.js card <letter> <name>`); Kaptain judges.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
