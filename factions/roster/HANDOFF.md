# The roster: where we are
Read this, then `factions/START_DESIGN-1-roster.md` (the steps, their rules and the stops), then only the step you are
on. Clone with the library (`git sparse-checkout disable`); `gunzip -kf links.sqlite.gz` in `library/cards_db`.
One chat does one step; at its end, mark the step done here and say what it left for the next.

## The whole process, in short
1. The library (done): every card of 10 real card games written as concepts (what it does), plus the links between
   cards (a card that kills with a card that gains when units die).
2. The roster: all factions designed together, first 10 as a trial, then 20 (`START_DESIGN-1-roster.md`).
   - Steps 1-4 (done): fix the library's concepts; pick the 131 usable ones; score every real deck (which concepts it
     is built on); count how often real cards link every two concepts. Step 5 is a map page only.
   - Step 6 (by script, `work/kernel_factions.py`): per real faction its signature concepts, up to 6 of them as the
     kernel -> factions with 6+ signatures stay, of two alike one -> 10 more concepts, card links and decks
     taking turns -> what each is
     about, its decks, deck style, list, partners, what of it acts on enemy units -> names and people from the new
     world Veyl. Kaptain agrees the factions.
   - Step 7: every two partners' combo rated on this board. Step 8: each faction's game plan, then the keywords of all
     factions as one pool. Step 9, Stop 1: the seven answers written from each faction's concepts, plan and keywords;
     Kaptain agrees the 20.
3. Per faction, one chat each (`START_DESIGN.md`): steps 1-6 (name, answers, concepts, how it differs, synergies, 3
   ways to play) -> Stop 2, Kaptain agrees -> the cards from the library card by card, the design gate (PASS), the
   faction check, a review -> Stop 3, Kaptain gets it.
4. Pilot: the first two partner factions play each other -> Stop 4, Kaptain decides whether the rest is built.
Where it stands: roster step 6, Kaptain checking the 18 factions. No script picks the seven answers; no groups of
decks.

## The steps
| step | state | what it made |
|---|---|---|
| 1. Fix the library's concepts | done | `cards.sqlite`, `links.sqlite` |
| 2. The usable concepts | done: 131 usable, 44 helper, 33 out | `work/concepts.tsv`, `.md` |
| 3. The real decks' scores | done: 3027 decks of 10 games | `work/deck_scores.json` |
| 4. The links between concepts | done: 10100 linked concept pairs | `library/cards_db/roster/concept_links.tsv` |
| 5. The map | done (a page only; made after step 6) | `factions/roster-map.html` |
| 6. The factions, from the real factions | made, Kaptain checking | `work/kernel_factions.md`, `.tsv`, `work/lists/` |
| 7. Combos on this board | to do | |
| 8. Game plan, then keywords | to do | |
| 9. Stop 1 | to do | |

## Work for the next chat, in this order
1. Put Kaptain's changes to the 18 factions of `work/kernel_factions.md` into step 6.
   Found in the 18: many added concepts don't suit their faction; 3 pairs of factions share more than half of their
   concepts (Spends the dead with Devours and with Calls and remakes; Shifts its stance with Churns through cards);
   a sheet shows "Can't attack" both for locking an enemy and for my own unit that can't attack.
2. Open: whether partner scoring should be a share of the possible links, since long concept lists win by count; how
   many cards each added concept gets; how to leave out concepts only one game has; the map
   (`work/roster_map.py`) puts all games' decks together when it measures which concepts are played together.

## What the next steps find in the files
- Runeterra's spell mana rule is written (`read/runeterra/game_rules.jsonl`) but not built into `cards.sqlite` yet.
- `work/concept_list.py`: `concept_list.Library` scores a set of concepts in under a second.
- The faction check and `tools/roster_table_check.py` are written when step 9 and Stop 3 need them.

## The numbers (library/cards_db)
- After a change to records, `vocab.tsv` or `flat.py`: `python3 check_all.py <any game>` (about 14 minutes; with no
  game it reloads nothing), then `PYTHONHASHSEED=0 python3 links.py` (about 6); tell Kaptain and wait for his OK.
- A link counts for two concepts only through what of each card made it (Ghost Rider brings a card back, Vibro-Shock
  Gauntlets give it +2 Power: revive with +2 Power, never revive with supply). Cases: `cases/roster.tsv`.
- Two concepts you expect to work together show 0 links: check that one pair by script before trusting it.
- Card pairs that look wrong are library errors: they are read, fixed in the library with test cases, and never
  filtered out by a rule (the 8 suspect pairs of 20 Nov 2026: 6 library errors, fixed; 2 real).

## Kaptain's standing decisions
Only what Kaptain said himself goes here, in his words; Claude's own rules go elsewhere.
- "The interaction between lanes, for each faction, must be RELATED to their CORE": lane interaction is moving to
  another lane, moving or using supply from another lane, "if you control another lane"; never an enemy summoned in
  another lane (20 Nov 2026).
