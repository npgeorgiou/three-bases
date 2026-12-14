THE ROSTER'S FILES (factions/steps-1-6-making-the-factions.md and steps-7-9-partners-and-keywords.md have the steps; HANDOFF.md says which step is next; factions/how-factions-are-made.md has the whole process)
HANDOFF.md      where the roster stands, the next work, and what is open for Kaptain
PIPELINE.md     the command of every step, its time and what it makes (the rules are in factions/steps-1-9-words-and-rules.md)
work/           concept_catch.py and concept_verdicts.tsv (step 2: the kinds, with reasons);
                deck_scores.py (step 3: the real decks' scores);
                make_faction.py (one faction from concepts Kaptain gives, the way step 6 makes them; made/: its outputs);
                roster_map.py and roster_map_template.html (step 5: the map page);
                kernel_factions.py (step 6: the 12 factions, their concepts placed one by one), old_ideas.py (step 6: the old ideas' mechanisms, cores and parts, read by kernel_factions.py), concept_list.py (step 6: each faction's list);
                deck_gap.py (what decks play with a faction's concepts that real cards do not link, and where those concepts landed);
                combo_numbers.py (step 7: the links between two factions' concepts, read by combo_rate.py), combo_rate.py (step 7: every pair rated and each faction's 5 partners -> ../combos.tsv);
                synergies.py (step 8: each faction's synergies, the strong links between two of its concepts seen in 2+ games -> synergies.tsv);
                moment_counts.js (step 8.3: how often each game moment happens in play, two sets apart -> moments/<set>.tsv, moments/report.md; moments/deck_search.txt: the AI lab's deck search export the fifteen set takes its decks from; moments/tabula_rasa_65.json: the network that plays it),
                synergy_cards.py (step 8: the real card pairs of each synergy -> synergy_cards.tsv), real_links.py (step 8.3: the synergies real cards really link), keyword_pick.py (step 8.3: each faction's keyword synergies, by score), keywords_make.py (step 8.3: the keyword pool -> ../keywords.tsv), keywords_assign.py (step 8.4: who carries each keyword, strength or defence), value.py (steps 8.3 and 8.6: cost against benefit, in supply, the quick first check), kwtest.js and kwtest_samples.json (steps 8.3 and 8.6: real games that test a keyword or a card, effects written as data; samples: the tool's own test), keyword_check.py (steps 8.3 to 8.5: the checks of ../keywords.tsv),
                kwtest.js (steps 8.3 and 8.6: real games that price a keyword or test a card, on two cores here),
                kwtest_core.js (those games, shared with the page), kwtest_page.js (writes ../kwtest.html, the same games
                on every core of Kaptain's computer), kwtest_cards.json (the cards that set keywords off: old factions'
                cards copied as data, and Claude's), keyword_prices.tsv (every try: keyword, price, win rate, how often
                it went off), kwtest_cache.json (results kept until what was tested changes; not in git);
                keyword_cards_make.py and keyword_cards/<letter>.py (step 8.6: each faction's cards for its keywords -> keyword_cards.tsv and ../keyword_cards-<letter>.md, with the checks)
Made by the steps: work/concepts.tsv and work/concepts.md (2), work/deck_scores.json (3), library/cards_db/roster/concept_links.tsv (4),
factions/roster-map.html (5),
work/kernel_factions.md, work/kernel_factions.tsv and work/lists/ (6), combos.tsv (7), answers.tsv, plans.tsv, keywords.tsv and keywords-to-agree.md (8.3: the 36 keywords on one page for Kaptain), keyword_cards-<letter>.md (8.6), agree-<letter>.md (9).
Tools for later steps: work/concept_list.py (concept_list.Library scores a set of concepts in under a second);
work/make_faction.py (one faction from concepts Kaptain gives, the way step 6 does); work/keywords_make.py holds the
keyword pool (change a keyword there, run it, then work/keyword_check.py; work/synergy_cards.py takes 2 minutes).
Runeterra's spell mana rule is written in library/cards_db/read/runeterra/game_rules.jsonl but not built into cards.sqlite.
tools/roster_table_check.py checks answers.tsv and plans.tsv (steps 8.1-8.2). The faction check is written when step 19 needs it.
