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
| 6. The 12 factions | waits for Kaptain: the script stops (Growers gone, below) | `work/kernel_factions.md`, `.tsv`, `work/lists/`, `work/old_ideas.py` |
| 7. Combos and partners | to do again after 6 | `combos.tsv` |
| 8. Seven answers, game plan, keywords | to do again from 8.1; the baseline played and the price test of 8.3 built stay | `answers.tsv`, `plans.tsv`, `work/moments/report.md`, `tools/roster_table_check.py`, `work/kwtest_core.js`, `work/kwtest_page.js`, `work/kwtest_cards.json` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work: finish step 6, then step 7
1. Step 6, still open:
   - terrain is out (Kaptain), so Faeria's Green (Growers) keeps 5 signatures and is no faction (6.4); the script then
     picks Duelyst's Vetruvian Imperium, and stops because Monoliths is placed by hand in Growers. Kaptain keeps Growers
     with 5, or takes Vetruvian Imperium and names Monoliths' faction;
   - Collision's damage is the strength of the unit that pushed; a push by a spell has no such unit: Kaptain decides;
   - Ascendants' people get no reason for a part they don't take; run the script and read its warnings;
   - 6.8: the factions whose decks have no style that stands out.
2. Step 7 (`combos.tsv`), then 8.1 and 8.2 (`answers.tsv`, `plans.tsv` remade, checked by `tools/roster_table_check.py`).
3. 8.3 to 8.6 as `../steps-7-9-partners-and-keywords.md` says: the 36 keywords from nothing, with each faction's old
   mechanisms proposed beside the script's; run `node factions/roster/work/kwtest.js samples` once first (must print
   "all PASS"); a new rule a keyword needs gets its effect in `work/kwtest_core.js` before it is priced.

## Open, for Kaptain to decide
- Cards drawn each round: 2 now. With 1, plain decks hold about 4 cards at round end from round 3 on, instead of 6 to 8 (`kwtest.js hands --draws 1`), so a drawn card counts more.
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