- The back row is really behind the front; how a faction removes there must fit the faction (20 Nov 2026).
- Industry words: a **synergy** is a link real cards show between two concepts ("my units die -> my other units
  grow"); a **mechanic** is a keyword, a word on many cards that stands for one rule (Magic's Exploit) (18 Nov 2026).
- "I want to create whole factions" (20 Nov 2026). A faction's kernel is what the faction DOES, never a trigger or a
  condition ("when another unit dies"): "here is a faction that thrives on spells", "one that likes to KILL BRUTALLY",
  "one that WAITS", "one that CAN'T BE BROKEN", "one that FUCKS YOU UP" (19 Nov 2026).
- A faction is not made of 2 archetypes (20 Nov 2026: "is it still needed to be talking about 2 archetypes? this is
  maybe leftover from a process that had a very different beginning").
- Both card links and decks count: "a faction that protects, its not gonna have any links to
  anything, but it can protect"; the decks inform which supporting concepts go together (20 Nov 2026).
- "A partner needs real library links between the 2 faction's concepts"; 5 partners each while we make 10 factions
  (20 Nov 2026); 7+ partners each among the 20.
- Concepts that land in many factions (silence) "shouldnt be dropped, just given to the most appropriate" (20 Nov 2026).
- No "2+ games" rule for a kernel: "we dont have many moving games, and my game is a moving game" (20 Nov 2026).
- Claude does the bulk of the work, "so we have something that more or less works" (20 Nov 2026).
- Step 3 keeps only each real deck's scores; no groups of decks (20 Nov 2026).
- "decks still count, not only for unconnected cards. they show what pelasyers mostly in top decks choose to link"
  (11 Dec 2026).
- "as a concept gets added, the next concepts that get added should also fit with the already added ones, so the full
  current set at each step"; card links and decks take turns; the "when" and "every time" concepts are added later;
  "right away is on" (11 Dec 2026).
- An added concept goes to at most the 3 factions it fits best (11 Dec 2026).
- "groups ahve to emerge naturally": no set number of factions (11 Dec 2026).
- No approving on the way, make it automated from the real-world data (11 Dec 2026).
- Removal can be many things: "Steal, swap, exchange with my unit, move my own unit there so it kills it, recall it,
  silence it, putting a bomb that explodes next turn so the back row unit has to use supply to move" (21 Nov 2026).
- A deck counts for a faction when it holds the faction's concepts together, as a share of its cards; fit counts both
  card links and decks (20 Nov 2026).
- The factions' peoples come from one new world, never a real one; a hidden real-world model is fine (20 Nov 2026).
- The factions page is one plain sheet per faction; numbers go to a separate page (20 Nov 2026).
- Hatching from an egg is NOT a summon (20 Nov 2026).
- Two factions share at most half of their own concepts; every faction keeps a blind spot (18 Nov 2026). One idea per
  faction, no fruit salad.
- Kaptain's list holds deck archetypes, what a deck tries to do; a reference only. Combo, Control-Combo and Extra Turns
  are off the list (other archetypes make their own combos); Cycling is part of Wheels (18 Nov 2026). Discard / 8-Rack
  stays on it although real cards don't link its two parts: future improved games will beef it up (17 Nov 2026).
- Cards tagged with the wrong concept are examined and fixed; "Return my unit to hand" is split into smaller concepts
  (18 Nov 2026). Its theme is picked right after its concepts. Its list leaves out what it is about. Its blind spot is
  what none of its concepts give ("never draws cards"),
  named at step 9 (19 Nov 2026). Combos (step 7) come before the game plan and keywords (step 8). A finished faction
  is checked against its concepts (18 Nov 2026).
- Keywords are shared, which is what makes factions combo: no keyword is barred from any faction, each is mostly on the
  factions that obviously gain from it, and every faction has at least 1 keyword of its own. All keywords are made
  new for the 20 (18 Nov 2026).
- The game's own things: dots and front cells, rows (front/middle/back), columns, 3 lanes, the 3x3 camp, shapes and
  size, supply per lane, carry-over, round start and round end, one action per turn, moving and turning, reach (melee,
  Ranged), strikes and fixed damage, the hand and the discard pile, Immobile.
- Not in the game: player health, answers on the enemy's turn, supply that grows by itself, unit types, who acts first
  (random in round 1, then alternating), placing at round end.
- The roster is general; step 8 turns each faction's concepts into these own things, from scratch.
- Every game counts the same in every number, games with no factions (Marvel Snap) too.
- Only general ideas; anything specific to one game (planeswalkers) is off. Triggers and conditions are how cards
  work, not what a faction is; real factions inspire, they are never copied (17 Nov 2026).
- Real factions' shapes vary inside each game: the roster is lax about a faction's shape (17 Nov 2026).
- Interactions with the player (heal, Block, strength on the player; the player hurt) stay out of the roster: no player
  health here. They stay in the library as player_<concept>.
- A faction is built from a game plan played out cell by cell and its keywords. The keywords are the backbone, not all
  100 cards: 3 ways to play are built around them. One idea is never the
  whole faction. A keyword that fits the theme but grows from no synergy of the factions that carry it is never made.
- Each faction answers seven questions, one line each: how it wins, how it removes the front unit, how it MAINLY
  removes back-row units, how it MAINLY acts between lanes, how it holds a base, which of the game's own things it
  cares about most (factions may share it), its blind spot (what none of its concepts give: "never draws cards").
  Removing: his unit stops being a threat where it stands; holding: his unit stays, but the base stays mine (18 Nov
  2026).
- Stop 1 pages: juicy and easy to read; one line per answer; one line per partner faction saying HOW the combo plays.
- Combos are judged once, on this board (step 7): STRONG / OK / WEAK / NONE / AGAINST; partners =
  STRONG or OK, 7+ each; `combos.tsv` has a test column, and what doesn't work in play is dropped.
- Leaders: 5 per faction, the only cards with a golden border, spread over the costs and the ways to play; their
  special part works by whether I hold the lane's base, helps take and keep a lane, never wins harder in a won lane;
  nine kinds, mixed in each faction (START_DESIGN-2, "What a faction has").
- First strike stays out: it does not belong to our game rules (19 Nov 2026).
- A lane never holds more than 12 supply (summary/05).
- Reading cards for one faction's chat: at most 100 (its steps 6 and 7), logged in `factions/read-cards.tsv`, never
  read twice. The roster reads at most 500 cards in all, by a low-cost model, only where a card's rows can't answer.
- The check script fails on words that break the game's rules ("move first", "strikes first", "placed at round end").
- Keep chats short, scripts first.
