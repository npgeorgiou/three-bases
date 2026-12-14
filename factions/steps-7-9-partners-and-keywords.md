# Steps 7-9: partners, the seven answers, game plans and keywords
Read when: every chat of steps 7-9, whole, after `steps-1-6-making-the-factions.md`, which has the intro and the
rules every step follows; the words are in `steps-1-9-words-and-rules.md`.

7. **Combos and partners** (`work/combo_rate.py` -> `roster/combos.tsv`), rated once, from the library alone. For every
   two factions, only what one does and the other doesn't counts: the real card links between them, seen in 2 or more
   games (a link where one card sets off or feeds the other counts more than one that only makes a card stronger), and
   the concepts real decks play together that no card links. The score is these per 100 possible concept pairs, so a
   faction with many concepts gains nothing from their number. Of the pairs with a link, the top third is STRONG, the
   middle OK, the rest WEAK (Claude's). Every faction has exactly 5 partners (Kaptain: 5): the 30 pairs with the highest
   total score. The library is the best proxy, not proof: this game makes combos no other game has, which show only in
   play; the test column is filled by playtests, and a combo that doesn't work in play is removed. Each pair shows its
   three strongest card links; how the combo plays on the board is walked through in step 8.
8. **The seven answers, the game plan, then the keywords** (`roster/answers.tsv`, `roster/plans.tsv`,
   `roster/keywords.tsv`).
   1. The seven answers (`roster/answers.tsv`), written from each faction's concepts, synergies (`work/synergies.tsv`)
      and partners: how it wins, removes a front unit, mainly removes back-row units, mainly acts between lanes, holds a
      base, which of the game's own things it cares about most, and its blind spot (what none of its concepts give:
      "never draws cards"). Each answer differs from every other faction's, except which of the game's own things it
      cares about most. A script written at this step (`tools/roster_table_check.py`) checks each answer against the
      faction's concepts and fails on words that break the game's rules ("move first", "strikes first", "placed at
      round end").
   2. The baseline comes first, read whole: `work/moments/report.md`, made by `work/moment_counts.js`, which plays two
      sets of games apart on today's game: plain units of every cost and shape, played by the Benchmark; the 15 test
      factions with the 2 best decks each from the AI lab's deck search, played by Kaptain's trained network. It counts per game and per round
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
      fails a plan that needs more than the best of the two sets holds in that round, or key cards a lane with units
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
      (the rules: the script's header). Each faction's old mechanisms (6.3, 6.5) are proposed beside them. Beside them stands the keyword table of other card games (`keyword-index.md`:
      Legends of Runeterra, Faeria, Magic and others), named as a source when a keyword takes its idea from there. The
      script only proposes; Claude chooses each faction's 3 keywords, gives all 36 to Kaptain to agree, and only then
      tests them in games; Claude writes
      why for each, and may reject any proposal by saying what is wrong with it. The 3 together:
      - each works alone: anything that does its moment sets it off (a death from my spell, the enemy or a partner's
        card), never only another keyword of the faction;
      - each does at least 2 jobs of the game plan (8.2), so it fits more than one way to play;
      - the 3 differ in moment and in job, so they open different ways to play, never one chain;
      - each can be set off by a partner's cards;
      - none acts at a change of round or of control: never at round end or round start, when carry-over is gained
        or spent, when a player passes or when a base changes owner;
      - at most one of a faction's 3 gives stats ("+1 stat"); the others change what units can do (who they reach,
        what a hit does, how they die, what they cost), as the keyword table of other games shows;
      - across all factions, at most 10 of the 36 keywords deal damage or strike (at most 2 of a faction's 3, and at
        most 2 of the keywords a faction carries as signature); the rest use the game's other moments, among them a
        spell of mine targets my unit and a card is drawn, each on at least one faction; real
        cards seldom link through these, so the script rarely proposes them, and Claude makes that keyword from the
        nearest real cards, named as its sources.
      Every keyword starts from something that exists: a real card pair, a keyword of another game, one of Kaptain's
      ideas or a faction's old mechanism, taken and changed to fit this board and the faction (a keyword of another game
      that "returns a unit to hand when it dies" becomes "returns to hand when it dies in the front row"). Its line names
      what it started from and what was changed. A keyword with no such source is the last resort: Claude says so to
      Kaptain by name, with why nothing existing fitted. The 36 together are judged for variety before they go to Kaptain:
      if most only add stats, deal damage or move units, those are remade from other sources.
      Each keyword happens at one of this game's moments: a unit is placed, moves, attacks or strikes, is hit and
      survives, is healed, kills, dies or returns to hand; a spell is cast; a spell of mine targets my unit; a card is
      drawn, made, discarded or made cheaper; an effect repeats; or always (a rule about reach, hits or costs). The
      script names the moment its real cards link through; where they name none, or the moment is one this list leaves
      out, the rule takes the nearest moment of this list. It stands on at least one of this game's own things above ("kill gives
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
      fits, cards Claude makes from the keyword's other concept, marked as Claude's, costed by summary/09. A keyword
      its faction puts on a few units only, or that ties its unit to a cell, goes on the costs that faction would give it
      ("costs": Guard on cost 5-6): on every unit of the deck it changes the deck, not the keyword (cheap units that
      must stand behind an ally can't open round 1, so the deck loses). A keyword that gives "+1 stat" is tested
      with the stat its home faction's plan would get: defence for a faction that holds, strength for one that
      removes. Both decks
      hold the same cards: only the keyword and its price differ. The test player counts the keyword as worth the stats
      its unit paid and is told where to place it; the test prints how often the keyword went off per game, and one that
      rarely goes off is a broken deck, fixed before judging. A try stops once it is sure to be outside 40% to 60%;
      results are kept until the keyword, its deck, the tool or the rules change, and every try is written to
      `work/keyword_prices.tsv`. A budget of 0 never passes: a keyword that wins only when it costs nothing is weak,
      played badly or missing cards that set it off; Claude says which, with the numbers, fixes the deck, then changes
      the amount (a rare moment gives more) or makes a new keyword from the faction's real card pairs where the idea
      doesn't work on this board. A price that lies between two steps (too strong at 1, too weak at 1.5) is tried once
      at the middle (1.25), written as the budget in its value line. Kaptain does not judge each keyword; Claude does this alone and reports results. A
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
