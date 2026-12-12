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
| 8. Game plan, then keywords | plans checked; keywords of B and D made (3 each) for Kaptain to judge the method | `work/synergies.tsv`, `work/synergy_cards.tsv`, `plans.tsv`, `keywords.tsv` |
| 9. Kaptain agrees the 12 factions | to do | |

## Work for the next chat: step 8's keywords, then step 9
1. 8.2: Kaptain judges the keywords of B and D in `keywords.tsv`; then the keywords of the other 10 factions, the same
   way (`work/real_links.py`, then `work/keywords_make.py`), then `keywords_make.py` and `keyword_check.py`.
2. 8.5, once, on one faction: its cards in `work/keyword_cards/<letter>.py`, `keyword_cards_make.py <letter>`; Kaptain judges.
3. Step 9: each faction's seven answers and its page; Kaptain agrees the 12 factions.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
