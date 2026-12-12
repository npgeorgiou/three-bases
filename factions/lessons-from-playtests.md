# Lessons from playtests
Read when: a lesson is found while building, playtesting or AI-testing a faction: add it here.

Findings collected while building, playtesting and AI-testing factions, kept as general lessons so the next factions
are made faster and with fewer mistakes. One lesson per entry: what was found, where, and what to do from now on.
Split this file into parts once it passes 150 lines.

## AI testing

- **Write every card effect as data, never as per-card code** (AI lab). The lab's learning AI sees a card
  only through its data: numbers, keywords and effect parts (when, what, on whom, how much). A card whose effect lives
  only in code looks to it like a plain unit, so the AI tests would misjudge it. A new effect word (a new kind of op or trigger) is new to the
  network and starts unknown; reusing existing words lets it judge the card from the start.
- **A deck or card judged better from a few hundred games is often just lucky** (Decks tab). Picking the
  lowest or highest of several scores picks luck too. Judge a change only on fresh games that both versions play the
  same way (same opponents, seats and deals). With coin-flip results, 11% of tried decks looked "clearly better"
  without fresh games and 0.4% with them.
