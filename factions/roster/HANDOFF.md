# The roster: where we are
Read this, then `factions/START_DESIGN-1-roster.md` (the steps, their rules and the stops), then only the step you are
on. Clone with the library (`git sparse-checkout disable`); `gunzip -kf links.sqlite.gz` in `library/cards_db`.
One chat does one step; at its end, mark the step done here and say what it left for the next.

## The whole process, in short
1. The library: every card of 10 real card games written as concepts (what it does), plus the links between cards (a
   card that kills with a card that gains when units die).
2. The roster: 12 factions designed together (`START_DESIGN-1-roster.md`).
   - Steps 1-4: fix the library's concepts; pick the 131 usable ones; score every real deck (which concepts it is
     built on); count how often real cards link every two concepts. Step 5 is a map page only.
   - Step 6, by script (`work/kernel_factions.py`): each real faction's signature concepts, the 6 most linked as its
     kernel; the 12 strongest and most different factions; every other concept placed in the factions it fits best;
     its decks, deck style, list, what of it acts on enemy units; names and people from the world Veyl.
   - Step 7, by script (`work/combo_rate.py`): every two factions' combo rated, and each faction's 5 partners. Step 8: each faction's game plan, then the keywords of all
     factions as one pool. Step 9, Stop 1: the seven answers written from each faction's concepts, plan and keywords;
     Kaptain agrees the 12.
3. Per faction, one chat each (`START_DESIGN.md`): steps 1-6 (name, answers, concepts, how it differs, synergies, 3
   ways to play) -> Stop 2, Kaptain agrees -> the cards from the library card by card, the design gate (PASS), the
   faction check, a review -> Stop 3, Kaptain gets it.
4. Pilot: the first two partner factions play each other -> Stop 4, Kaptain decides whether the rest is built.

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
| 8. Game plan, then keywords | plans and 40 keywords done (24 signatures of one faction, 16 of several; 64 places where a faction carries one a little), check OK; Spends the dead's keywords researched and 48 cards made, Kaptain to judge; other factions' keywords not yet researched | `work/synergies.tsv`, `work/synergy_cards.tsv`, `plans.tsv`, `keywords.tsv`, `keyword_research.md`, `keyword_cards.md` |
| 9. Stop 1 | to do | |

## Work for the next chat: run the whole of step 8 again, then step 9
Kaptain wants step 8 run again from the start for all 12 factions, with the research and card rules now in
`START_DESIGN-1-roster.md` step 8. Spends the dead is the model: its 4 keywords have rules from research and 48 cards
(`keyword_research.md`, `keyword_cards.md`, `work/keyword_cards_make.py` runs the card checks); Kaptain's last verdict
was "otherwise you do great", after 3 fixes now in the rules. Order:
1. 8.2: research and write the rule of every other keyword (36 left) the way `keyword_research.md` does for Spends the
   dead; rules go in `work/keywords_make.py`. 8.3 and 8.4: run `keywords_make.py` and `keyword_check.py`.
2. 8.5: for each other faction, 12+ cards per keyword, cost 1 to 6, under the card checks; Kaptain judges one faction
   at a time. Rule failures found are fixed in the docs first.
3. Then step 9.
Kaptain's card rules (all written in step 8.5, checked by the script): no card feeds on what its own keyword just made
(a card that works with other cards is fine); nothing at a death or round end has a choice; no marking of units (the
board is small, no new unit signs); no added-up stats on many units (a count of units is fine); effects scale with the
card, never a flat 1; every shape works; every card has a point.
Left open by Kaptain, do not act without his word:
- Burst (damage equal to defence before the killing hit) is not measured on the data.
- Revenant (put from the discard pile at +1 cost) is still in the pool; it is the same kind of "bringing back" as Rise,
  which he refused as a keyword.
- `factions/4-kaptains-ideas.txt`, `7-ideas-kept-for-later.txt`, `8-rejected-and-cut.txt` (old ideas; he does not want
  them as inspiration): delete them or not. Only START_DESIGN-2 cites them.
- 3 Spends the dead cards need a rule the game lacks: Ferry Mother (change lane), Overflow Weir (supply above 12 goes
  to carry-over), Carrier Heron (move supply between lanes).
Open:
- Step 7 counts only links between concepts the two factions do not share; a shared concept is one way two factions
  combine and is not in the rating.
- How many cards each placed concept gets is decided in each faction's chat.
- Each keyword's budget value is set when the faction's cards are made (summary/09).

## What the next steps find in the files
- Runeterra's spell mana rule is written (`read/runeterra/game_rules.jsonl`) but not built into `cards.sqlite`.
- `work/concept_list.py`: `concept_list.Library` scores a set of concepts in under a second.
- `work/make_faction.py` makes one faction from concepts Kaptain gives, the way step 6 does.
- `work/keywords_make.py` holds the keyword pool: change a keyword there, run it (sources and carriers come from
  `work/synergies.tsv` and `work/synergy_cards.tsv`), then `work/keyword_check.py`. `work/synergy_cards.py` takes 2 minutes.
- The faction check and `tools/roster_table_check.py` are written when step 9 and Stop 3 need them.

## The numbers (library/cards_db)
- After a change to records, `vocab.tsv` or `flat.py`: `python3 check_all.py <any game>` (about 14 minutes; with no
  game it reloads nothing), then `PYTHONHASHSEED=0 python3 links.py` (about 6); tell Kaptain and wait for his OK.
