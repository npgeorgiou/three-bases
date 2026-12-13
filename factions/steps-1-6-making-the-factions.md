# Steps 1-6: making the 12 factions
Read when: every chat of steps 1-9, whole, after `factions/roster/HANDOFF.md`; steps 7-9 are in
`steps-7-9-partners-and-keywords.md`.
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
   4. **Which 12 stay** (Kaptain: 12). Every full old-idea faction stays. Slay the Spire's Watcher and Runeterra's Shurima and Targon are no
      faction (Kaptain). A real faction with fewer than 6 signatures is no faction (Claude's), unless Kaptain keeps it: then the concept real
      cards link most with its signatures is its sixth (`FILL` in `kernel_factions.py`; Faeria's Green). Of two real factions that share
      half their signatures or more, the stronger stays; a real faction whose kernel shares half with an old-idea core
      goes. The real factions Kaptain keeps come first (`KEPT` in `kernel_factions.py`: Silent, Freljord,
      Monster, Green). Any others fill the roster up to 12, the way of playing the old ideas miss most first: the real faction whose
      kernel the old-idea factions hold least of, once grown. Every faction keeps 4 or more concepts beyond its kernel
      once grown (Claude's; the script warns).
   5. **The other concepts and the parts, handed out** (Kaptain).
      - Concepts: in 3 rounds, every usable concept that is not a "when" goes, one at a time, to the faction it fits
        best that doesn't have it yet. It goes only where at least 4 of the faction's 6 kernel concepts link with it and
        it fits at least half, so a faction stays one idea as it grows. A concept ends in at most 3 factions, kernels
        counted; a faction has no cap. A concept never goes where it would make two factions share more than 3 tenths of
        the smaller one's concepts, nor where real factions keep it apart from the faction's kernel (its average
        correlation with the kernel over the real factions, `library/cards_db/apart.py`, is -0.15 or lower; Claude's),
        nor where Kaptain's never list names it (`NEVER` in `work/old_ideas.py`); it goes to the next faction that fits.
        A concept no faction takes is listed with the reason. "When" concepts come later, from each faction's list.
      - Parts: each part goes whole to the faction its heart fits best: the concepts of its twist only (Claude's), by
        the same fit (a concept in the faction's kernel fits fully; the average, Claude's) and the same test. A part
        whose heart the library can't measure (dots; pairs, on 10 real cards), or that Kaptain places, goes by hand,
        with the reason beside it (`PART_BY_HAND` in `work/old_ideas.py`).
      - Measures: each faction's whole set of concepts gets the share of its concept pairs real cards link, the share
        real decks play together, and how many real decks are built on it.
      - Before any result goes to Kaptain, Claude reads why each part and each faction matched (which concepts gave the
        fit): a match made by common concepts (damage, draw, supply), not by the idea's heart, is wrong and is fixed
        first.
   6. **Its name and people** (Claude's, `NAMED` in `work/kernel_factions.py`). An old-idea faction keeps its old
      idea's name and its own "Idea:" line as what it does; a real faction gets a name of the same kind. Its people live
      in the made-up world of Veyl, each modelled on a real people that is never shown. The people give every mechanism
      of its old idea, and every part it takes, a reason in the theme ("they drive stakes in the front line" for
      Palisades), keep the mechanisms' names and add no mechanism or concept; the script warns where a reason is missing.
   7. **How it hurts enemy units**: which of its concepts act on enemy units (those under "hurts the enemy" in
      `library/concept_tree.txt`, and ranged attacks). A faction with none is flagged, so its
      design gives it a way to remove units.
   8. **Its deck style**: from the real decks that play much of what it does.
   9. **Its list** (`work/concept_list.py` -> `work/lists/<letter>.tsv`): every other concept on 5 or more cards, ranked
      by how often real cards link it with what the faction does.
   **Kaptain agrees the factions**, seeing for each what it is made from, its old mechanisms, name, people, kernel (a
   real faction's with its cards out of 100), the concepts handed to it, how it hurts enemy units and its deck style.
   `work/make_faction.py` makes one more faction from concepts Kaptain gives, the same way, beside the 12.

Steps 7-9 (partners, the seven answers, game plans and keywords, the faction pages): `steps-7-9-partners-and-keywords.md`.

