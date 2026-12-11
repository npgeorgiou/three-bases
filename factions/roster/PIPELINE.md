# The roster pipeline: the commands of each step and what each makes
Commands run from `library/cards_db/` unless they start with `factions/` or `tools/`. The rules of each step are in
`factions/START_DESIGN-1-roster.md`; this file says how each result is made. Before anything: `gunzip -kf links.sqlite.gz`.
After a change to records, `vocab.tsv` or `flat.py`: `python3 check_all.py <any game>` (about 14 minutes; with no game it
reloads nothing), then `PYTHONHASHSEED=0 python3 links.py` (about 6; after `network.py` alone, links.py only); tell Kaptain and
wait for his OK; it writes links.sqlite.gz too). A step is made again when what it uses changes.

## Step 1. The library
- Library errors are fixed in `flat.py` derive with cases in `cases/mechanics.tsv`; then `check_all.py <any game>` and
  `links.py` as above.

## Step 2. The usable concepts
- `python3 ../../factions/roster/work/concept_catch.py` (a second) -> `work/concepts.tsv`: every concept with 5+
  real cards, its card count (`card_count`), its games, its kind (usable, helper, out) and reason; a parent in
  `library/concept_tree.txt` keeps only the cards none of its children carry. Kinds and reasons:
  `work/concept_verdicts.tsv` (a concept not in it is usable); player_<concept> and a parent left with under 5 cards
  are out. `work/concepts.md`: the same by kind in plain words, for Kaptain.

## Step 3. The real decks' scores
- `python3 ../../factions/roster/work/deck_scores.py` (from `library/cards_db`, a few seconds) -> `work/deck_scores.json`:
  every real deck's cards per concept, the concepts it is built on (score 1.96+) and its design markers; every real
  faction's cards and cards per concept; every game's cards and cards per concept. Read by step 6, `make_faction.py` and the map.

## Step 4. The links between concepts
- `python3 roster_links.py links --concepts` (about a minute; every game, those with no factions too) ->
  `roster/concept_links.tsv` (`concept_tags.pair_links`): per pair of concepts of `work/concepts.tsv` that real cards
  link: `cards`, `games` (in how many games real cards link them), `level` (the linked pairs: 1 = 1,
  10 = 2, 100+ = 3), worked out per game and averaged (`cards`: games where chance gives 5+ linked pairs, 20+ in all); `rare`, `makes`, the top three link texts. A link counts for a concept
  only when the effect that made it, on that card's side, gives the concept (the links' `a_ab`/`b_ab`), for chance
  too. A concept a card has only from a "when..." or "if..." part counts for a link only when the other card makes
  that happen (a card that kills my unit with my "when a unit dies"; a card that only adds health does not set off
  "when damaged"). Checked by `cases/roster.tsv`. `python3 apart.py` gives
  the pairs real factions keep apart.

## Step 5. The map
- `python3 ../../factions/roster/work/roster_map.py` (from `library/cards_db`, about 20 seconds; after step 6) ->
  `factions/roster-map.html` (page template `work/roster_map_template.html`): the 2-card closeness, its groups and
  their colours, the factions with their deck style.

## Step 6. The factions, from the real factions
- Rules: `START_DESIGN-1-roster.md` step 6. `python3 factions/roster/work/kernel_factions.py` (about 2 minutes) reads
  `work/deck_scores.json` (per real faction its cards and cards per concept, per deck its concepts),
  `library/cards_db/roster/concept_links.tsv`, `library/concept_tree.txt` and `work/concepts.tsv` ->
  `work/kernel_factions.md` (one sheet per faction), `work/kernel_factions.tsv` (the numbers) and `work/lists/`.
  The names, what each faction does and their people are in the script (`NAMED`), keyed by real faction.
- `factions/roster/work/concept_list.py` (its `Library`, used by `kernel_factions.py`) makes each faction's list,
  `work/lists/<letter>.tsv`: every concept with 5+ cards except what the faction is about (signatures and
  the added concepts), its score ((real + 1) / (chance + 1) links with them per game, averaged over the games where both
  appear), its `level` and its games, sorted by score. Its `Library` scores any set of concepts in about a second.
- `python3 factions/roster/work/make_faction.py "<concept>" ["<concept>" ...] [--name ..] [--alone]` (about a minute)
  -> `work/made/<name>.md`: one faction from the kernel given, made the same way, beside the roster unless `--alone`.

## Step 7. Combos on this board
- `python3 factions/roster/work/combo_numbers.py` (a second) -> `work/combo_numbers.tsv`: for every two factions the strong card links between what each is about, with each side's cards out of 100.
- `python3 factions/roster/work/combo_rate.py` -> `combos.tsv` (pair, STRONG/OK/WEAK/NONE/AGAINST, the numbers, how it plays, a test column
  playtests fill). The rule is in its header; each pair's text is Claude's. Every faction needs 5 partners rated STRONG or OK.

## Step 8. Game plan, then keywords
- Claude -> `factions/roster/plans.tsv` (faction, its game plan turn by turn on the board).
- Claude -> `factions/roster/keywords.tsv` (keyword, its rule, the synergy it grows from, its source card pairs, the
  factions that carry it and how much, own or shared, NEW RULE). A script checks the keyword rules of step 8.

## Step 9. Stop 1
- Claude -> `factions/roster/answers.tsv`, the seven answers written from each faction's concepts, game plan and
  keywords. `python3 tools/roster_table_check.py` (each answer against the faction's concepts), and a script written at step 9 that writes `STOP1.md` and
  `STOP1-1..5.md` from `work/kernel_factions.tsv`, the plans and the keywords.
