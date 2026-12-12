# The roster: where it stands
The whole process: `factions/PROCESS.md`. Read this, then `factions/START_DESIGN-1-roster.md` (the roster's steps) and
`START_DESIGN-1-roster-rules.md` (its words and rules). Clone with the library
(`git sparse-checkout disable`); `gunzip -kf links.sqlite.gz` in `library/cards_db`. One chat does one step; at its
end, the step's line below is updated, and this whole file is read again and every line that is false goes.

## The steps
| step | state | what it made |
|---|---|---|
| 1. Fix the library's concepts | done | `cards.sqlite`, `links.sqlite` |
| 2. The usable concepts | done: 131 usable, 44 helper, 33 out | `work/concepts.tsv`, `.md` |
| 3. The real decks' scores | done: 3027 decks of 10 games | `work/deck_scores.json` |
| 4. The links between concepts | done: 10100 linked concept pairs | `library/cards_db/roster/concept_links.tsv` |
| 5. The map | done (a page only; made after step 6) | `factions/roster-map.html` |
| 6. The factions, from the real factions | done: 12 factions | `work/kernel_factions.md`, `.tsv`, `work/lists/` |
| 7. Combos and partners | done: all 66 pairs rated, 5 partners per faction, all STRONG or OK | `combos.tsv` |
| 8. Game plan, then keywords | plans checked; 40 keywords chosen (names, synergies, factions) and researched; their rules to write, then 8.5 once | `work/synergies.tsv`, `work/synergy_cards.tsv`, `plans.tsv`, `keywords.tsv`, `keyword_research.md` (parts -2, -3) |
| 9. Kaptain agrees the 12 factions | to do | |

## Work for the next chat: step 8's keyword rules and test cards, then step 9
Read first: `factions/START_DESIGN-1-roster.md` step 8, `START_DESIGN-1-roster-rules.md`, `START_DESIGN-2-rules.md`,
`START_DESIGN-3-checks.md`, `START_DESIGN-4-asking.md`, `factions/4-kaptains-ideas.txt`.
1. 8.2: the rules of all 40 keywords, written from the findings in `keyword_research.md` and its parts -2, -3, in
   `work/keywords_make.py` (rule, how factions feed it, NEW RULE notes, the "not for" list). Plain numbers. Then
   `keywords_make.py` and `keyword_check.py`.
2. 8.5, once, on one faction: its cards in `work/keyword_cards/<letter>.py`, `keyword_cards_make.py <letter>`; Kaptain judges.
3. Step 9: each faction's seven answers and its page; Kaptain agrees the 12 factions.

## Open, for Kaptain to decide
- `factions/7-ideas-kept-for-later.txt` and `factions/8-rejected-and-cut.txt` (old ideas): kept or deleted.
