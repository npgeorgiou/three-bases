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
     kernel; the 12 strongest and most different factions; 10 concepts added to each; its decks, deck style, list,
     partners, what of it acts on enemy units; names and people from the world Veyl.
   - Step 7: every two partners' combo rated on this board. Step 8: each faction's game plan, then the keywords of all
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
| 7. Combos on this board | done: all 66 pairs rated, 3 factions short | `combos.tsv` |
| 8. Game plan, then keywords | to do | |
| 9. Stop 1 | to do | |

## Work for the next chat: step 6 partners of three factions, then step 8
Step 7 rated all 66 pairs of factions (`combos.tsv`; rule in `work/combo_rate.py`). The partner pairs are marked `partner`.
A rating is the real card links of the library plus Claude's reasoning about the board; no game was played. Only concepts with a card count out of 100 (kernel and signatures) are counted, not the 10 added concepts. The test column is filled by playtests.
Three factions have only 4 partners rated STRONG or OK. Their weak partner pair, and what the other pairs offer:
- The faction that toughens and roots its units: its weak partner is the one that grows and changes shape. Two other pairs are good: with the one that strikes at once (OK) and with the one that puts cards into play for free (STRONG).
- The faction that draws, discards and poisons: its weak partner is the one that burns from afar. Three other pairs are OK: with the one that meets you head on, the one that bleeds to win, the one that strikes at once.
- The faction that shifts its stance: its weak partner is the one that grows and changes shape. It has only 4 good pairs among all 11 other factions, so it needs a change to its concepts.
Also WEAK: the pairs of the one that spends the dead with the one that devours, the one that devours with the one that bleeds to win, and the one that devours with the one that grows and changes shape.
Step 6's partner rule counts links, not combos; the partners of these three are chosen again from the rated pairs.
Then step 8 (game plan, then keywords).
The gaps step 6 left:
- 4 added concepts link with only 0 or 1 of their faction's 6 kernel concepts.
- No faction is about milling the enemy's deck; cancelling the enemy's plays and raising the enemy's costs are only
  added concepts.
- Partner strength counts links, so a faction with a long concept list has more partners; whether it should be a share
  of the possible links is not decided.
- How many cards each added concept gets is decided in each faction's chat.

## What the next steps find in the files
- Runeterra's spell mana rule is written (`read/runeterra/game_rules.jsonl`) but not built into `cards.sqlite`.
- `work/concept_list.py`: `concept_list.Library` scores a set of concepts in under a second.
- `work/make_faction.py` makes one faction from concepts Kaptain gives, the way step 6 does.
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
- Kaptain's list holds deck archetypes (what a deck tries to do) as a reference only. Combo, Control-Combo and Extra
  Turns are off it (other archetypes make their own combos); Cycling is part of Wheels; Discard / 8-Rack stays on it.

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
- The factions' keywords are shared, which is what makes factions combo; every faction has at least 1 of its own. All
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
