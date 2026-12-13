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
| 8. Seven answers, game plan, keywords | 8.1-8.2 done: the seven answers and the game plans, checked; the baseline played (four sets of games); the price test of 8.3 built | `answers.tsv`, `plans.tsv`, `work/moments/report.md`, `tools/roster_table_check.py`, `work/kwtest_core.js`, `work/kwtest_page.js`, `work/kwtest_cards.json` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work: step 8, from 8.3, from scratch
1. 8.3: make the 36 keywords again from nothing, by `../steps-1-9-making-all-12-factions.md` 8.3, in
   `work/keywords_make.py` (each with its test deck in `TEST`, its value line and its effects), checked by
   `work/keyword_check.py 8.3`. Run `node factions/roster/work/kwtest.js samples` once first (about a minute): it must
   print "all PASS". Make `factions/roster/kwtest.html` (`node factions/roster/work/kwtest_page.js`) and give it to
   Kaptain as a download: he prices the keywords on his computer and sends back the downloaded keyword_prices.tsv; a
   few tries can also run here (`kwtest.js keyword <name> --price`, about 45 seconds a try). Compare the results with the
   first two tries, which are in git (commit ee85058: `work/keyword_prices.txt`, 14 of 34 then 25 of 36 passed); their
   lessons are in `../mistakes-to-avoid.md` and step 8.3, so their rules are not read.
2. 8.4: who carries them, in `work/keywords_assign.py`; then `work/keyword_check.py`.
3. 8.5: a separate agent reads them.
4. 8.6: a fresh agent makes the cards of one faction with exactly 3 signature keywords, each played in real games
   (`kwtest.js card <letter> <name>`); Kaptain judges.

## Open, for Kaptain to decide
- Which old ideas Kaptain kept (`factions/13-old-ideas-*.txt`) go to which faction, and how steps 6-19 keep them.
- Cards drawn each round: 2 now. With 1, plain decks hold about 4 cards at round end from round 3 on, instead of 6 to 8 (`kwtest.js hands --draws 1`), so a drawn card counts more.
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
