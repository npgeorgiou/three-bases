# The roster: where it stands
Read when: first in every roster chat, whole; then the files `factions/how-factions-are-made.md` names for the step. Clone with the
library and run `gunzip -kf links.sqlite.gz` in `library/cards_db`. One chat does one step; at its end, the step's line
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
| 8. Seven answers, game plan, keywords | to do | |
| 9. Kaptain agrees the 12 factions | to do | |

## Work for the next chat: step 8, from 8.1
1. 8.1: the seven answers of every faction in `answers.tsv`; `tools/roster_table_check.py` written and run.
2. 8.2: every faction's game plan in `plans.tsv`, grown from its answers, with its jobs.
3. 8.3: `work/real_links.py` and `work/keyword_pick.py` for every faction; Claude chooses each faction's 3 keywords
   as 8.3 says, plays each out, and writes its rule in `work/keywords_make.py`.
4. 8.4-8.5: which factions carry each keyword (`keywords_make.py`); `keyword_check.py` given the check that every
   keyword does a job of its plan, then run; the separate agent's reading.
5. 8.6, once, on one faction: its cards; Kaptain judges. Then step 9.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
