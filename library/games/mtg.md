# Magic: The Gathering

One file per game: the game, its factions, the source summary, the mechanics (patterns) and the real-world cases.

## The game
*Claude's summary (Oct 2026), from general knowledge of the game and the rules and terms under Mechanics; not from the sources below.*
- Genre: physical trading card game (Wizards of the Coast, 1993); players start at 20 life.
- Mana: one land per turn; lands and other sources make mana in five colours (white, blue, black, red, green) plus colourless.
- Turn: untap, upkeep, draw, main phase, combat (attack, the defender blocks), second main phase, end.
- Stack: spells and abilities resolve last-in first-out; instants and abilities can answer at almost any time.
- Card types: creatures, instants, sorceries, enchantments, artifacts, planeswalkers, battles, lands.
- Win: reduce the opponent to 0 life, 10 poison counters, or make them draw from an empty library.
- Specific: colour identity is the faction; most decks use one to three colours.

## Sources and notes

Sources:
[1] https://magic.wizards.com/en/news/making-magic/mechanical-color-pie-2021 (each mechanic as primary, secondary or tertiary
    in a color; tertiary = appears only occasionally, used here as splash)
[2] https://edhrec.com/articles/foundations-choosing-your-color (strategies each color supports)
[3] https://edhrec.com/combos/early-game-2-card-combos
[4] https://edhrec.com/combos/ur/2905-4702
[5] https://edhrec.com/combos/boros/618-1090
[6] https://edhrec.com/combos/jeskai/142-2781
[7] https://commanderspellbook.com/combo/1295-2503-2726

Colorless: [1] has no colorless list; no faction cases. Multicolor pairs are not measured factions.

## Factions

### White
*Claude:* Order: small creatures, life gain, mass removal and taxes.
Primary: +1/+1 counters and team pumps; token generation; life gain, lifelink; first strike, double strike, flying, vigilance;
protection, indestructible; destroy all creatures; Pacifism-like effects; tapping creatures; taxing; flicker; reanimation;
exiling (Banisher Priest) [1].
Tertiary: card draw, counterspell, drain life, extra attack, hexproof, trample, casting spells from the graveyard [1].
Strategies: small creatures working together (tokens, +1/+1 counters), rules-changing effects, fair mass removal [2].

### Blue
*Claude:* Knowledge: counterspells, card draw, flyers and bouncing.
Primary: card draw, filtering, scry; counterspells; can't be blocked, flying; freeze, lockdown; return to hand; milling;
permanently copying and stealing; Time Walk; hexproof; instant/sorcery triggers; untapping; transformation [1].
Tertiary: +1/+1 counters, trample, protection, Treasure creation [1].
Strategies: countering spells, card draw, library manipulation; weak at destroying cards on the battlefield [2].

### Black
*Claude:* Ambition: removal, sacrifice, the graveyard and paying life.
Primary: destroying creatures; deathtouch; -N/-N; discard as cost and effect; drain life, lifelink; life loss as a cost;
sacrifice; forced sacrifice; reanimation, returning creatures to hand, casting from graveyards; rewards for death; tutoring for
any card; menace; can't block [1].
Tertiary: first strike, permanently stealing, trample, protection [1].
Strategies: graveyard recursion and reanimation, creature removal, sacrifice, life drain [2].

### Red
*Claude:* Freedom: burn, haste, aggression and chaos.
Primary: damage to creatures, planeswalkers and players, to several targets; haste; +N/+0; double strike, first strike, extra
attack; forced attack, must attack; temporary copying and stealing; spell copying; random destruction; polymorph; can't block;
temporary mana; impulsive draw [1].
Tertiary: +1/+1 counters, card draw, Time Walk, protection [1].
Strategies: damage to creatures and players, chaotic random play, haste, stealing creatures [2].

### Green
*Claude:* Nature: ramp, big creatures, trample and fight.
Primary: +1/+1 counters; token generation; mana production, extra lands; trample, reach; fight; life gain; putting creatures
from hand onto the battlefield; tutoring for creatures and lands; untapping; returning cards from graveyard to hand [1].
Tertiary: flying, casting from the graveyard, protection [1].
Strategies: mana ramp and mana creatures, big monsters with trample; can't usually kill creatures outside combat [2].

