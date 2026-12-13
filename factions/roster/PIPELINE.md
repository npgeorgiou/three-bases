# The roster's commands
One line per step: the command, how long it takes, what it makes. The rules of each step are in
`factions/steps-1-9-making-all-12-factions.md` only. Commands run from `library/cards_db/` unless they start with `factions/` or
`tools/`. Before anything: `gunzip -kf links.sqlite.gz`. A step is run again when what it reads changes.

| step | command | time | makes |
|---|---|---|---|
| 1. The library | after a change to records, `vocab.tsv` or `flat.py` (cases in `cases/mechanics.tsv`): `python3 check_all.py <any game>`, then `PYTHONHASHSEED=0 python3 links.py`; Kaptain's OK first | 14 + 6 minutes | `cards.sqlite`, `links.sqlite`, `links.sqlite.gz` |
| 2. The usable concepts | `python3 ../../factions/roster/work/concept_catch.py` | a second | `work/concepts.tsv`, `work/concepts.md` |
| 3. The real decks' scores | `python3 ../../factions/roster/work/deck_scores.py` | a few seconds | `work/deck_scores.json` |
| 4. The links between concepts | `python3 roster_links.py links --concepts` (cases in `cases/roster.tsv`) | a minute | `roster/concept_links.tsv` |
| 5. The map (after step 6) | `python3 ../../factions/roster/work/roster_map.py` | 20 seconds | `factions/roster-map.html` |
| 6. The factions | `python3 factions/roster/work/kernel_factions.py` | 2 minutes | `work/kernel_factions.md`, `work/kernel_factions.tsv`, `work/lists/` |
| 6.5 The old ideas: full factions and parts | `python3 factions/roster/work/old_ideas.py` | 5 seconds | `work/old_ideas.md`, `work/old_ideas.tsv` |
| 6, one faction | `python3 factions/roster/work/make_faction.py "<concept>" ... [--name ..] [--alone]` | a minute | `work/made/<name>.md` |
| 7. Combos and partners | `python3 factions/roster/work/combo_rate.py` | a second | `combos.tsv` |
| 8. Answers, game plan, keywords | `node factions/roster/work/moment_counts.js <plain|three|five|seven> [games per pair] [depth]`, then `... report` (the baseline: four sets of games apart, each on its own version of the game; about 75 minutes, two sets at a time, at depth 2), Claude writes the answers in `answers.tsv`, then the plans in `plans.tsv` from the baseline (`python3 tools/roster_table_check.py` checks both, the plans' numbers against the baseline); `python3 factions/roster/work/synergies.py` (each faction's synergies), `python3 factions/roster/work/synergy_cards.py` (their real card pairs), `python3 factions/roster/work/real_links.py <letter>` (the synergies real cards really link), `python3 factions/roster/work/keyword_pick.py [letter]` (each faction's 3 keyword synergies); 8.3: Claude writes the keywords with their value lines in `work/keywords_make.py` (run it: writes `keywords.tsv`), `python3 factions/roster/work/keyword_check.py 8.3` checks them (cost against benefit by `work/value.py`), `factions/roster/kwtest.html` (made by `node factions/roster/work/kwtest_page.js`, opened by Kaptain: every core of his computer) or `node factions/roster/work/kwtest.js keyword <name> --price` (about 45 seconds a try here) plays real games and sets the price, every try in `work/keyword_prices.tsv` (`kwtest.js samples` tests the tool itself; `kwtest.js hands --draws N` shows cards in hand by round); 8.4: Claude fills `work/keywords_assign.py` (who carries what, strength or defence), runs `keywords_make.py`, then `keyword_check.py` with no argument; 8.6: a fresh agent writes one faction's cards with their value lines in `work/keyword_cards/<letter>.py`, `python3 factions/roster/work/keyword_cards_make.py <letter>` makes the page and checks them, `node factions/roster/work/kwtest.js card <letter> [name]` plays real games with each card (about 15 seconds each) | a second, 2 minutes, a second each | `answers.tsv`, `plans.tsv`, `work/moments/`, `work/synergies.tsv`, `work/synergy_cards.tsv`, `keywords.tsv`, `keyword_cards-<letter>.md` |
| 9. Kaptain agrees the 12 factions | Claude writes one page per faction; the page script is written at step 9 | | `agree-<letter>.md` |

Checks that are not a step: `python3 factions/roster/work/deck_gap.py` (concepts real decks play with a faction's
concepts that real cards do not link, and where they landed); `python3 apart.py` (concepts real factions keep apart).
