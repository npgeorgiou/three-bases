# Steps 1-9: making all 12 factions together
Read when: every chat of steps 1-9, whole, after `factions/roster/HANDOFF.md`.
The game's 12 factions are made by scripts from Kaptain's old faction ideas and from real factions of other card games,
so the factions are different from each other and combine well in pairs. This file says what each step does and what Kaptain agrees. The
words are explained in `steps-1-9-words-and-rules.md`; the command of each step is in `roster/PIPELINE.md`; the exact
numbers and formulas are at the top of each step's script.

Steps 1-9 write no faction cards, no stats and no game code (step 8.6's test cards only test the keywords). Decks mix 2
factions, and every faction combines well with 5 others (its partners). Every number comes from the library by script.
Faction texts use the plain words Kaptain uses ("small hits", "the rest of the hit goes into the unit behind"), never
the library's names for concepts.

## The steps, in order (each uses only what the steps before it made)
1. **The card library is made right.** A concept that means two different things in two games is a library mistake: it
   is split in `flat.py` with test cases (`library/cards_db/START_DATABASE.md`), never kept for some games only. A
   game rule that no card text says is written in that game's `game_rules.jsonl`. After a change to the library:
   `python3 check_all.py <any game>` (about 14 minutes), then `PYTHONHASHSEED=0 python3 links.py` (about 6); tell
   Kaptain the time and wait for his OK. Then steps 2-6 are made again.
2. **The concepts a faction can build on** (`work/concept_catch.py` -> `work/concepts.tsv`, and `work/concepts.md` for
   Kaptain). Every concept on 5 or more real cards gets one of three kinds, each with its reason, marked Kaptain's or
   Claude's (`work/concept_verdicts.tsv`; a concept not in it is usable):
   - Usable: a faction can build on it. It says what a card does ("brings back a dead unit"), or reacts to something
     other cards make happen ("when another unit dies", "if your hand holds 5 cards"). Also usable (Kaptain): where
     cards stand and what stands next to them, auras, attaching, stacking counters, bonuses for this turn, expensive
     cards, and my units that can't attack.
   - Helper: it only says when or how a card acts ("when played", "when it dies", "at end of round", "choose one of two
     effects"; the effect after it counts as its own concept), or it is one of the game's own things (lanes, bases,
     carry-over, rows), or it belongs to single cards (used once, a drawback, choosing the target). Never in a faction.
   - Out: not in this game (player health, blocking, answers on the enemy's turn, unit types, shops, supply that grows
     by itself) or ruled out by Kaptain (randomness).
   A card's effect counts once: under the most exact concept it has, never also under the broader one above it.
3. **Every real deck measured** (`work/deck_scores.py` -> `work/deck_scores.json`), used by step 6 and the map. For
   every real deck and every real faction (43; Monster Train's clans are not measured): which concepts it is built on,
   against all the cards of its game. Five more measures count units: unit, cheap unit, expensive unit, strong for its
   cost, tough for its cost. Each deck also gets its deck style ("many spells", "low curve", "cheap units"...),
   against its game's decks. Cards the library doesn't know are counted and reported, never guessed.
4. **Every two concepts: how strongly they link** (`roster_links.py links --concepts` -> `roster/concept_links.tsv`).
   For every two concepts: how much more often than chance real cards link them, in how many games, and the three most
   common ways the cards link. Two concepts are strongly linked when real cards link them at 1.2 times chance or more,
   or when the pair is rare everywhere but still linked well above chance (the exact test: top of `roster_links.py`).
   `apart.py` lists the concepts real factions keep apart.
5. **The map** (`work/roster_map.py`, run after step 6 -> `factions/roster-map.html`): a page for Kaptain to look at;
   no step reads it. Each concept is a dot near the concepts real decks play with it; ticking a faction lights its
   concepts, its strong links and its deck style.
6. **The 12 factions** (`work/kernel_factions.py`, with `work/old_ideas.py`; one sheet per faction for Kaptain in
   `work/kernel_factions.md`). The scripts decide everything in this step but the cores of the old ideas; ties are broken
   alphabetically, so every run gives the same result.
   1. **Signatures**: for each real faction, the things it does clearly more than its game, each with its number of
      cards out of 100. One real faction gives one faction; real factions are never merged.
   2. **Kernel**: the 6 signatures that real cards and decks put together most. Drawing, creating, copying and
      searching cards, spells, repeats, stealing, silencing and every way of upsetting the enemy's plans count a little
      extra, so these play styles stay in the game (Kaptain).
   3. **The old ideas** (Kaptain; `work/old_ideas.py`). Each old faction idea Kaptain kept (`factions/13-old-ideas-*.txt`)
      stays whole; its example cards only show its mechanisms. Each mechanism ("Fall Back: after I attack, I swap with
      the ally behind me") is tagged with the library concepts it does. Each idea is a full faction or a part:
      - A full faction has its own way to hold bases and remove enemies. Its heart is the concepts its mechanisms are
        about (Claude's). Claude fills the heart up to a core of 6 by hand, from the concepts real cards link with most
        of the heart, taking only those that serve it; the core is its kernel. Two cores never share half their
        concepts (the script stops). It stays full only if, grown, it keeps 4 or more concepts beyond its core.
      - A part is one strong twist, or an idea too narrow or too crowded to fill a faction (Blitz, Wardens, Monoliths,
        Treasury); it is handed out whole in 6.5.
      Each mechanism the game's rules can't do is marked NEW RULE.
   4. **Which 12 stay** (Kaptain: 12). Every full old-idea faction stays. Slay the Spire's Watcher and Runeterra's Shurima are no
      faction (Kaptain). A real faction with fewer than 6 signatures is no faction (Claude's). Of two real factions that share
      half their signatures or more, the stronger stays; a real faction whose kernel shares half with an old-idea core
      goes. The rest fill the roster up to 12, the way of playing the old ideas miss most first: the real faction whose
      kernel the old-idea factions hold least of, once grown. Every faction keeps 4 or more concepts beyond its kernel
      once grown (Claude's; the script warns).
   5. **The other concepts, handed out** (Kaptain): in 3 rounds, every usable concept that is not a "when" goes, one at
      a time, to the faction it fits best that doesn't have it yet. It goes only where at least 4 of the faction's 6 kernel concepts link
      with it and it fits at least half, so a faction stays one idea as it grows. A concept ends in at most 3 factions; a
      faction has no cap. A concept never goes where it would make two factions share more than 3 tenths of the smaller
      one's concepts, nor where real factions keep it apart from the faction's core (its average correlation with the
      core over the real factions, `apart.py`, is -0.15 or lower; Claude's), nor where Kaptain's never list names it
      (`NEVER` in `work/old_ideas.py`); it goes to the next faction that fits. A concept no faction takes is listed with the reason. "When" concepts come later, from each
      faction's list. Each part of an old idea goes whole to the faction its heart fits best: the concepts of its
      twist only (Claude's), by the same fit (a concept the faction has fits fully; the average, Claude's) and the
      same test. A part whose heart the library can't measure (dots; pairs, on 10 real cards) is placed by Claude by
      hand, with the reason written beside it. Each
      faction's whole set of concepts is measured: the share of its concept pairs real cards link, the share real decks
      play together, and how many real decks are built on it. Before any result goes to Kaptain, Claude reads why each
      part and each faction matched (which concepts gave the fit): a match made by common concepts (damage, draw,
      supply), not by the idea's heart, is wrong and is fixed first.
   6. **Its name and people** (Claude's, `NAMED` in `work/kernel_factions.py`). An old-idea faction keeps its old
      idea's name and its own "Idea:" line as what it does; a real faction gets a name of the same kind. Its people live
      in the made-up world of Veyl, each modelled on a real people that is never shown. The people give every mechanism
      of its old idea, and every part it takes, a reason in the theme ("they drive stakes in the front line" for
      Palisades), keep the mechanisms' names and add no mechanism or concept; the script warns where a reason is missing.
   7. **How it hurts enemy units**: which of its concepts act on enemy units. A faction with none is flagged, so its
      design gives it a way to remove units.
   8. **Its deck style**: from the real decks that play much of what it does.
   9. **Its list** (`work/concept_list.py` -> `work/lists/<letter>.tsv`): every other concept on 5 or more cards, ranked
      by how often real cards link it with what the faction does.
   **Kaptain agrees the factions**, seeing for each what it is made from, its old mechanisms, name, people, kernel (a
   real faction's with its cards out of 100), the concepts handed to it, how it hurts enemy units and its deck style.
   `work/make_faction.py` makes one more faction from concepts Kaptain gives, the same way, beside the 12.
7. **Combos and partners** (`work/combo_rate.py` -> `roster/combos.tsv`), rated once, on this board. For every two
   factions: the strong links between something one does and something only the other does, seen in 2 or more games. A
   link where one card sets off or feeds the other counts more than one that only makes a card stronger. Each pair is
   STRONG, OK, WEAK or NONE (the numbers: top of `combo_rate.py`, Claude's). AGAINST (one faction's kernel works
   against the other's) is marked by hand when seen. Each faction picks its 5 best pairs as partners, STRONG before OK
   (Kaptain: 5). Each pair shows its three strongest links; how the combo plays on the board is walked through in
   step 8. The test column is filled by playtests; a combo that doesn't work in play is removed.
8. **The seven answers, the game plan, then the keywords** (`roster/answers.tsv`, `roster/plans.tsv`,
   `roster/keywords.tsv`).
   1. The seven answers (`roster/answers.tsv`), written from each faction's concepts, synergies (`work/synergies.tsv`)
      and partners: how it wins, removes a front unit, mainly removes back-row units, mainly acts between lanes, holds a
      base, which of the game's own things it cares about most, and its blind spot (what none of its concepts give:
      "never draws cards"). Each answer differs from every other faction's, except which of the game's own things it
      cares about most. A script written at this step (`tools/roster_table_check.py`) checks each answer against the
      faction's concepts and fails on words that break the game's rules ("move first", "strikes first", "placed at
      round end").
   2. The baseline comes first, read whole: `work/moments/report.md`, made by `work/moment_counts.js`, which plays four
      sets of games apart, each on its own version of the game: plain units of every cost and shape; Tagma, Ashfang
      Horde and Exanimati; the five factions of 3 November; the seven of 4 November. It counts per game and per round
      how often each moment happens (a unit moves, 2 or more units die in one action, a base changes owner, a unit is
      hit and survives, a unit returns to hand, a card is drawn by a card...) and what the board holds at each round
      end (units, front cells filled, lanes with a unit, supply, hand, deck, bases held). The old factions show what
      cards with text make happen; plain units show what the board does without them.
      The game plan (`roster/plans.tsv`), grown from the seven answers and the baseline, one column each: how it wins (which bases, and
      why its concepts take them: "its dying units leave units behind, so killing its front row costs it no dots");
      what it sets up first and how long that takes; when in the game it is strong and when weak; what the enemy does
      against it and how it answers ("a banished unit leaves nothing behind"); its jobs: which synergy (its two
      concepts) takes bases, which holds them, which removes enemies. Nothing in a plan could be said of another
      faction. Its timings and what it needs on the board are what real games show: six number columns, the round it is
      strong from (strong_from) with the front cells filled, bases held and cards in hand it needs then (front, bases,
      hand), and the round its key cards are played (key_round) with their cost (key_cost); `tools/roster_table_check.py`
      fails a plan that needs more than the best of the four sets holds in that round, or key cards a lane with units
      can't pay for then (in round 2 a lane gives about 2: "its spells in round 2" fails for spells of 4). A walk on the board, cell by cell with the enemy's one action between, comes last and only checks the
      plan, with a supply sheet (`game-rules-for-designers.md`, 1b).
   Steps 8.3 to 8.6 split the work three ways: 8.3 makes the keywords (what each does and what it is worth), 8.4
   decides who carries them, 8.6 shows them on example cards. Each step changes only its own file and leaves the
   others' decisions alone.
   3. **Making the keywords** (the chat; file `work/keywords_make.py`, check `work/keyword_check.py 8.3`). All 36 are
      made together, 3 with each faction as home. Before any keyword, read `factions/4-kaptains-ideas.txt` whole:
      Kaptain's ideas are used where they fit a synergy. The keywords stand on this game's own things (dots and front
      cells, rows, columns, lanes, bases changing owner, the 3x3 camp, unit size, supply per lane and gaining it,
      carry-over, round end, who starts the round, one action per turn, passing, moving, reach, strikes and fixed
      damage, draws, the hand, the deck, the discard pile, Immobile). Each grows from a synergy and names real
      card pairs from 2 or more games: `work/keyword_pick.py` proposes, for each faction, its synergies with their
      factions (the synergy's two concepts linked by real cards, one card sets the other off, no other faction having
      it, its concepts in the kernel; never two stats only: a buff is no synergy), its moment and its real card pairs
      (the rules: the script's header). Each faction's old mechanisms (6.3, 6.5) are proposed beside them. The script only proposes; Claude chooses each faction's 3 keywords and writes
      why for each, and may reject any proposal by saying what is wrong with it. The 3 together:
      - each works alone: anything that does its moment sets it off (a death from my spell, the enemy or a partner's
        card), never only another keyword of the faction;
      - each does at least 2 jobs of the game plan (8.2), so it fits more than one way to play;
      - the 3 differ in moment and in job, so they open different ways to play, never one chain;
      - each can be set off by a partner's cards;
      - one is at a moment only this game has (round end, carry-over gained or spent, a base changing owner, passing);
      - across all factions, at most 10 of the 36 keywords deal damage or strike (at most 2 of a faction's 3, and at
        most 2 of the keywords a faction carries as signature); the rest use the game's other moments, among them a
        spell of mine targets my unit, a card is drawn and carry-over is gained, each on at least one faction; real
        cards seldom link through these, so the script rarely proposes them, and Claude makes that keyword from the
        nearest real cards, named as its sources.
      Each keyword happens at one of this game's moments: a unit is placed, moves, attacks or strikes, is hit and
      survives, is healed, kills, dies or returns to hand; a spell is cast; a spell of mine targets my unit; a card is
      drawn, made, discarded or made cheaper; carry-over is gained or spent; an effect repeats; round end; a base
      changes owner; a player passes. Nothing happens at round start. The script names the moment its real cards link
      through; where they name none, or a moment only this game has fits better (real cards' "each turn" is round end
      here), the rule takes that one. It stands on at least one of this game's own things above ("kill gives
      resource" becomes "my lane gains supply").
      Before a keyword is written, Claude plays it out like a player (`asking-the-card-library.md`, "Search wide"):
      when it is in hand, where it stands and what it reaches, what the enemy does with his one action, and whether it
      beats a plain unit of the same cost. Each play-out is done three times: early (round 2, little supply), late
      (round 5, a lot of supply in three lanes, so a supply cost hurts nobody) and with the enemy's best answer; and
      on a 2x2 unit. A keyword that grows a unit, makes cards or punishes the enemy is played over 3 rounds: if it can
      make one unit huge or lock a whole lane from the back row, it is cut or given less each time.
      Each keyword in `work/keywords_make.py` has: a line above it naming its real card pairs, the moment, the game's
      thing it stands on, the plan's jobs it does and why it was chosen; its rule in the game's words, following
      `mistakes-to-avoid.md` ("The keywords"); NEW RULE where the game lacks a rule; four answers (what it pays, what it
      gets, what three copies do over three rounds, what the enemy loses that matters); and its value line
      (`work/value.py`): what it gives each time in supply, how often its moment happens while one unit lives (the
      baseline, `work/moments/report.md`), and its budget, the stats its card gives up for it; and its effects for
      real games (`fx`, written with the menu of `work/kwtest.js`). `work/keyword_check.py 8.3` runs after each
      keyword (the rules, and the value line as a quick first check: what it gives over a unit's life is a third to 3
      times its budget); a keyword it fails is thrown out, never kept with a fix. Then real games decide its price:
      `factions/roster/kwtest.html` (made by `node factions/roster/work/kwtest_page.js`; Kaptain opens it on his computer,
      one worker per core, and downloads its results) or `node factions/roster/work/kwtest.js keyword <name> --price`
      plays a deck against the same deck with the keyword; it passes at a win rate of 40% to 60%, and the price that
      passes is found by halving and written in the value line. The budget is what a cost-4 unit gives up; a unit of
      cost c gives up the budget times c/4, so cheap units pay less and big ones more. For each keyword, Claude builds
      the deck that makes it go off as its faction would play it (`TEST` in `keywords_make.py`): cards of the old
      factions copied as data into `work/kwtest_cards.json` (units and spells), the roster's other keywords, units that
      fit its faction's plan (tough units for keywords that pay when a unit is hit and survives), and, where nothing
      fits, cards Claude makes from the keyword's other concept, marked as Claude's, costed by summary/09. Both decks
      hold the same cards: only the keyword and its price differ. The test player counts the keyword as worth the stats
      its unit paid and is told where to place it; the test prints how often the keyword went off per game, and one that
      rarely goes off is a broken deck, fixed before judging. A try stops once it is sure to be outside 40% to 60%;
      results are kept until the keyword, its deck, the tool or the rules change, and every try is written to
      `work/keyword_prices.tsv`. A budget of 0 never passes: a keyword that wins only when it costs nothing is weak,
      played badly or missing cards that set it off; Claude says which, with the numbers, fixes the deck, then changes
      the amount (a rare moment gives more) or makes a new keyword from the faction's real card pairs where the idea
      doesn't work on this board. Kaptain does not judge each keyword; Claude does this alone and reports results. A
      keyword no budget passes is thrown out. A keyword whose effect the menu lacks gets a new menu entry and hook in
      `work/kwtest_core.js` (tested with `kwtest.js samples`), never a stand-in effect that plays differently. No
      earlier rule text is read first.
   4. **Who carries the keywords** (the chat; file `work/keywords_assign.py`, check `work/keyword_check.py`). The
      factions that have a keyword's synergy carry it on many cards (it is their signature keyword); `keywords_make.py`
      works them out. Another faction carries it on a few cards where it fits: it has one of the keyword's two
      concepts, and the other is among the 30 of its list that go best with it (seen in 2+ games; the 30 is Claude's).
      No keyword is barred by rule; one that doesn't fit is simply not there (a keyword that puts a unit into the cell of
      a unit that dies fits a faction that puts units into play, not one that burns from afar). If two keywords a
      faction carries do nearly the same (both put units into cells), the one that fits another faction better is not
      carried by the first faction at all: `NOT` in `keywords_assign.py`, with the keyword it already has. For each
      keyword that gives "+1 stat", `STAT` sets strength or defence for each faction that carries it, by its plan: a
      faction that holds gets defence, one that removes gets strength. Where it can, one faction makes what a keyword
      needs and a partner gains from it.
   5. **Checks and a fresh reading.** `work/keyword_check.py` checks: every keyword does a job of its faction's game
      plan; every faction has 2 or more signature keywords no other faction has as signature; a keyword's signature
      factions are exactly those with its synergy, minus its "not for"; every faction that carries it a little fits it
      as 8.4 says; its sources come from 2+ games; a rule that adds supply stops at 12 (summary/05); a rule the game
      doesn't have yet is marked NEW RULE; no words that break the game's rules; its value line passes. Then a separate
      agent, which has not seen the keywords being made, reads them against `game-rules-for-designers.md`,
      `mistakes-to-avoid.md` and 8.3, and lists every keyword that breaks a rule, with the rule.
   6. **Example cards** (a fresh agent that has not seen the keywords being made; file
      `work/keyword_cards/<letter>.py`, check `work/keyword_cards_make.py <letter>`). Once, on one faction with exactly
      3 signature keywords, to judge the method: each keyword on 12 or more different cards (costs 1 to 6, never the
      same card with other numbers); Kaptain judges. Each card's extra text comes from what the keyword needs, from the
      faction's list and from real cards (`src` names the real card, else `own` with the reason); it never just fills a
      slot. The cards follow `mistakes-to-avoid.md` ("The cards"); each has its value line (`work/value.py`: what it
      gives, counting what it takes from the enemy, is 1 to 2 times what it pays), its stats from the budget, and its
      text's effects for real games (`fx`). Then real games: `node factions/roster/work/kwtest.js card <letter> <name>`
      (about 15 seconds) plays a deck of plain units with 3 copies of the card against the same deck with plain units
      of its cost and shape; it passes at 40% to 60%. A card that fails is changed (stats or text) and played again,
      or cut. The agent reads
      `game-rules-for-designers.md`, `mistakes-to-avoid.md` and this step, writes the file, runs the script until it
      prints "checks OK", and reads each card's point against its text before it hands back. It does not change the
      keywords: a keyword that cannot be shown well on cards goes back to 8.3. The factions' real cards are made later,
      in steps 10-19.
9. **Kaptain agrees the 12 factions.** One page per faction for Kaptain (`roster/agree-<letter>.md`, under 150 lines,
   easy and lively to read): its identity, concepts and synergies, theme, the seven answers (one line each), game plan,
   keywords, and one line per partner saying how the combo plays.