- A link counts for two concepts only through what of each card made it (Ghost Rider brings a card back, Vibro-Shock
  Gauntlets give it +2 Power: revive with +2 Power, never revive with supply). Cases: `cases/roster.tsv`.
- Two concepts you expect to work together show 0 links: check that one pair by script before trusting it.
- Card pairs that look wrong are library errors: they are read, fixed in the library with test cases, and never
  filtered out by a rule.

## Kaptain's standing decisions
Only what Kaptain decided goes here; Claude's own rules go elsewhere.

What a faction is
- A faction is one idea, never fruit salad, and not made of 2 archetypes. Its kernel is what it DOES, never a trigger
  or a condition ("when another unit dies"): a faction that thrives on spells, one that kills brutally, one that waits,
  one that can't be broken, one that ruins you in many ways.
- Concepts count by outcome, not by mechanism. Both card links and decks count: a faction that protects has few card
  links, but it protects.
- No "2+ games" rule for a kernel: few games have moving units, and Three Bases is a moving game.
- A concept several factions want is never lost: it goes to the faction it fits best.
- Two factions share at most 3 tenths of their concepts; every faction keeps a blind spot.
- Real factions inspire and are never copied. Only general ideas; anything specific to one game (planeswalkers) is off.
  The roster is lax about a real faction's shape.
- Triggers and conditions are how cards work, not what a faction is. Hatching from an egg is not a summon. First
  strike is not in the game.
- The play styles of drawing, creating, copying and searching cards, spells, repeats, stealing, silencing and
  disrupting the enemy's plans stay in the roster.
- The factions' peoples come from one new world, never a real one; a hidden real-world model is fine. The faction page
  is one plain sheet per faction; numbers go to a separate page.

The roster and its steps
- 12 factions; each has 5 partners. A partner needs real library links between the two factions' concepts.
- Everything comes from the real data by script, with nothing to approve on the way; Claude does the bulk of the work
  and Kaptain checks the result.
- Every game counts the same in every number, games with no factions (Marvel Snap) too.
- Step 3 keeps only each real deck's scores, never groups of decks.
- Industry words: a **synergy** is a link real cards show between two concepts ("my units die -> my other units
  grow"); a **mechanic** is a keyword, a word on many cards that stands for one rule (Magic's Exploit).
- Combos (step 7) come before the game plan and keywords (step 8). The theme is picked right after the concepts. A
  finished faction is checked against its concepts.
- A keyword is a signature of the factions whose synergy it grows from (many cards); any other faction may carry it on a
  few cards where it fits; none is barred by rule. Shared keywords make factions combo. Every faction has at least 2
  signature keywords that are no other faction's signature. All
  keywords are made new. The roster is general; step 8 turns each faction's concepts into this game's own things.

The game
- The game's own things: dots and front cells, rows (front/middle/back), columns, 3 lanes, the 3x3 camp, shapes and
  size, supply per lane, carry-over, round start and round end, one action per turn, moving and turning, reach (melee,
  Ranged), strikes and fixed damage, the hand and the discard pile, Immobile.
- Not in the game: player health, answers on the enemy's turn, supply that grows by itself, unit types, who acts first
  (random in round 1, then alternating), placing at round end. Interactions with the player (heal, Block, strength on
  the player) stay out of the roster; they stay in the library as player_<concept>.
- A lane never holds more than 12 supply (summary/05).
- Interaction between lanes must be related to the faction's core: moving to another lane, moving or using supply from
  another lane, "if you control another lane"; never an enemy summoned in another lane.
- The back row is really behind the front; how a faction removes there must fit the faction. Removal can be many
  things: steal, swap, exchange with my unit, move my own unit there so it kills it, recall it, silence it, a bomb that
  explodes next turn so the back-row unit has to use supply to move.
- Leaders: 5 per faction, the only cards with a golden border, spread over the costs and the ways to play; their special
  part works by whether I hold the lane's base, helps take and keep a lane, never wins harder in a won lane; nine kinds,
  mixed in each faction (START_DESIGN-2, "What a faction has").

Cards
- Nothing that happens at a death or at round end has a choice: nobody acts then.
- A card never marks a unit; the board is small and units get no new signs.
- An effect on many units does not use added-up stats (combined defence of dead allies); a count of units is fine.

Plans, answers and pages
- A faction is built from a game plan played out cell by cell and its keywords. The keywords are the backbone, not all
  100 cards: 3 ways to play are built around them. One idea is never the whole faction. A keyword that fits the theme but
  grows from no synergy of the factions that carry it is never made.
- Each faction answers seven questions, one line each (START_DESIGN-1, "The seven answers").
- Stop 1 pages are juicy and easy to read: one line per answer; one line per partner faction saying HOW the combo
  plays.
- Combos are judged once, on this board (step 7): STRONG / OK / WEAK / NONE / AGAINST; partners = STRONG or OK;
  `combos.tsv` has a test column, and what does not work in play is removed.
- Reading cards for one faction's chat: at most 100, logged in `factions/read-cards.tsv`, never read twice. The roster
  reads at most 500 cards in all, by a low-cost model, only where a card's rows can't answer.
- The check script fails on words that break the game's rules ("move first", "strikes first", "placed at round end").
- Keep chats short, scripts first.
