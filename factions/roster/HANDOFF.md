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
| 8. Seven answers, game plan, keywords | 8.1 and 8.2 done; 8.3 to make again: Kaptain threw out all 36 (not played out, spammable, not fitting), plan below | `answers.tsv`, `plans.tsv`, `keywords.tsv`, `work/keywords_make.py`, `work/moments/report.md`, `tools/roster_table_check.py` |
| 9. Kaptain agrees the 12 factions | to do | |

## Next work
1. 8.3 again, all 36 in one pass, fast (Kaptain: about 2-3 hours). Delete the 36 in `work/keywords_make.py` and
   `keywords-to-agree.md` first; read none of them. For each faction, 3 keywords:
   - each from a line of `../keyword-index.md` or `../keyword-index-always.md`, or one of Kaptain's ideas, and it must
     fit the faction's "does" sentence; the faction's own kernel concepts make its trigger happen often (a keyword
     whose trigger only the faction's added concepts make, like "when I go back to hand" for Arcanists, is out);
   - new effects are wanted, never held back by the test tool: an effect the tool lacks gets its menu entry and hook
     in `work/kwtest_core.js` (tested with `kwtest.js samples`); the tool has when = placed, attacks, moves, hit,
     struck, kills, dies, ally_dies, ally_placed, healed, returned, spell_target, cast, drawn and do = stat, damage,
     heal, push, back, refresh, reattack, eat, token, copy, copy_behind, supply, carry, draw, discard, free;
   - "how often" in its value line only from `work/moments/report.md` counts (`work/value.py` TIMES), never Claude's guess;
   - played out by hand before the rule, as 8.3 says (early, late, the enemy's best answer, a 2x2 unit, three copies
     over three rounds, on the costs its faction gives it). Thrown out at once if it breaks. Kaptain's failed cases: a drawn
     card 1 cheaper (three on board make spells free), +2 stat per move (a cost-1 unit gains +2 per supply), a copy
     of an enemy card on every Place (a free card each play), a reward for dying in a faction that refuses to die,
     an extra attack on kill in a faction of many small bodies, swapping allies in a faction that pushes enemies.
2. Then each keyword's test deck as 8.3 says (`TEST` in `work/keywords_make.py`: the deck that makes it go off as its
   faction plays it, on the costs its faction gives it), and one test page with all 36 (`node
   factions/roster/work/kwtest_page.js`, given to Kaptain as a download): the deck with the keyword against the same
   deck without it, 40-60%. Failures are remade, never only priced down. Kaptain gets only those that pass, with win rates.
3. 6.8, still open: Menders and Ascendants have no deck style that stands out; it blocks nothing.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
