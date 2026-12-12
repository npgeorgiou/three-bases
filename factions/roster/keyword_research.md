# Keyword research (step 8.2): what the library says about every keyword
The method, for every keyword: on all 10 games, the cards that do both of its two concepts (`ask.py all both`), the
real card pairs of its synergy (`work/synergy_cards.tsv`), what sets each concept off and what it sets off (`fed`,
`feeds`); then its rule, which finding it comes from, and what changed to fit this board. Every rule's effect grows
with the card (its strength, defence, supply, or a count of units), works on every unit shape, has no choice at a
death or at round end, and marks no unit. Two keywords of one faction never give nearly the same result: the one that
fits another faction better is "not for" it (`work/keywords_make.py`). The rules are in `work/keywords_make.py`.
- This file: Spends the dead (B).
- `keyword_research-2.md`: Holds the ground, Poisons slowly, Meets you head on, Burns from afar, More than you can answer.
- `keyword_research-3.md`: Devours, Bleeds to win, Grows and changes shape, Sends you back, Strikes at once, Shelters and mends.

## Spends the dead (B)
Asked on all 10 games with `compare`, `fed`, `feeds`, `together`, `chains`, `palette death`, and the cards' rows. Card texts are
quoted only where the rows were read. A rule marked "mine" has no library card behind it. Each keyword works on every unit
shape. Strength, defence and the budget value of each keyword are set later, when the cards are made.

## What real cards do on death
- Damage to many on death exists in 8 games, as a fixed number per card: 2 to the enemy units around (Cindera, Duelyst), 3 (Gnasher, Duelyst; Sabrina Glevissig, Gwent), 4 (Chaotic Pupil, Stormbound), 2 to every creature (Plague Bearer, Faeria).
- A few scale: Devourer of Death (Monster Train) deals 15 times its Soul count to all enemies, and its Soul count grows as units die in its lane. Other cards take the amount from a stat of a unit (Atrocity, Banana Blaster, Runeterra; Boulder Thrower, Faeria).
- Destroy on death uses a limit that scales with the card: Avian Stalkers destroys every enemy in front with up to N strength, Vindictive Wretches destroys the weakest enemy with up to N strength (Stormbound).
- A unit put in the dead unit's place: Laya, Lady of Sorrows puts a statue there; Manta Rider puts a 2/2 where it died (Faeria).
- Resource on death is small and fixed: Deathwish Ghoul gains 2 faeria (Faeria), Crystal Wisp gains 1 mana crystal for good (Duelyst); Mana Deathgrip gains 1 if its target dies.
- A unit coming back: Ruehin returns itself to the front row and eats my lowest ally (Gwent); Diehards respawn on a tile next to them after dying to an ability or spell; Project PH03-NIX respawns with 5 to 10 strength (Stormbound); Nether Summoning brings back 2 units that died this turn (Duelyst).

## What real cards do with their own units
- Giving up a unit is paid back in a different thing each time: the next minion costs 2 less (Darkfire Sacrifice, Duelyst); the dead unit's ability happens once more (Final Sacrifice, Stormbound; the unit can have up to N strength); damage to the units around that grows with the card's level (Toxic Sacrifice, Stormbound); +2 for each unit destroyed (Glustyworp, Gwent).
- Several units given up at once is common: 27 cards give up all of a group (Feast, Monster Train; Endrega Warrior, Gwent; Voice of Hunger, Faeria).
- Units that make units: Remnant Host summons 2 units when it dies; Twin of Wax summons 2 that carry its upgrades and stat changes (Monster Train). The units made take their strength from the card that made them.

## What sets each off and what it sets off
- Deaths are made by: giving up a unit (revive and sacrifice pair up in Duelyst, Marvel Snap, Runeterra, Stormbound), damage to many, destroying outright.
- Deaths set off: units put in play, resource, damage to many, coming back, and cards that count deaths (death count pairs in Faeria, Gwent, Marvel Snap, Monster Train, Runeterra).
- Neighbouring ideas that serve the same outcome: cheating death (Molt, in the pool), returning to hand on death, discarding.

## The 5 keywords, from these findings (all rules are mine unless a card is named)
Wake: when I die, a unit is put in each cell I covered. Each has my strength and defence shared among those cells, rounded up, at least 1|1, and supply 1. Comes from Laya and Manta Rider. A 1-cell unit leaves one unit; a 2x2 leaves four small ones. Stats shared this way make the keyword's value follow the card.
Ebb: when I die, my lane gains supply equal to half my supply, rounded up (up to 12). Comes from the small fixed gains (Deathwish Ghoul, Crystal Wisp), grown with the card.
Burst: when I die, I deal damage equal to my defence before the hit that killed me to every enemy unit I could strike. Kaptain's idea; real death damage is 2 to 4 for cards of about that cost. A 3|4 unit hit for 5 with 4 left deals 4 to every enemy in reach. Needs a check on the data before the cards.
Rise is not a keyword: bringing a unit back is done by cards and spells that cost supply, made with the cards (Ruehin, Diehards, Project PH03-NIX and Nether Summoning are cards or one-off effects).
Offer N: I can be placed only if my lane has N allies; when I am placed, N allies of your choice die. A bigger card asks for more deaths. Comes from the payments real sacrifice cards ask for, as a cost, never as an extra.
Spawn: when I am placed, a unit is put in each free cell beside me in my row. Each has half my strength and defence, rounded up, and supply 1. Comes from Remnant Host and Twin of Wax, where the units made take their strength from the card that made them. Spawn is for the faction that spams units, not for Spends the dead: Wake already puts units into cells there.

## Open
- Whether a unit put by Wake or Spawn may have a keyword of its own: no, unless a card says so.
- The budget value of each keyword is set with the cards (summary/09).
