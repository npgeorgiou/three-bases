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
1. 8.3: Kaptain decides what a failed price means. 16 keywords pass only at budget 0 (worth less than one stat point
   in real games): Bulwark, Guard, Hungry, Last Word, Vanguard, Scorch, Again, Glutton, Swallow, Mend, Butcher, Stride,
   Toughen, Rampage, Counter, Tend, Overflow (Withdraw loses even at 0; Tithe and Searing pass at no step of 0.5). By
   the rule each is thrown out and made again. Studied (a card makes you draw) and Ward (my spell targets my unit) need
   a test deck with drawing cards and spells. All prices: `work/keyword_prices.txt`. Then the thrown-out keywords are
   made again in `work/keywords_make.py` and priced (`node factions/roster/work/kwtest.js keyword <name> --price`).
2. 8.4: who carries them, in `work/keywords_assign.py`; then `work/keyword_check.py`.
3. 8.5: a separate agent reads them.
4. 8.6: a fresh agent makes the cards of one faction with exactly 3 signature keywords, each played in real games
   (`kwtest.js card <letter> <name>`); Kaptain judges.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