## Combos
- Sanguine Bond + Exquisite Blood; Vito, Thorn of the Dusk Rose + Exquisite Blood; Sanguine Bond + Bloodthirsty Conqueror:
  life gain and life loss loop [3]
- Demonic Consultation / Tainted Pact + Thassa's Oracle: exile the library, win [3]
- Dramatic Reversal + Isochron Scepter: infinite mana [3]
- Gravecrawler + Phyrexian Altar: infinite death triggers [3]
- Dualcaster Mage + Twinflame: infinite creature tokens [3]
- Curiosity + Niv-Mizzet, Parun: infinite draw and damage [3]
- Basalt Monolith + Forsaken Monument: infinite colorless mana [3]
- The Gitrog Monster + Dakmor Salvage: infinite self-mill [3]
- Splinter Twin + Pestermite; Kiki-Jiki, Mirror Breaker + Restoration Angel; Saheeli Rai + Felidar Guardian: infinite hasty
  tokens [4][5][6]
- Inverter of Truth + Thassa's Oracle: win the game [7]

## Mechanics
The mechanics the guides name, one per line as `name|concept|regex`, and the rules and terms as `# term:` lines. Read by `coverage.py --mechanics` and `key/key.py`.

```mechanics
# Mechanics the guides name: name|expected concept|wording on the cards. Checked with coverage.py --mechanics (not yet run).
# Sources (21 Oct 2026): magic.wizards.com/en/news/making-magic/mechanical-color-pie-2021 (primary/secondary/tertiary per colour),
# edhrec.com/articles/foundations-choosing-your-color, edhrec.com/combos/early-game-2-card-combos.
flying|evasion|\bflying\b
can't be blocked|evasion|\bcan't be blocked\b
menace|evasion|\bmenace\b
first strike|first_strike|\bfirst strike\b
double strike|multi_attack|\bdouble strike\b
trample|excess_damage|\btrample\b
deathtouch|deathtouch|\bdeathtouch\b
lifelink|lifesteal|\blifelink\b
haste|haste|\bhaste\b
vigilance|untap|\bvigilance\b
hexproof|immunity|\bhexproof\b
ward|immunity|\bward\b
protection|protection|\bprotection from\b
indestructible|cheat_death|\bindestructible\b
defender|cant_attack|\bdefender\b
reach|blocking|\breach\b
flash|reactions|\bflash\b
can't block|cant_block|\bcan't block\b
scry|selection|\bscry \d+\b
counter target spell|counter_spell|\bcounter target\b
draw cards|draw|\bdraw (a|\d+|two|three) cards?\b
return to hand (bounce)|bounce_enemy|\breturn target [a-z ]{0,30} to its owner's hand\b
mill|mill|\bmills?\b
gain control|steal|\bgain control of\b
copy|copy|\bcopy of\b
extra turn|extra_turn|\bextra turn\b
tap creatures|disable|\btap target creature\b|\bdoesn't untap\b
+1/+1 counters|stat_gain|\+1/\+1 counters?\b
-N/-N|stat_loss|\b-\d+/-\d+\b
tokens|summon|\bcreate [a-z0-9 ,/]{0,40}tokens?\b
life gain|heal|\byou gain \d+ life\b
destroy creatures|destroy|\bdestroy target creature\b
destroy all creatures|board_wipe|\bdestroy all creatures\b
exile|banish|\bexile target\b
sacrifice|sacrifice|\bsacrifice (a|an|another) \b
discard (opponent)|hand_disruption|\b(target|each) (player|opponent) discards\b
reanimation|revive|\breturn target creature card from your graveyard to the battlefield\b
tutor|tutor|\bsearch your library\b
damage to any target|damage|\bdeals? \d+ damage\b
must attack|forced_attack|\battacks each (combat|turn) if able\b
fight|attack_now|\bfights?\b
extra land and mana|resource_gain|\badd \{[wubrgc]\}|\bplay an additional land\b
flicker|blink|\bexile [a-z ]{0,30}, then return (it|that card) to the battlefield\b
taxes|cost_increase|\bcosts? \{\d\} more\b
# term: The colour pie sorts every mechanic as primary, secondary or tertiary in each colour; tertiary means it appears only occasionally (magic.wizards.com Mechanical Color Pie 2021).
```
