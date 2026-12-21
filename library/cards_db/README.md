# Card database (what cards do, as linked rows)

Start here: START_DATABASE.md (import a game or change the database) or factions/how-factions-are-made.md (designs and questions: which files to read).

Games: the 8 games of START_DATABASE.md. One database holds all games, and every question can run
across them (`ask.py all ...`).

Each card is described as abilities: an event (when), conditions (if) and effects (do). Every field is a value from
`vocab.tsv`, a number, or a link to another card, keyword or type. No free text. Values are generic (no game's own words);
equal mechanics of different games share one concept of the concept tree (Stun and Freeze: disable). The reader records in
`read/<game>/` are the source; `cards.sqlite` is rebuilt from them, for every game, by `run.py <game>`.

## Files
| File | What it is |
|---|---|
| `run.py` | The whole build of a game in one command, in the safe order (START_DATABASE.md step 2.1); it loads every game |
| `check_all.py <game>` / `--no-load` | After a change: one reload (or none after a network.py change), then every game's cases and link audit (HANDOFF box) |
| `ask.py` | Questions answered with card names, per game or across games (`ask.py all ...`; QUERIES.md shows examples) |
| `START_DATABASE.md` | The start file for changing the database: Part 1 rules, checks, state, open work; Part 2 import steps, data rules, token economy, fixing errors; Part 3 the line check |
| `LINE_RULES.md`, `LINKS_PLAN.md` | The rules for lines (L1-L24); how network.py makes lines and the planned line table |
| `BRIEF.md`, `READER_PROMPT.md`, `SYNTAX.md` | What card readers follow: record shapes, reading rules, approved examples; the reader job; rows as printed |
| `vocab.tsv` | Every allowed value per field: meaning, concept-tree concept, and the events it causes (`causes`) |
| `names.tsv` | Names readers took for a keyword or card that are something else (keyword, card, type, name family, or dropped), per game, with reasons |
| `source.py`, `supplement/`, `supplement_<game>.py` | Cards come from the library plus `supplement/<game>.jsonl` (cards and keywords the library lacks, from the game's own data) and `<game>_kaptain.jsonl` (definitions Kaptain gave); id blocks per game in source.py |
| `build_input.py` | Reader input batches (`--add` for cards new to the source); keyword-only cards get empty records |
| `check.py`, `normalize.py` | Records against shapes and values; one canonical form for equal meanings (rules N1-N9) |
| `load.py`, `flat.py`, `refs.py` | Build `cards.sqlite`; the query layer (keywords expanded, concepts, flat_ref) |
| `proven_asks.py` | Pairs and chains of cards proven in real decks, asked through `ask.py`: `ideas`, `pairs`, `threes`, `around`, `same_decks`, `cards`, `proven` |
| `deck_analysis.py` | A deck explained in plain words from the rows: plan, level-ups, control, support, card flow, key cards, weak spots (`ask.py <game> analyze`) |
| `network_page.py`, `decks.tsv`, `network.html` | Decks from the web (with source; and cases/decks.tsv) drawn as networks in one page that opens offline, by game; a right click copies a card's or a line's terse text |
| `deck_lines.py <game\|all> [deck]` | The same networks as terse text (what the right click copies): how decks are read |
| `links_audit.py <game>`, `deck_audit.py <game>`, `audit_pieces.py` | The line check's two prints (each reason of a game; every deck: cards with no or few partners, the special cards), cut into pieces for agents |
| `causes.py <reader or verdict files>`, `checks/` | The line check after an import (START_DATABASE.md Part 3): job texts for line readers and verifiers; causes.py adds each cause's current lines, network.py lines, cases and rows and sorts the causes for the fixer |
| `pair.py <game> "A" "B" ...` | Why one line exists: the network.py line of each reason |
| `dump_lines.py` | Every line of every deck of every game, before/after a change (`--diff`, `--find`) |
| `audit_text.py`, `audit_text_explained.tsv` | Words in a card's text its rows do not show ("or the enemy Nexus", "spells and Skills", "everywhere" ...), run by run.py; flags read and found right are listed with the reason |
| `audit_links.py` | Links that cannot exist (needs nothing makes, keywords without concept or record, missing level-up forms, misread names); run by run.py |
| `network.py`, `links.py` | A deck, a faction or a whole game as a network of cards: central cards, chains, groups, loose cards (`ask.py <game> network`); every line of a game into links.sqlite |
| `mechanics.py` | Questions about mechanics (concepts) and decks, links inside each game added up over games |
| `connections.py` | How one card sets off another, every reason ranked, most direct first |
| `pattern_check.py`, `patterns/` | Word check: `patterns.tsv` (wording rules, each judged once), `verdicts.tsv` (flags decided once), `<game>_flags.tsv` (open flags) |
| `reread.py` | Re-read chosen cards under the current brief; merge replaces the old readings (kept in `replaced/`, re-read output in `fixes/`) |
| `cases/` | Case tests (mechanics, decks and combos from players' guides, regions), `run.py`, REPORT.md |
| `rows.py` | A card's text and rows with names (`ask.py <game> card <name>`) |
| `status.py`, `compare.py`, `examples.py`, `QUERIES.md` | Reading progress from the files (printed); first vs second reading; example questions with answers |
| `exclude.tsv`, `excluded/` | Entries left out on purpose and their old records |
| `input/`, `read/`, `second/` | Reader input; reader output (the source) with proposals; the independent second reading of a 10% sample |
| `LINKS_PLAN.md`, `QUESTION_BANK.md` | The plan for every card connection as a table, built to answer design questions; the questions it must answer |

## Tables in cards.sqlite
card, type, card_type, card_keyword, game_rule (an entry whose rows every card of a category has by the game's rules: read/<game>/game_rules.jsonl; flat_ref origin game), card_link (levels into, generates), ability (given_by_effect for abilities an effect
gives), event, cond, effect, param, target, filter (op in on several rows of one attr = one of them), amount, amount_item,
name_part, keyword_trigger, unsure, vocab, causes; the query layer flat_when, flat_if, flat_do, flat_concept, flat_ref.
Searches use the query layer, never keyword names.

## Which cards care about something
Anything a card can work with is a happening: an `event` value in vocab.tsv (dies, summoned, damaged, given_keyword,
stat_changed, drawn, ...). flat_ref has one row for every way a card works with one: makes it, waits for it (trigger),
tests or counts it (condition), or picks things it happened to (state: a state whose vocab `causes` names it, or a unit in
zone discard = died); seq names the effect row a makes or state row is read from (a link's side is that row, not the
whole ability). So one query finds them all, whatever the wording:
`select distinct card from flat_ref where happening='dies' and role!='makes' and side in ('mine','any','')`
(side '' = either side; add `and coalesce(pick,'')!='self'` for "other units"). Same as `ask.py all cares dies mine`.

## Questions across games
`ask.py all concept <concept>` and `compare <concept> ...` show how each game does a mechanic; `both <A> <B>` the cards
that combine two mechanics; `cares` / `makes` take a concept too (`cares disable`: units stunned or frozen). Mechanic
questions (mechanics.py): `together <concept>` (what a mechanic is built with), `feeds` / `fed <concept>` (mechanics that set
it off or that it sets off), `chains <concept>` (families of three), `<game> deck <card or concept>` (cards of one game, in
its faction, that feed each other), `<game> analyze "<card>, <card>, ..."` (a deck: its mechanics, which cards feed which,
what it needs that nothing in it makes, the game's deck rules). A link between two cards is only made inside one game: each game is its own world; the
answers add up, by concept, what every game shows. Keywords meet through their concept (vocab keyword rows), states
through theirs (stunned, frozen: disable), events through theirs (round_start, turn_start: turn_start), stats through
their role (concepts attack_gain, defence_gain: Power, Health, or a strength that is both).
