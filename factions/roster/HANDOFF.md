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
| 8. Seven answers, game plan, keywords | 8.1 and 8.2 done; 8.3: the 36 keywords made and checked (keyword_check 8.3 OK), waiting for Kaptain to agree | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `keywords-to-agree.md`, `work/keywords_make.py`, `work/moments/report.md`, `tools/roster_table_check.py` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work
1. Kaptain reads `keywords-to-agree.md` and agrees or changes the 36 keywords. A change is made in
   `work/keywords_make.py`, then `keywords_make.py` and `keyword_check.py 8.3` run again.
2. Then each keyword is priced by real games (8.3, the end): its deck in `TEST` of `keywords_make.py`, then
   `kwtest.js keyword <name> --price`. Most keywords need new effects in `work/kwtest_core.js` first (their `fx` names
   them: copy_spell, cheaper, card, armor_beside, taunt, toll, step_back, swap_move, pull_strike, copy_enemy_hand,
   place_enemy_back, burden, enemy_supply, place_cheaper, freeze, hand_drawn, ally_dies_row, banish, hand_cheaper,
   struck_survives, enemy_placed_facing, discarded, excess, beside_target, dealt, taken), each tested with
   `kwtest.js samples`.
3. 6.8, still open: Menders and Ascendants have no deck style that stands out; it blocks nothing.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
