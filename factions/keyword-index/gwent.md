# Keywords of other games: Gwent
Part of `factions/keyword-index.md` (how to read it is there). Source: the library (`library/cards_db/input/gwent/keywords.jsonl`).

| game | keyword | what it does | the idea it gives this board (Claude's) |
|---|---|---|---|
| Gwent | Deploy | Acts when played. | Already this game's Place moment. |
| Gwent | Initiative | Acts if you haven't used a pressed ability this turn. | None: units have no abilities you press. |
| Gwent | Order | An ability the player presses, not on the turn it is placed. | None: units have no abilities you press. |
| Gwent | Melee | Works only while on the melee row. | A bonus while I'm in my front row. |
| Gwent | Drain | Damage that ignores armour, then boosts itself by the damage dealt. | When I strike, I gain +1 stat for each point of damage dealt, up to 2. |
| Gwent | Ranged | Works only while on the ranged row. | A bonus while I'm in my back row. |
| Gwent | Reveal | Shows a card to both players, then hides it again. | Show a card of the enemy's hand (a little knowledge for the player). |
| Gwent | Lineage | At game start, boosts itself by the number of one tribe in your deck. | None: tribes and game start. |
| Gwent | Timer | Counts down at each turn end; at 0 the ability happens. | None: timers are rare here. |
| Gwent | Spawn | Adds a card to the game. | Put a named unit with no keywords into a free cell. |
| Gwent | Zeal | A pressed ability can be used the turn the card is placed. | None: units have no abilities you press. |
| Gwent | Cooldown | Turns before a pressed ability can be used again. | None: units have no abilities you press. |
| Gwent | Adrenaline | Acts if you have a set number of cards or fewer in hand. | A bonus while you hold 2 cards or fewer (a deck that empties its hand). |
| Gwent | Summon | Moves to the board by itself (not played). | When a named thing happens, I go from your deck to a free cell of my lane (not placed from hand). |
| Gwent | Charge | How many times a pressed ability can be used. | None: units have no abilities you press. |
| Gwent | Cataclysm | At its owner's turn start, 3 damage split at random in a row. | None: random, at turn start. |
| Gwent | Heal | Restores power up to base. | Already this game's heal. |
| Gwent | Banish | Removes from the game; not destroyed. | Banish: the enemy leaves the board without dying, so its death effects don't happen. |
| Gwent | Doomed | Removed from the game once it leaves the board. | A made card that is gone, not sent to the discard pile, when it dies or leaves. |
| Gwent | Storm | At its owner's turn start, 1 damage to all units in a row. | None: acts at turn start. |
| Gwent | Veil | The unit can't gain other statuses. | Nothing can give me a mark or a lasting stat loss. |
| Gwent | Frost | At turn start, 2 damage to the strongest unit in a row. | None: acts at turn start. |
| Gwent | Fog | At turn start, 2 damage to the weakest unit in a row. | None: acts at turn start. |
| Gwent | Rain | At turn start, 1 damage to 2 random units in a row. | None: random, at turn start. |
| Gwent | Bloodthirst | Acts if a set number of enemy units are damaged. | A bonus while 2 or more enemies in my lane are damaged. |
| Gwent | Lock | Turns off a unit's abilities. | The enemy loses its keywords for good. |
| Gwent | Formation | Melee row: may press at once; ranged row: +1. | A Place bonus that differs by the row I'm placed in. |
| Gwent | Inspired | Acts if its power is above its base power. | A bonus while my strength is above my card's printed strength. |
| Gwent | Bleeding | Takes 1 damage at each of its turn ends, for some turns. | A lasting mark: the enemy takes 1 damage each time it attacks, until healed. |
| Gwent | Disloyal | Played on the enemy's side and spies there. | A unit placed in the enemy's camp that helps me (gives me his lane's supply). NEW RULE. |
| Gwent | Coin | A currency kept up to 9, halved between rounds, spent on fees. | Already this game's carry-over (kept supply, up to 5). |
| Gwent | Patience | At turn end, if not pressed, grows a value for the game. | None: units have no abilities you press. |
| Gwent | Deathwish | Acts when destroyed and sent to the graveyard. | Already this game's Death moment. |
| Gwent | Armor | Protects from damage; not part of power. | Armour points that take damage before defence and don't come back. |
| Gwent | Crew | Acts if between two units of one tribe. | A bonus while an ally is beside me on both sides in my row. |
| Gwent | Resupply | Cuts a cooldown when you play a card of one kind. | None: cooldowns. |
| Gwent | Vitality | Boosts the unit by 1 at its turn end, for some turns. | None: growth at turn end. |
| Gwent | Barricade | Acts if the unit has armour. | A bonus while I have armour left. |
| Gwent | Exposed | Acts when the unit loses its armour. | When my last armour point breaks, an effect happens. |
| Gwent | Grace | The first time its power reaches a number, acts. | When my strength reaches 5, an effect happens. |
| Gwent | Shield | Blocks the next damage dealt to the unit. | A guard that stops the next hit on me, kept until it is hit. |
| Gwent | Devotion | Acts if your deck has no neutral cards. | None: deckbuilding. |
| Gwent | Purify | Removes all statuses. | A spell removes all marks from my unit. |
| Gwent | Immunity | Can't be targeted by hand. | Spells and abilities can't target me. |
| Gwent | Consume | Destroys a unit and boosts itself by its power. | When I'm placed, the ally behind me dies and I gain its strength. |
| Gwent | Seize | Moves an enemy unit to the other row and makes it spy. | A spell moves an enemy unit into my camp for good. |
| Gwent | Thrive | Grows by 1 when you play a unit with more power. | When you place a unit with more strength than me in my lane, I gain +1 stat. |
| Gwent | Infused | A status that adds effects; losing it removes them. | None: a rule word. |
| Gwent | Dominance | Acts if you have the strongest unit on the board. | A bonus while I'm the strongest unit in my lane. |
| Gwent | Bonded | Acts if you have a copy of this card. | A bonus while a copy of my card is on the board. |
| Gwent | Resilience | Stays on the board at round end, once. | None: units stay on the board here. |
| Gwent | Deathblow | Acts if this card destroys a unit. | Already this game's "when I kill" moment. |
| Gwent | Ambush | Played face down, turns over when its condition is met. | A unit placed face down, turned over when the enemy does a named thing (attacks it). NEW RULE. |
| Gwent | Spring | Turns over a face-down trap. | None: traps are a card set of their own. |
| Gwent | Discard | Moves a card from hand to graveyard. | Already this game's discard. |
| Gwent | Veteran | Base power +1 at the start of rounds 2 and 3. | None: growth at round start. |
| Gwent | Berserk | Acts when power drops to a number or less. | When I'm hit and my defence falls to 1, an effect happens. |
| Gwent | Echo | At round start, moves from graveyard to the top of the deck, and is doomed. | None: acts at round start. |
| Gwent | Conspiracy | Acts if the target spies. | None: spies are a rule of their own. |
| Gwent | Flanking | A bonus when next to exactly one card. | A bonus while exactly one ally is adjacent to me. |
| Gwent | Create | Make one of 3 random cards. | None: random. |
| Gwent | Poison | Two poisons kill the unit. | A mark: a unit with two of them dies. |
| Gwent | Predator | Targets only units with less power than itself. | None: a way to pick targets. |
| Gwent | Symbiosis | Playing a card of a kind spawns a unit at random. | None: random and tribal. |
| Gwent | Might | Acts if you have a unit of 10+ on each row. | None: too narrow. |
| Gwent | Duel | Two units take turns dealing damage until one dies. | A spell: my unit and an enemy strike each other in turn until one dies. |
| Gwent | Harmony | Grows when you play a unit of a new tribe. | None: tribes. |
| Gwent | Dragon's Dream | At turn start after a timer, 3 damage to a row. | None: a timer at turn start. |
| Gwent | Blood Moon | At turn start, bleeding on a random unit. | None: random. |
| Gwent | Assimilate | Grows when you play a card not from your deck. | When you play a card that a card made, I gain +1 stat. |
| Gwent | Tribute | When played, may spend coins to set off the ability. | When I'm placed, you may spend 2 carry-over for a bonus. |
| Gwent | Profit | Gain coins when played. | When I'm placed, your carry-over gains 1, up to 5. |
| Gwent | Fee | Spend coins to set off the ability. | None: units have no abilities you press. |
| Gwent | Bounty | When this unit dies, the enemy gains coins. | A drawback: when I die, the enemy's carry-over gains 2. |
| Gwent | Intimidate | Grows when you play a card of one kind. | None: card kinds that split the deck. |
| Gwent | Insanity | Damages itself to pay a fee. | Pay for an effect with my defence instead of supply. |
| Gwent | Hoard | Acts if you have a number of coins or more. | A bonus while your carry-over is full (5). |
| Gwent | Defender | The enemy can't target other cards in its row. | Enemies can't target the allies beside me in my row. |
| Gwent | Rupture | At the owner's turn end, damage equal to base power, then gone. | A mark that deals the enemy's own strength to it after his next action. |
| Gwent | Clash | Two units damage each other by their power at once. | A fight: my unit and an enemy strike each other. |
| Gwent | Sabbath | Acts if one row has 25 or more points. | None: too narrow. |
| Gwent | Vice | Acts after spending a set number of coins. | When your carry-over is spent, I gain +1 stat (a change of round: not for keywords). |
| Gwent | Counter | Counts down when a condition happens. | None: counters. |
| Gwent | Reset | Restores a unit to its base power. | A spell sets an enemy's stats back to its card (its gains are gone). |
| Gwent | Spying | Played on the enemy's side but helps its owner. | A unit placed in the enemy's camp that helps me. NEW RULE. |
