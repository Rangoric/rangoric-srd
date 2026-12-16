---
tags: [overview]
---

# Card Frontmatter

How a note says what game cards it defines. The games read only a note's `cards` key and its top-level `decks` ([[#Top-level decks]]); everything else in its frontmatter (`srd-type`, `tags`, `status`, ...) is for Obsidian and the website. So tidying a note for Obsidian or the website can't break a character, and the other way round.

Any note can carry `cards`, and a note can define several cards (Bull's Armor has a +2 and a +4 version). A note without `cards` has no way into the Shared Core or the other games.

A query card works out a number, such as a character's Strength modifier, from steps; the games change a card's values in play, the values its template lets them set (`settable-values`), without changing its template.

## Shape

`cards` is a list of card templates:

```yaml
---
srd-type: "magic-item" # Obsidian and website data
tags: [item, armor-ability]
cards:
  - id: bulls-armor-2 # required: what saved characters store
    name: "Bull's Armor +2" # optional: defaults to the note's file name
    tags: [armor-ability, buff] # optional: tags from the Tag Register
    on: Strength # every other key is a card value
    type: enhancement
    magnitude: 2
  - id: bulls-armor-4
    name: "Bull's Armor +4"
    on: Strength
    type: enhancement
    magnitude: 4
---
```

A container, and an item whose bonuses are cards inside it. A template is a snapshot of the item as it starts: in play a belt is a belt card with its bonus cards added to it, and the template hands over one already built. Adding a card to a character adds its whole tree, every starting card at every depth, at once.

```yaml
cards:
  - id: backpack
    weight: 20 # 2 lb
    cost: 200 # 2 gp
    decks:
      - id: inventory
        name: Inventory
        capacity: # missing: only its starting cards; a number or unlimited: any card; 0 holds nothing; rows: by tag
          - tag: item
            value: 10
        cards: [rope-hemp] # starts with a card defined elsewhere, by id

  - id: belt-of-physical-might-str-con-2
    name: "Belt of Physical Might (Str, Con +2)"
    weight: 10
    cost: 1000000
    decks:
      - id: bonuses
        cards: # starting cards written inline
          - id: belt-of-physical-might-str-con-2-strength
            on: Strength
            type: enhancement
            magnitude: 2
          - id: belt-of-physical-might-str-con-2-constitution
            on: Constitution
            type: enhancement
            magnitude: 2
```

## Rules

- **Plural keys hold lists** (`cards`, `tags`, `decks`, `effects`, `steps`, `find`, `prerequisites`, `target-prerequisites`, `scalars`, `params`); every other key holds one value, except `query-params`, a map on a prerequisite or a `-query` step (below), and an `add-card` step's `scalars`, a map ([[#Actions]]). Only `tags`, `decks`, `effects`, `steps`, `find`, `prerequisites`, `target-prerequisites`, `scalars`, `params`, a deck's `cards`, a deck's `capacity` rows, a step's `best-of` and `sum-of`, a `-value` step's target, `count-cards-by-tags`, `count-uses-by-tags`, `count-size-by-tags`, `cards-by-tags` and `count-subject-tags`, and `damage-types` and `for-tags` (on a card or an effect), `conditional-when-tags` (on an effect), `creature-subtype` (on an ancestry card), and `pick-tags` and `settable-values` (on a card) may be lists. Items of `damage-types`, `for-tags`, `conditional-when-tags`, `creature-subtype`, `pick-tags` and `settable-values` are words (text without spaces, not a number), and one word may be written without a list (`damage-types: fire`); anything else, such as `damage-types: bludgeoning or piercing`, is `unsupported_value` on a card (`bad_pick` for `pick-tags`, `bad_settable` for `settable-values`) and `bad_effects` on an effect.
- **`id`**: lowercase letters, digits and `-`, unique across the whole SRD. Saved characters store it, so it stays the same when a note is renamed or moved. Every card needs one, inline starting cards too, so a saved character's ids don't move when a deck's cards are added to or reordered; an inline card without one is `missing_id`, and the card holding it is skipped. By convention, an inline card's id starts with its top card's: `belt-of-physical-might-str-con-2-strength`.
- **`name`**: optional; defaults to the note's file name.
- **`tags`**: optional list, from the [[Tag Register]], which card tags share with note tags: a name means the same thing on a card as on a note (a `feat` card is a feat).
- **Tags match exactly**, case and spelling: `held` and `Held` are different tags.
- **`effects`**: optional list of maps, one per thing the card does: a bonus (`on` or `of`, `type`, `magnitude`), a limit (`on`, `limit`, `to`), a raise to limits (`on`, `limit`, `raise`, optional `raise-tags`) or an override (`override`, see `overrides` below). A card with one effect may write it at the top level instead, but not both: any of `on`, `of`, `type`, `magnitude`, `limit`, `to`, `raise`, `raise-tags`, `for`, `for-tags`, `for-query`, `conditional-when-tags`, `conditional-when-card`, `conditional-when-query`, `conditional-minimum` or `override` at the top level beside `effects` is `bad_effects`. Changing a card's values in play overrides only the top-level form. An effect may add dice instead of a `magnitude` (`die-count`, `die-sides`, optional `damage-types`), or on `Base Damage` give an attack's base dice when they are more, and `for`, `for-tags` or `for-query` makes it count only for some attacks ([[#Weapons]]). `conditional-when-tags` (a tag or a list) makes an effect count only while the character holds a card, among those queries see, with all of those tags: Greater Rage's higher morale bonus counts only while a `raging` card is there ([[#States and rounds]]). `conditional-when-card: <card id>` makes an effect count only while the character holds a card, among those queries see, made from that card or with that `counts-as` (the match `for: <card id>` makes on an attack), and `conditional-when-card: pick` only while it holds the card's own pick (nothing while it has none; the card needs `pick-tags`, its own or its base's, else it is `bad_effects`): Armor Focus's +1 `Armor` counts only while the suit it picked is worn, not while it is carried. Unlike `for: pick`, it counts in every query, about an attack or not, and on every kind of effect. With `conditional-minimum: N` beside it, the effect counts only while the character holds N or more such cards, by the same match: Skill Focus's +6 is `conditional-when-card: pick`, `conditional-minimum: 10`, counting from the 10th rank card of the picked skill. There N is a whole number from 1 up. A value that isn't one card id or `pick` is `bad_effects`; a card id naming no card is `unknown_template`, and that effect never counts. `conditional-when-query: <query card id>` makes an effect count only while that number query, asked of the character, answers `conditional-minimum` (a whole number; 1 when left out) or more: Armor Skin's full speed in medium armor is `conditional-when-query: query-vigilante-level`, `conditional-minimum: 8` ("at 8th level"), and a class option's level is its class's level query. It works on every kind of effect (bonuses, limits, raises, dice, `Base Damage`, overrides). It is asked of the character, never about the attack being worked out (that is `for-query`), with the same cards left out as the query reading the effect; it is checked after `for`, `for-tags`, `for-query`, `conditional-when-tags` and `conditional-when-card`, and an effect with more than one conditional key must meet each. Two conditions on different cards are one query card multiplying their answers (Heavy Training's `query-heavy-training-armor-skin`: vigilante level times holding Armor Skin), and "while not" is a query answering 0 or 1 (`query-no-heavy-armor`). A number that rises with level is one effect per step, each waiting for the level it starts at (Shadow's Speed: +10 feet, and +10 more from 10th). `on: pick` (or `of: pick`) on an effect of a card that takes a pick adds to the value its pick names: the picked card's own top-level `on`, as every skill rank card writes it, so Skill Focus picking `stealth-rank` adds its +3 to `Stealth`, and picking `background-cook-rank` to `Background (cook)` alone. With no pick, or a pick whose card writes `effects`, has no `on` or writes `on: pick` itself, the effect counts nowhere. It is a bonus only: `on: pick` with `limit`, `raise`, `raise-tags`, dice or `override`, beside `for-query` or `conditional-when-query`, or on a card with no `pick-tags` (its own or its base's) is `bad_effects`. A `conditional-when-query` that isn't a card id, or a `conditional-minimum` that isn't a whole number, stands without `conditional-when-query` or `conditional-when-card`, is below 1 beside `conditional-when-card`, or stands beside both, is `bad_effects`; one naming no usable query card is `unknown_query`, a list query `bad_step`, one taking `params` `missing_param`: the card loads and that effect never counts. A query that reads the effect, through its own steps or any it reads, is `query_cycle`, as for `for-query` ([[#Weapons]]).
- **`steps`**: a query card's list of steps, each a map with one key naming its action and where its number comes from:
  - `add`, `subtract`, `multiply` or `divide` a whole number (`add: 10`);
  - the same with `-query` and a query card's id (`add-query: query-dexterity`);
  - the same with `-value` and a target, plus `best-of` or `sum-of` lists of bonus types (`add-value: Strength`). The target may be a list, read as one pool: a `best-of` type counts once across all of them and every `sum-of` bonus on any of them adds, so `query-cmd-bonuses` (`add-value: [CMD, AC]`, with `deflection` in its `best-of`) counts the better of a deflection bonus to CMD and one to AC. Its items are target names, each listed once, never a `$` param or a number; an empty list, or one that breaks this, is `bad_step`. Because CMD reads AC's listed bonuses and penalties this way, a rule giving one "to AC and CMD" writes it on `AC` only, or it counts twice;
  - a clamp, `at-most` or `at-least` a whole number;
  - the same four actions with `-scalar` and one of the character's scalars (`subtract-scalar: damage`); inside `within`, the scalar of that id on the cards the list found, added together (the rounds on a Raging card); a step naming a scalar the character (or no found card) has is skipped and says so;
  - a count of cards on the character, which always adds: `count-cards-by-tags` (a tag or a list; a card counts when it has all of them) or `count-cards-by-template` (a card id); or `count-uses-by-tags` (a tag or a list, as `count-cards-by-tags`), which adds each such card's `uses` (1 unless it says otherwise) instead of 1, so `count-uses-by-tags: held` is the hands the held cards take, a bastard sword held two-handed 2; or `count-size-by-tags` (a tag or a list, as `count-cards-by-tags`), which adds each such card's `size` as steps from Medium (`small` −1, `large` 1; a card writing no `size` adds 0), so `count-size-by-tags: ancestry` is the character's size (`query-size-steps`, Medium with no ancestry);
  - in a query about an attack ([[#Weapons]]): the same six actions (the four, `at-most` and `at-least`) with `-subject` and a value key, reading the attack card's whole-number value, else its weapon's (`at-most-subject: strength-rating`), except `size`, read from the weapon card only (as its dice step) as steps from Medium, and Medium (0) when it writes none (`subtract-subject: size`); and `count-subject-tags` (a tag or a list), which adds 1 when the attack and its weapon have all of them between them (the attack's damage types count as tags, [[#Weapons]]). Without an attack, or when neither card has the value, the step is skipped and says so.

  A `-query` step may pass values to the query it reads in a `query-params` map, written as a block under the step (see `params`).

- **`find`**: a list query card's list of items, in place of `steps`: the card answers with cards, not a number. Each item is a map with one key: `cards-by-tags` (a tag or a list; a card is found when it has all of them) or `cards-by-template` (a card id), either of which may read a `$` param. Every card on the character that an item matches is found once, in order, walking the character's decks and the cards inside them. The answer's number is how many cards were found, so a `-query` step or a prerequisite's `count` reads a list query like any other. Found cards come back in groups, one per card they were built on: a card's nearest `base`, else its own id, named by that card's `name`. So Fighter and Bard level cards built on a Fighter and a Bard base show as "Fighter: 5, Bard: 2", and a monster's levels show under its own base, not its type's. So write every class level and monster level card on a base. A query card with both `steps` and `find` is `unknown_key`, one with neither is `no_steps`. A `find` that isn't a list of maps is `bad_steps` and skips the card; an item with an unknown key or a bad value is `bad_step`.
- **`include-carried`**: on a list query, `true` to find cards that don't apply to their owner too (inside a card with `applies-to-parent: false`, such as a carried Inventory); `false` or left out finds only the cards queries see. On a number query, or with any other value, it is `bad_step`.
- **`within`**: on a number query, the id of a list query: the steps then see only the cards that list found and everything inside them, carried cards included, each card once even when found cards sit inside each other (the weight of what is in the Inventory). Query steps inside it read the same narrowed view. `within` naming no usable query card is `unknown_query`, a number query `not_a_list`, and a list that takes `params` `bad_step`; on a list query it is `bad_step`. A list query can't be an override or be overridden (`bad_override`).
- **`params`**: on a query card, the list of values it takes, each named by the same rule as card ids and listed once (`params: [id]`). A step reads one as `$` and its name in place of its value (`count-cards-by-template: $id`, `add: $bonus`), and an item of a `count-cards-by-tags`, `count-uses-by-tags`, `count-size-by-tags` or `count-subject-tags` list may be one too. A `-query` step's query id can't be a param, and `best-of` and `sum-of` items stay fixed. Whoever asks the query, a prerequisite or another query's `-query` step, passes a value for every param in `query-params`, a whole number or text; inside a query card that takes params, a value `$name` passes its own on. There are no defaults. `params` on a card not tagged `query`, or a bad or repeated name, is `bad_params`; a `$name` the card doesn't take is `bad_step`. Each use is checked against every step the value reaches: a name the query doesn't take is `unknown_param`, a param left out `missing_param`, a value a step can't use (text for a number, 0 to divide by) `bad_param`, and a card id naming no card `unknown_template`. A `-query` step with such a problem skips its query card, and every query reading it; a prerequisite with one is reported and never met. A scalar's `max`, `attack-query`, `damage-query`, `defense`, a limit's `limit` and a sheet row can't pass values, so naming a query that takes params from one is `missing_param`. `query-card-by-id` (in [[rangoric-srd/rules/Basics|Basics]]) counts the cards made from the `id` it is passed.
- **`prerequisites`**: optional list of maps, what a character must meet before the card can be added, or moved from where queries don't see it (a carried deck) into where they do; the cards moving in together count for each other, but a card never counts for itself. Each has `query` (a query card's id), the values it passes in `query-params` when the query takes `params`, and exactly one of `minimum` (the answer is at least the number), `maximum` (at most) or `count` (at least that many cards fit the query), all inclusive whole numbers; every entry must hold. A badly shaped entry is `bad_prerequisites` and skips the card; a `query` naming no usable query card is reported with the query card problems (`unknown_query`), and the card can never be added. A query card a card's prerequisites use can sit in the same note. On a card that takes a pick (`pick-tags`, its own or its `base`'s), an entry may say `about: pick`: its query is asked about the card's pick, as about an attack with that weapon, so "proficiency with the selected weapon" is `query-weapon-proficient` with `about: pick`. The pick need not be on the character: the picked card and the attack cards its `attacks` deck starts with are built off it, the query is asked about each attack, and the entry holds when it holds for any one (proficient with the bastard sword two-handed is proficient with the bastard sword). Effects on the character with `for`, `for: pick`, `for-tags` or `for-query` count as for a held weapon, so a feat that writes a value `for: pick` (Weapon Focus's `Weapon Focus`) can be asked about by another feat's pick; the card itself never counts for its own entry. With no pick yet the entry waits (it holds; the check comes when the pick is set), and a pick the card couldn't take never holds. `about: <card id>` asks the same about a card the SRD names, built the same way, on any card but a query card: Fencing Grace's "Weapon Focus (rapier)" is `query-weapon-focus` with `about: rapier`. One naming no card, or an `abstract` one, is reported (`unknown_template`) and never met. `about` that is neither `pick` nor a card id, `about: pick` on a card with no `pick-tags`, any `about` on a query card or in an action step's prerequisites is `bad_prerequisites`. An entry may say `as-of: <deck id>`, meaning what it means on a capacity row ([[#Equipped and carried]], As of its place): asked as the character was when the card took its place, so every level card asks for exactly N − 1 levels `as-of: levels` and stays met once later levels follow. A card being added, or moved, is asked from where it lands: a class level put into an earlier level's slot is asked as of that level, and a move that leaves a held card's `as-of` entries unmet, where they were met before, is refused, unless the card no longer counts after the move (carried away, as a ready-made card put back in a pack). `as-of` that isn't a deck id, or one beside `about`, on a query card or in an action step's prerequisites is `bad_prerequisites`; one naming a deck no card has is `unknown_deck`, and the entry is asked live. "Has this card" is `query-card-by-id`, passed the card's id:

  ```yaml
  - id: cleave
    tags: [feat, fighter-bonus, unique]
    prerequisites:
      - query: query-strength
        minimum: 13
      - query: query-card-by-id
        query-params:
          id: power-attack
        count: 1
  ```

  Weapon Focus asks about its pick:

  ```yaml
  - id: weapon-focus
    tags: [feat, fighter-bonus, unique]
    pick-tags: [weapon]
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
      - query: query-base-attack-bonus
        minimum: 1
  ```

- **`unique`** (a tag): a character has at most one card made from the template among the cards queries see; a carried copy (in an inventory or a backpack, see `applies-to-parent`) doesn't count. Adding or moving a card that would make a second one count is refused, as a starting card too. Level cards are unique; a feat that can be taken again leaves the tag off. A card whose own starting cards would give two that count is `repeated_unique`. On a card that takes a pick, `unique` means one card per pick: a second card of the template is refused only with the same pick, or with a pick whose card `counts-as` one already picked (Weapon Focus (composite longbow) after Weapon Focus (longbow); the other order is allowed, since the composite pick doesn't cover the plain longbow; an attack card's own `counts-as` doesn't count). So "you can take this feat again for a new weapon" is `unique` with `pick-tags`. A card with no pick conflicts with none, starting copies included, and a Change that sets the pick is refused the same way.
- **`abstract`** (a tag): the card can only be the `base` of another card, such as a class's level 0. It never loads as a card of its own: a character can't hold one, an editor never offers one, and a deck listing one, by id or inline, is `abstract_card`. A card built on it doesn't take the tag.
- **`pick-tags`**: a tag or a list of tags: the card takes a pick, one other card that has every one of these tags, or that has them together with one of the attack cards its `attacks` deck starts with (Weapon Mastery's `pick-tags: [weapon]` picks one weapon; Exotic Weapon Proficiency's `[weapon, exotic]` picks the bastard sword, `exotic` on its one-handed attack). A pick need not be a weapon: Bonus Language's `pick-tags: [language]` picks a language card, and a picked card with no `attacks` deck is asked about as itself, so `count-subject-tags` and effects `for` it read the language. The pick is the card's own `pick` value, the picked card's id, set on the character when the card is added or later by a Change (how a starting card, such as a class feature, gets its pick), never in the SRD; one naming no card, a card without every tag, or an `abstract` one is refused (`bad_pick`), as is a pick on a card with no `pick-tags`. A Change that sets the pick also checks the card's prerequisites `about: pick` against it (its other prerequisites aren't checked again) and `unique`. A card with no pick yet does nothing. Its effects say `for: pick` to count only for attacks with the picked weapon ([[#Weapons]]), `conditional-when-card: pick` to count only while the character holds the picked card (Armor Focus's bonus while its suit is worn; `effects` above), or `on: pick` to add to the value the picked card names (Skill Focus's bonus on the picked skill; `effects` above). A badly shaped `pick-tags`, or a `pick` written in the SRD, is `bad_pick` and skips the card. A fixed weapon is `for: <card id>` instead.
- **`settable-values`**: a value key or a list of them: the values an Add's `values` or a Change's `set` may write on a card made from the template, over the template's. A card whose template lists none takes no values from events: every value on it is the SRD's, so a file can't hold Effortless Armor at more than its tier's magnitude or a buff at a bigger bonus. The cards a player fills in list theirs: an ability score `settable-values: [magnitude]` (the rolled or bought score), a weapon with attack values `[size]` (the size it was made for), a composite bow `[size, strength-rating, cost]`, a weapon with grips, or a held weapon whose effort shifts with its wielder's size, `[size, uses]` (the grip or the hands it is held in, [[#Weapons]]). A key listed need not be written on the card: a weapon writes no `size` (medium by default). An Add or Change setting any other key is refused (`not_settable`), and replay flags it; unsetting a value is always allowed, since it only brings the template's back. `pick` is never listed: a card takes a pick when it has `pick-tags`. A list that isn't words, or that names `pick`, a key the template holds rather than its values (`id`, `name`, `base`, `tags`, `decks`, `effects`, `steps`, `find`, `do`, `apply`, `recoil`, `each-round`, `ends-with`, `prerequisites`, `scalars`, `params`, `applies-to-parent`, `pick-tags`, `settable-values`), or a top-level effect key (`on`, `of`, `type`, `magnitude`, ...) on a card whose built template lists `effects` (an event's value would never reach them), is `bad_settable` and skips the card.

- **`overrides`**: on a query card, the id of a shared query it stands in for. A card on a character switches it on with an effect `override: <its id>`, which counts like any effect (not while carried, and with `for`, `for-tags` or `for-query` only for the attacks it matches). The override's own `prerequisites` must also hold, checked each time the shared query is asked, not only when a card is added. Asking the shared query then gives the highest of its own answer and every override's that is switched on and met; a tie with the shared answer keeps the shared answer, so an override only ever raises a value; two tied overrides give the same answer, and the breakdown names the one whose card comes first on the character. `prerequisites` on a query card are read only on an override; on any other query card they are never checked. Build an override from the existing parts with `add-query` steps, never from the query it overrides: an override reading its own shared query, directly or through other queries or its prerequisites, is `query_cycle`. An override takes exactly the same `params` as the query it overrides and runs with the values that query was asked with; its prerequisites may pass them on with `$name`. An empty `overrides`, or one that isn't text, is `bad_override`; one naming no usable query card is `unknown_query`, and one naming another override or taking other `params` is `bad_override`; each skips the card. An `override` effect naming a card without `overrides`, or beside bonus or limit keys in the same effect, is `bad_override`; the card loads, and that effect does nothing:

  ```yaml
  - id: unarmored-defense
    override: query-ac-unarmored-defense
  - id: query-ac-unarmored-defense
    name: "Unarmored Defense AC"
    tags: [query]
    overrides: query-ac
    prerequisites:
      - query: query-armor-worn
        maximum: 0
    steps:
      - add-value: AC
        best-of: [base, natural-armor, deflection, insight, luck, morale, profane, sacred]
        sum-of: [circumstance, dodge, untyped, penalty]
      - add-query: query-dexterity-modifier
      - add-query: query-size-modifier
      - add-query: query-wisdom-bonus
      - add-query: query-dodge-in-light-or-no-armor
  ```

- **`scalars`**: optional list of maps, the numbers every card made from the template keeps track of in play (charges, uses spent, coins). They change in play on their own, not through the card's values. Each has `id` (the same rule as card ids, unique in the list), optional `start` (a whole number, default 0) and optional `max` (a query card's id: spending counts up toward its answer instead of down to 0). A card's `max` is asked about the card holding the scalar, as a query about an attack is asked about the attack ([[#Weapons]]), so an effect `for: pick` (or `for: <card id>`) counts toward that one card's `max` and no other's: Extra Channel's four uses go to the channel energy it picked, though every class's uses query reads the same `Channel Energy Uses`. A character's own scalars ask their `max` of the whole character, where such an effect never counts. A bad entry is `bad_scalars` and skips the card; a `max` naming no usable query card is reported with the query card problems (`unknown_query`). Adding a card may start a declared scalar at another value (a wand found with 37 charges). A character's own scalars are those of the card it is built from (see A character's card below), `max` included, each at its `start` unless the character's creation sets another:

  ```yaml
  - id: wand-of-cure-light-wounds
    tags: [item, magic-item, held]
    scalars:
      - id: charges
        start: 50
  - id: pearl-of-power-1
    tags: [item, magic-item, slotless]
    on: Pearl of Power Uses # its effect gives the uses per day
    type: base
    magnitude: 1
    scalars:
      - id: uses-spent
        max: query-pearl-of-power-uses
  - id: coin-purse # one scalar per coin; gems are cards
    scalars:
      - id: cp
      - id: sp
      - id: gp
      - id: pp
  ```

- **`decks`**: optional list; each entry is a deck written out or the id of a top-level deck ([[#Top-level decks]]). A deck written out has `id` (required, the same rule as card ids), `name` (defaults to the id), `capacity` (a whole number from 0, `unlimited`, or a list of `tag` and `value` rows, each with an optional `as-of`; see [[#Equipped and carried]]) and `cards`. Nothing else. A card can't have two decks with the same id, written or named (`bad_decks`).
- **What a deck takes** is said by its `capacity` ([[#Equipped and carried]]). A deck with no `capacity` is **closed**: it holds only its starting cards (`cards`), and an Add or a move into it is refused (`not_accepted`), except a card made from one of its starting cards' templates while it holds fewer of that template than it starts with (one put back after it was taken out). A deck with id `buffs` or `penalties` is never closed: written or not, it takes any card. A deck with rows takes only cards with one of its tags, and a tag at `value: unlimited` takes any number. A number or `unlimited` with no rows takes any card, up to the number; write it only for a deck meant to take anything. The decks of the card a character is built from say, the same way, what each character deck takes.
- **A character's card**: a character is built from one card, named when it is created: that card's decks, with their starting cards, and its scalars become the character's own. A card tagged `new-character` is the shell any character or monster is built on, and what an editor offers for a new character.
- **A deck's `cards`**: each entry is either an inline card (a map, with the same keys as any card) or the id of a card defined elsewhere. A card can't end up inside itself, and a deck can't start with more cards than its capacity, nor with cards its tag limits would refuse (none of its tags, or a tag over its value; a row naming a query checks the tag only, see [[#Equipped and carried]]); both are `over_capacity`.
- **`base`**: optional, one card id. The card is built on that card and writes only what it adds; the full card is built when the SRD loads, and a character only ever sees the built card. The base may sit in any note, and may have a `base` itself, up to 32 bases deep (`too_deep`). A `base` naming no card, or a card that was skipped, is `unknown_card`; a chain that leads back to itself, a card on itself included, is `card_cycle` for every card on it. Building only adds, never removes; a card that needs less builds on a smaller base. The built card keeps its own `id` and line, and takes:
  - `name`, `applies-to-parent` and every single value (`magnitude`, `weight`, `uses`, `damage-types`, `for-tags`, `pick-tags`): the card's where it writes one, else the base's. An unwritten `name` is the base's, not the note's file name.
  - `tags`: the base's, then the card's own not already there. A base's `new-character` and `abstract` tags are never carried over.
  - `settable-values`: the base's, then the card's own, as `tags`: a card built on a base takes what the base takes.
  - `prerequisites`: the base's, then the card's, with their `query-params`.
  - `scalars`: merged by id. A new id is added; for an id the base has, each key the card writes (`start`, `max`) replaces the base's.
  - `do`, `apply`, `recoil`, `target-prerequisites` and `each-round`: each the card's, when it writes it, replacing the base's whole list; else the base's ([[#Actions]], [[#States and rounds]]). `ends-with` is a single value like any other.
  - `steps`, `find` and `params`: the card's, when it writes any, replace the base's whole list; else the base's. A card writing `steps` or `find` replaces both, and drops the base's `include-carried` or `within` that its own kind can't take unless it writes it.
  - effects: when neither writes `effects`, the top-level effect keys are single values like any other. When the card writes `effects`, the built list is the base's entries, then the card's, and a base's top-level effect becomes its first entry. Top-level effect keys on a card whose base lists `effects` are `bad_effects`.
  - `decks`: merged by id. A deck with a new id is added after the base's. A deck written out with the id of one on the base adds to it, in its place: its `cards` go after the base deck's (so the base's starting cards keep their ids on a character), and a `name` or `capacity` it writes replaces the base deck's, except that `capacity` rows merge by tag (a row for a tag the deck has replaces that row's `value`, a new tag adds a row, the rest stay). A number or `unlimited` replaces rows, and rows replace a number. This works on a deck the base got from a top-level deck too ([[#Top-level decks]]). Naming by id a top-level deck the base already has is `bad_decks`: write the deck out to add to it. A deck that writes no `capacity` keeps its base deck's, closed included.

  The checks on a whole card (`params`, `uses`, attacks, actions, effects) run on the built card, and their messages say which base it was built on:

  ```yaml
  - id: bulls-armor-2
    name: "Bull's Armor +2"
    on: Strength
    type: enhancement
    magnitude: 2
  - id: bulls-armor-4 # Strength +4
    base: bulls-armor-2
    name: "Bull's Armor +4"
    magnitude: 4
  - id: bulls-armor-str-con-2 # Strength +2 and Constitution +2
    base: bulls-armor-2
    name: "Bull's Armor (Str, Con +2)"
    effects:
      - on: Constitution
        type: enhancement
        magnitude: 2
  - id: fighter-level-0
    name: Fighter
    tags: [abstract] # a base only
    decks: [fighter-features, fighter-bonus-feat] # top-level decks
  - id: fighter-level-3
    base: fighter-level-0
    name: Fighter 3
    decks:
      - id: fighter-features # added to the base's deck
        cards: [fighter-armor-training-1]
      - id: fighter-bonus-feat # one more bonus feat
        capacity:
          - tag: fighter-bonus
            value: 2
  ```

- **Nesting limits**: inline cards can go 3 levels below the top card (a chain 4 cards tall), because each level adds four levels of YAML and the parser stops at 16; a deeper chain makes the whole note fail to load; `rangoric-cli cards` and `rangoric-cli srd` name it. Cards named by id can nest up to 16 deep, so use ids for anything deeper.
- **Size limit**: a card and all its starting cards, at every depth, counted once for each place they appear, can be at most 1,024 cards (a card listed 4 times in a deck, 5 levels down, is already 1,365). A card over it is skipped with `too_many_cards`, since adding it makes the whole tree.
- **Values are whole numbers or text.** Write numbers without quotes; a quoted number stays text. **No decimals**: use a whole number in the key's unit ([[#Keys and units]]).
- **Hard to break**: a card with a problem is skipped and reported, together with the card that holds it as a starting card (so a belt never loads half built) and every card built on it. The rest still load.

### Top-level decks

A deck several cards share, such as the bonus feat slot each Fighter level has, is written once in a note's top-level `decks` list, beside `cards`, and each card names it by id in its own `decks`:

```yaml
decks:
  - id: fighter-bonus-feat
    name: Fighter Bonus Feat
    capacity:
      - tag: fighter-bonus
        value: 1
cards:
  - id: fighter-level-1
    decks: [fighter-bonus-feat] # a top-level deck, by id
  - id: fighter-level-2
    decks:
      - fighter-bonus-feat
      - id: notes # a deck written out, as usual
        capacity: 3
```

- **Same keys**: a top-level deck takes exactly the keys a deck written in a card takes, and its inline cards need ids like any card.
- **SRD-wide ids**: a top-level deck's id is unique across the SRD, like a card id, and a card in any note can name it. A second top-level deck with the same id is `duplicate_deck` (the first by note path wins). A deck written inside a card can't use a top-level deck's id either (`duplicate_deck`), unless the card has a `base` that has that deck: then it adds to it ([[#Rules]], `base`). Other written decks keep their own ids, so two cards can both have a `contents` deck.
- **Naming one**: a card that names a top-level deck gets that deck exactly as if it were written inside it, and each card made from it gets its own empty copy. A name no top-level deck has is `unknown_deck`, and the card is skipped.
- **Checked once**: a top-level deck is checked on its own, even when no card names it yet. One with a problem (over capacity, an unknown card, a bad key) is reported once, with "deck `<id>`:" in front, and every card naming it is skipped with `unknown_deck`. A deck a card on a `base` adds to is checked again on that card, and a problem there is reported on that card.
- A note's top-level `decks` that isn't a list is `decks_not_list`. Because the games read it, no note uses `decks` for anything else (vehicles say `vehicle-decks`).

### Equipped and carried

A card whose purpose is to hold other cards is tagged `container` (Basic Equipment, Inventory; a backpack, which is also an `item`). One that only holds things (an inventory, a backpack) says `applies-to-parent: false` (`true` or `false`, default `true`; anything else is `bad_applies`). Queries see neither it nor anything inside it: carried gear adds no bonuses, limits nothing and isn't counted until it is moved into a deck that applies.

Slots are tags, not decks: a deck's `capacity` may be a list of rows, each a `tag` and a `value`: a whole number from 0, `unlimited` (no limit, but the tag still lets a card in) or a query card's id (below). A `value` of 0 holds none of that tag. Such a deck takes only cards with at least one of its tags, and each card takes its `uses` (1 unless it says otherwise) of every listed tag it has, so a card with two slot tags uses both. An item has one way to be worn. A slot that takes either of two kinds gives both kinds a shared tag and holds that tag (a deck that holds one weapon or one shield, of either, has a row for a tag both carry). A bad row is `bad_capacity`.

```yaml
- id: basic-equipment
  name: Basic Equipment
  tags: [container]
  decks:
    - id: equipped
      name: Equipped
      capacity:
        - tag: held
          value: 2
        - tag: ring
          value: 2
        - tag: slotless
          value: unlimited
- id: inventory
  name: Inventory
  tags: [container]
  applies-to-parent: false
  decks:
    - id: carried
      name: Carried
- id: greatsword
  tags: [item, weapon, held]
  uses: 2
```

A row's `value` may name a query card instead of a number, so the room grows with the character (a class level's skill points card holds as many ranks as its query answers, 2 + Int modifier and at least 1, as of the level it was taken):

```yaml
- id: skill-points-2
  decks:
    - id: skills
      capacity:
        - tag: skill-rank
          value: query-skill-points-2
          as-of: levels
- id: query-skill-points-2
  tags: [query]
  steps:
    - add: 2
    - add-query: query-skill-point-intelligence-modifier
    - at-least: 1
```

- **Asked live**: the query is asked for the character each time a card is added, moved in or changed, so more room comes as soon as the answer rises. An answer of 0 or below holds none of that tag. A query card that takes `params` can't be used, since a row has nowhere to pass them (`missing_param`), and a `value` naming no usable query card is `unknown_query`; either way the deck takes none of that tag.
- **As of its place** (`as-of`, a deck id): the query is asked of the character as she was when the deck's holder joined that deck. Going up from the card holding the deck, the first card that sits in a deck with that id is the anchor (for `as-of: levels`, the Character Level the class level sits in); the cards after it in that deck, and everything in them, are left out, so a later level's ability score increase doesn't reach back. A deck under no such card (a skill points card carried loose, or on a monster) is asked live. `as-of` goes only on a row whose `value` is a query card, never naming the row's own deck (`bad_capacity`); one naming a deck no card has is `unknown_deck`, and the row is asked live. A card on a `base` that writes a row for the same tag replaces the whole row, `as-of` included.
- **Over is reported, not refused**: a deck left over its room when the answer falls (a buff ends) keeps its cards, and the sheet shows the row as over. A change that raises a card's `uses` there is refused; one that lowers it is allowed. Moving a card is refused when it leaves a deck with an `as-of` row over its room and that room is smaller than before the move: a skill points card or the class level holding it moved to an earlier level, or an Intelligence increase moved to a later one. Removing a card or changing a score is not a move, and leaves the deck over.
- **Starting cards**: a deck's starting `cards` on a queried row are checked for the tag only, since there is no character to ask yet.

### Weapons

A weapon is an item card with one or more attacks. Each attack is a card in the weapon's `attacks` deck (one per head of a double weapon, per grip, per mode such as melee and thrown, and per damage type a weapon deals "or" another); a weapon with one attack writes its attack values on itself instead. Values beside an `attacks` deck are `bad_attack`. Damage is written for a Medium weapon; the weapon's `size` steps it along the damage table.

```yaml
- id: longsword
  tags: [item, weapon, held, martial, one-handed, melee]
  die-count: 1
  die-sides: 8
  threat: 2 # 19-20
  damage-types: [slashing]
  attack-query: query-weapon-melee-attack
  damage-query: query-weapon-strength-damage
- id: dagger
  tags: [item, weapon, held, simple, light-weapon, weapon-group/light-blades, weapon-group/thrown]
  decks:
    - id: attacks
      cards: # piercing shown; a dagger deals piercing or slashing, so it also has Melee and Thrown slashing cards
        - name: Melee
          tags: [melee]
          die-count: 1
          die-sides: 4
          threat: 2
          damage-types: [piercing]
          attack-query: query-weapon-melee-attack
          damage-query: query-weapon-strength-damage
        - name: Thrown
          tags: [ranged, thrown]
          die-count: 1
          die-sides: 4
          threat: 2
          range: 10
          damage-types: [piercing]
          attack-query: query-weapon-ranged-attack
          damage-query: query-weapon-strength-damage
```

- **Attack values** (on an attack card, or on a weapon with one attack): `die-count` and `die-sides` (both or neither, from 1; none means no damage, as for a net), `threat`, `multiplier`, `damage-types`, `range`, `range-max`, `reach`, `attack-query`, `damage-query`, `defense` ([[#Keys and units]]). `defense` names the query card the attack rolls against, its target's AC (`query-ac`) unless it says otherwise: a net names `query-ac-touch`. A `defense` that isn't a card id is `bad_attack`; an `attack-query`, `damage-query` or `defense` naming no query card is `unknown_query`. A weapon with attack values lists its effects under `effects`, so its dice aren't read as an effect's: attack values beside a top-level `on` or `of` are `bad_attack`.
- **Weapon values**: `size`, `strength-rating`, `counts-as`. An Add sets a weapon's `size` and a composite bow's `strength-rating` (with its `cost`), so a weapon card with attack values (`die-count` or an `attacks` deck) lists `settable-values: [size]` (a held one whose effort shifts `[size, uses]`, Wielder size below) and a composite bow `[size, strength-rating, cost]` ([[#Rules]]); an Add or Change setting a `size` that isn't a size name is refused (`bad_size`); ammunition and the other weapon cards with no dice of their own take none, since nothing reads their size. An attack card may carry its own `counts-as` too, which covers that attack only: a weapon's martial use that functions like a battleaxe writes `counts-as: battleaxe` on its martial attack card, so its exotic use doesn't count as one. A weapon card's `counts-as` also makes a pick of it the same weapon as a pick of what it counts as, for `unique` on a card that takes a pick ([[#Rules]]); an attack card's doesn't.
- **Grips**: a weapon held one way or another, with an attack card for each grip (a bastard sword one-handed or two-handed), writes on each grip's attack card the hands it takes, `uses: 1` or `uses: 2`, on the card only. The weapon card's own `uses` is the grip it is held in: its template's by default (none for a one-handed weapon, so 1; `uses: 2` for a two-handed one), and a Change of `uses` on the weapon card (which lists `uses` in `settable-values`) holds it the other way, refused like any raise of `uses` while the other hand is full ([[#Equipped and carried]]). Only that grip's attacks show on the sheet and can be made by an action; an attack card with no `uses` goes with every grip (a double weapon's heads, a dagger's melee and thrown), and a pick, and a query about it, reads every grip. A weapon `uses` no grip takes is `bad_attack`, and an Add or Change setting one is refused (`bad_uses`); so is an Add or Change setting `uses` on any card in an `attacks` deck, since a grip's hands come from its card.
- **Wielder size**: a character's size is its ancestry's (`query-size-steps`), and a weapon's is its weapon card's `size` (never an attack card's); the queries in [[rangoric-srd/equipment/Equipment Weapons|Equipment Weapons]] compare them. `query-weapon-size-penalty`, −2 per step either way, is on every attack line through the attack queries. A weapon's effort (`light-weapon`, `one-handed` or `two-handed`, on it or its attack card) is one step lighter for each size its wielder is bigger and one heavier for each smaller (`query-weapon-effort`); past light or two-handed it can't be wielded. A weapon with no effort tag (a bow, a crossbow) and a firearm keep their hands and take the −2 only. `query-weapon-hands` is the hands an attack takes for its wielder, 0 when it can't be wielded: a `row: attacks` row or an `attack` step naming it as `hands-query` lists an attack only when it is from 1 to the hands the weapon is held in, and a grip's attack also needs it, or the grip's own `uses`, to be those hands, so a Large wielder holds a Medium bastard sword's two-handed grip in one hand. A held weapon whose effort shifts lists `settable-values: [size, uses]`: a Change of `uses` holds it in one hand or two, and one held in fewer hands than its effort needs shows no attack. "Made for your size" is the prerequisite `query-weapon-made-for-wielder`, `minimum: 1`, on the overrides that need it (Weapon Finesse's, and the Graces' Dexterity to damage). A weapon note's own rule for a wielder of another size is an effect with `for-query`: the War Maul's −2 counts only for a wielder it was made for (`query-weapon-made-for-wielder`), and its martial use with two hands for a bigger wielder is an `on: Familiar` effect (`query-weapon-larger-two-handed`); the Elephant Axe's −4 one-handed for a Large user is the general −2 and its own −2 (`query-weapon-larger-one-handed`). Strength on damage stays the attack card's.
- **`for`, `for-tags` and `for-query`** on an effect make it count only while an attack it matches is worked out, and never in a query not about an attack: `for: self` on a weapon card counts for each of its attacks, and on an attack card only for that attack, `for: <card id>` an attack or weapon made from that card or with that `counts-as`, `for: pick` the same for the card's pick (nothing while it has none; the card needs `pick-tags`, else it is `bad_effects`), and `for-tags` an attack whose card and weapon have every tag between them. An attack's `damage-types` count as tags here and in `count-subject-tags`: `for-tags: [one-handed, melee, piercing]` is a one-handed piercing melee attack, a morningstar's `[bludgeoning, piercing]` both. `for-query: <query card id>` counts only for an attack the query, asked about it, answers 1 or more for: the swashbuckler's features are `for-query: query-weapon-light-or-one-handed-piercing-melee`, one query that also says "or". Naming no usable query card is `unknown_query`, a list query `bad_step`, one taking `params` `missing_param`; the card loads and that effect counts for nothing. A query that reads the effect, through its own steps or any it reads, is `query_cycle`; a step whose target comes from a param (`add-value: $skill`) counts as reading every effect with `for-query` or `conditional-when-query` and an `on` or `of`. An effect with more than one must match each. An effect with neither counts for the whole character, as before, so a spiked shield still gives AC.
- **Dice effects** (`die-count`, `die-sides` and `damage-types` on an effect, such as flaming's `on: Damage`, `die-count: 1`, `die-sides: 6`, `damage-types: [fire]`, `for: self`) add extra dice to an attack's damage; they are never multiplied on a critical, and value steps don't count them.
- **Base dice effects** (`die-count` and `die-sides` on an effect `on: Base Damage`, such as a brawler's Unarmed Damage 1d6: `on: Base Damage`, `die-count: 1`, `die-sides: 6`, `for: unarmed-strike`) give an attack base dice in place of its own when they are more: its own dice and each such effect's that counts for it are stepped by the weapon's `size`, and the most damaging by average wins (a tie keeps the attack's own; between two effects, the first found). The winner is the attack's weapon dice, multiplied on a critical; the attack keeps its own `damage-types`, and an attack with no dice (a net) takes none. A `Base Damage` effect without dice, or with `damage-types` or a `limit`, is `bad_effects`. Effects with dice go under `effects`, never at the top level of a card.
- **Damage on a critical**: the weapon's dice and its damage query's answer are multiplied; extra dice aren't.
- **Automatic confirmation**: an attack whose `confirm-query` answers 1 or more is a critical hit on any threat, with no critical roll.
- A bad attack value is `bad_attack` and skips the card; a bad dice effect or `for` key is `bad_effects`.

### Actions

A card tagged `action` is something a character can do: the Attack standard action, and later a class feature, a feat or a spell. It lists up to three step lists, each optional, run in this order:

- **`do`**: checks and rolls. Each step has an `id`, so the steps after it can read what it settled. Do changes nothing on either character.
- **`apply`**: events on each target, reading Do's steps by `id`.
- **`recoil`**: events back on the character taking the action (a use spent).

```yaml
- id: action-attack
  name: "Attack"
  tags: [action]
  do:
    - id: hit
      attack: equipped
      threat-query: query-weapon-threat
      multiplier-query: query-weapon-multiplier
      confirm-query: query-weapon-automatic-confirmation
      hands-query: query-weapon-hands
  apply:
    - damage: hit
```

Each step is a map with one key naming what it does, plus that step's own keys:

- **`attack`** (do): the deck its weapons are in, by id. Whoever takes the action picks one attack of a weapon in that deck, found as a `row: attacks` row finds them (carried weapons skipped), and it is rolled once against each target as [[#Weapons]] says. Optional `threat-query`, `multiplier-query`, `confirm-query` and `hands-query` work as on that row, so an attack the wielder can't make in the hands the weapon is held in can't be picked. Settles, per target, hit or miss and the damage.
- **`roll`** (do): a query card's id, asked of the character taking the action: its answer is how many dice of `die-sides` (a whole number from 2 to 1000) are rolled, once for the whole action, whatever the targets. An answer of 0 or less rolls nothing (a total of 0); more than 100 dice and the action can't be taken. Settles the total.
- **`attack-defense`** (do): a query card's id, the defense each target is attacked against (`query-will`), with `attack-query`, the query card giving the attack bonus, asked of the character taking the action. Each target is attacked with a d20 plus that bonus, and hit when the total meets its defense; a natural 1 or 20 is no automatic miss or hit, and there is no critical ([[rangoric-srd/rules/Saving Throws|Saving Throws]], Attacking a Defense). Settles, per target, hit or miss.
- **`damage`** (apply): the `id` of a Do `attack` or `roll` step. Of an `attack` step: each target it hit for 1 or more lethal damage takes that damage on its `damage` scalar, and a miss does nothing. Of a `roll` step: each target takes the roll's total; with `half-on-miss` (the `id` of a Do `attack-defense` step), a target that step missed takes half, rounded down. Nothing for 0.
- **`heal`** (apply): the `id` of a Do `roll` step. Each target's `damage` goes down by the roll's total, but never below 0: healing past it is lost, and a target with no damage gains nothing.
- **`spend`** (recoil): one of the action card's own scalars, spent by `amount` (a whole number from 1, default 1), as a `spend` change: refused when there are no uses left ([[#Rules]], `scalars`). With `of` (a card id), the scalar of the first card of that template on the character instead: Raging spends Rage's rounds. With `of-tags` instead (a tag or a list of tags, as `for-tags`), the scalar of the first card on the character with all of those tags, found as `of` finds its card: every ki power spends `ki-spent` with `of-tags: ki-pool`, from one pool however many features grant it. In a Recoil, a spend whose `of` or `of-tags` finds no card changes nothing; in `each-round` the card ends instead ([[#States and rounds]]).
- **`add-card`** (recoil): a card id, added to the character's deck `deck` (an id). Optional `scalars`, a map from the new card's scalar ids to a whole number or a query card's id, starts them there; a query is asked of the character before the change lands. The new card's id comes from the game when the action is taken.
- **`remove-card`** (recoil): a card id; the first card of that template on the character is removed, with everything inside it. Nothing happens when there is none.
- **`count-up`**, **`count-down`** (recoil): one of the card's own scalars, up or down by 1. A count-down that would reach 0 removes the card instead.

Any Recoil step may have `prerequisites`, written as on a card ([[#Rules]]), checked against the character before any of the action's changes land; a step whose prerequisites aren't met is skipped. End Rage leaves the fatigue card only for a character without Tireless Rage:

```yaml
- id: barbarian-end-rage
  name: End Rage
  tags: [action]
  recoil:
    - add-card: barbarian-rage-fatigue
      deck: penalties
      scalars:
        duration-remaining: query-rage-fatigue-rounds
      prerequisites:
        - query: query-card-by-id
          query-params:
            id: barbarian-tireless-rage
          maximum: 0
    - remove-card: barbarian-raging
```

An action may have `target-prerequisites`, written as `prerequisites` are ([[#Rules]]) but without `about` or `as-of`, asked of each target as it is handed over: a target that doesn't meet them all isn't touched by the action. No Do step attacks it and no Apply step changes it; its dice are still asked for (so a roll draws the same dice either way) but never needed. Channel Positive Energy: Harm Undead touches only the undead in its burst, and Channel Energy's other picks the same way (the creatures it reads are in Combat Special Attacks):

```yaml
- id: cleric-channel-positive-energy-harm
  name: "Channel Positive Energy: Harm Undead"
  tags: [action]
  target-prerequisites:
    - query: query-channel-undead
      minimum: 1
  do:
    - id: dice
      roll: query-cleric-channel-dice
      die-sides: 6
    - id: will
      attack-defense: query-will
      attack-query: query-cleric-channel-attack
  apply:
    - damage: dice
      half-on-miss: will
  recoil:
    - spend: uses-spent
      of: cleric-channel-positive-energy
```

Dice are asked for in a fixed order, step by step: an `attack` step's for each target in turn, a `roll` step's once (labelled with the action's name), an `attack-defense` step's d20 for each target in turn ("Sylvi: d20 vs Will Defense").

All of a character's actions are found by `query-actions` (Combat Actions). The ones everybody has are starting cards in the Actions deck of `new-character` ([[rangoric-srd/rules/Basics|Basics]]); one a class or feat gives sits wherever its card puts it. Taking an action ends as one set of changes, applied together: Apply's for each target in turn, then Recoil's.

An action with no steps loads. `do`, `apply`, `recoil` or `target-prerequisites` on a card not tagged `action`, a list that isn't a list of maps, a step without exactly one key its list knows (`attack`, `roll` or `attack-defense` in `do`, `damage` or `heal` in `apply`, `spend`, `add-card`, `remove-card`, `count-up` or `count-down` in `recoil`) or with a key that step doesn't take (an `attack` step takes only `id`, `threat-query`, `multiplier-query`, `confirm-query` and `hands-query` beside it; a `roll` step only `id` and `die-sides`; an `attack-defense` step only `id` and `attack-query`; a `damage` step only `half-on-miss`; a `heal` step nothing; `prerequisites` and `scalars` on a Do or Apply step, `scalars` on anything but `add-card`), a Do step without its own `id`, an `attack` deck or query that isn't an id, a `roll` whose query isn't an id or without a whole-number `die-sides` from 2 to 1000, an `attack-defense` without both query ids, a `damage` naming no Do `attack` or `roll` step of the card, a `heal` naming no Do `roll` step, a `half-on-miss` on the damage of an `attack` step or naming no Do `attack-defense` step, a `spend` naming a scalar the card doesn't declare (without `of` or `of-tags`) or with an `amount` below 1, a `spend` with both `of` and `of-tags`, `of-tags` on any other step or with items that aren't words, an `of`, `add-card`, `deck` or `remove-card` that isn't an id, an `add-card` without `deck`, `scalars` that aren't a map of ids to whole numbers or query card ids, and a `count-up` or `count-down` naming a scalar the card doesn't declare are all `bad_action`, which skips the card. A `threat-query`, `multiplier-query`, `confirm-query` or `hands-query` naming no query card, or one that takes `params`, is reported (`unknown_query`, `missing_param`); the card stays, each attack's own `threat` and `multiplier` are used, no threat confirms automatically, and attacks are listed by their grip alone. A `roll` query, an `attack-defense` defense or an `attack-query` naming no query card, or one that takes `params`, is reported the same way; the card stays, a roll rolls nothing and a defense attack hits nobody. A target prerequisite naming no usable query card, or with a `query-params` problem, is reported too, and touches no target; `about` or `as-of` in one is `bad_prerequisites`. A step's prerequisite naming no usable query card, or with a `query-params` problem, is reported the same way and the step is always skipped; an `add-card` scalar naming no usable query card, or one that takes `params`, is reported and the scalar starts at its own `start`. The cards a step names are checked once every card has loaded, with the query card problems: an `add-card`, a `remove-card` or a `spend`'s `of` naming no card is `unknown_template`; an `add-card` scalar the added card doesn't declare, or a `spend` `of` a card that doesn't declare that scalar, is `bad_step`, as is an `of-tags` that no card (abstract cards aside) has all of, or that finds a card not declaring the scalar. The card stays; the step's change would be refused, or do nothing, when the action is taken.

### States and rounds

A state is a card an action adds and later takes away, which does something each round while it lasts: Raging, a fatigue card, later spells with durations. Any card can be one; it needn't be an action.

- **`each-round`**: a list of steps, the kinds a Recoil takes ([[#Actions]]), run on the character holding the card once a round, with this card as the steps' own card (`count-up: rounds` counts up this card's scalar). When a `spend` among them can't be paid that round, none of them run and the card ends instead.
- **`ends-with`**: the id of an action card among this card's own starting cards. When the card ends because a round couldn't be paid, that action's Recoil runs; without `ends-with`, the card is removed.

The game decides when rounds come (turns and the heartbeat aren't built yet; a host or a test runs them). A round's changes land together, like an action's.

```yaml
- id: barbarian-raging
  name: Raging
  tags: [buff, raging, unique]
  prerequisites:
    - query: query-fatigued
      maximum: 0
  scalars:
    - id: rounds
      start: 1
  each-round:
    - spend: rounds-spent
      of: barbarian-rage
    - count-up: rounds
  ends-with: barbarian-end-rage
  decks:
    - id: actions
      name: Actions
      cards: [barbarian-end-rage]
- id: barbarian-rage-fatigue
  base: fatigued
  scalars:
    - id: duration-remaining
  each-round:
    - count-down: duration-remaining
```

`each-round` steps that aren't a list of maps, or are badly shaped as a Recoil step would be, and an `ends-with` that isn't the id of one of the card's own starting cards, are `bad_action`, which skips the card. An `ends-with` naming a card that isn't tagged `action` is reported with the query card problems (`bad_step`). A card that ends is always removed, even when its ending doesn't remove it.

### Character sheets

A card tagged `sheet` says what a character sheet shows, in order: each of its decks is a section, and each starting card in a section is a row. A row card has `row: value`, which shows a query card's answer (`query`), `row: deck`, which lists the cards in one of the character's decks (`deck`, a deck id, found at any depth, so the Equipped deck inside a gear card counts; every deck with that id is listed, the character's own first, then depth first through their cards, each card marked as counting or not by where its deck sits, so the Languages row shows the character's picked languages and her ancestry's; a deck with that id inside a listed deck's card shows inside that card, not again). A `row: list` row shows a list query's groups (`query`), as `Fighter: 5, Bard: 2`, each group opening to its cards. A `row: attacks` row lists every attack of the weapons in a deck (`deck`, found the same way), skipping carried ones, each as `Longsword  +5  1d8+3 slashing  19-20/x2`; optional `threat-query`, `multiplier-query`, `confirm-query` and `hands-query` name the query cards shared by every weapon for faces that threaten, the critical multiplier, automatic confirmation and the hands an attack takes for its wielder (without them, each attack's own `threat` and `multiplier`, no automatic confirmation, and every attack of the grip in hand; an attack that confirms automatically shows `19-20/x3 auto-confirm`). The row card's `name` is the row's label.

```yaml
- id: character-sheet
  name: Character Sheet
  tags: [sheet]
  decks:
    - id: abilities
      name: Abilities
      cards: [row-strength, row-strength-modifier]
    - id: feats
      name: Feats
      cards: [row-feats]
    - id: languages
      name: Languages
      cards: [row-languages]
- id: row-strength
  name: STR
  row: value
  query: query-strength
- id: row-strength-modifier
  name: STR mod
  row: value
  query: query-strength-modifier
- id: row-feats
  name: Feats
  row: list
  query: query-feats
- id: query-feats
  name: Feats
  tags: [query]
  find:
    - cards-by-tags: feat
- id: row-languages
  name: Languages
  row: deck
  deck: languages
```

A row whose `row` is anything else, a value or list row without `query` or a deck or attacks row without `deck` is left off the sheet and reported; a `query` naming no query card is reported too (`unknown_query`), but the row stays and shows 0 (a list row shows nothing). A list row naming a number query is `not_a_list`, and stays empty. A `threat-query`, `multiplier-query`, `confirm-query` or `hands-query` naming no query card is reported the same way; the row stays, uses each attack's own values, confirms no threat automatically and lists attacks by their grip alone.

## Keys and units

Keys stay short; the unit belongs to the key's meaning here, not its name. A key that gets a meaning gets a row.

| Key                                                                | Meaning                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `base`                                                             | The card this card is built on; it writes only what it adds ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `weight`                                                           | Weight in **tenths of a pound** (`weight: 5` is 0.5 lb).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `cost`                                                             | Price in **copper pieces** (`cost: 100` is 1 gp).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `on`, `of`                                                         | The value this card adds to (`Strength`). The two work the same. `pick`: the value the card's pick names, its own `on` ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `type`                                                             | The bonus type (`base`, `enhancement`, `untyped`, `penalty`, ...). Each query says which types it counts and how they stack.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `magnitude`                                                        | How much it adds, a whole number. **Penalties are negative**, as the text writes them (`magnitude: -2`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `limit`                                                            | In a limit effect: the query card whose answer is capped (`query-dexterity-modifier`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `to`                                                               | In a limit effect: the cap, a whole number. Armor's maximum Dexterity bonus is `on: AC`, `limit: query-dexterity-modifier`, `to: 4`; after raises, the lowest cap wins.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `raise`                                                            | In place of `to`: a whole number added to every cap with the same `limit` and `on` (raises add up; with no cap it does nothing). Armor Training is `on: AC`, `limit: query-dexterity-modifier`, `raise: 1`, `raise-tags: [armor]`. Both `to` and `raise`, neither, or a `raise` with no `limit` is `bad_limit`.                                                                                                                                                                                                                                                                                                                                                                                                       |
| `raise-tags`                                                       | In a raise: a tag or a list; the raise lifts only caps on cards with all of them. Beside `to`, or with no `limit`, it is `bad_limit`; an empty list is `bad_effects`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `uses`                                                             | How much of each slot tag the card takes in a deck with capacity by tag, a whole number from 1 (default 1; anything else is `bad_uses`). A two-handed weapon has `uses: 2`. It is a card value, so a card that lists it in `settable-values` can override it. On an attack card, the hands that grip takes ([[#Weapons]], Grips).                                                                                                                                                                                                                                                                                                                                                                                     |
| `applies-to-parent`                                                | `false` for a card that only holds things: queries don't see it or its contents ([[#Equipped and carried]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `row`                                                              | On a sheet's row card: `value` (show a query's answer), `deck` (list a deck's cards), `attacks` (list a deck's weapons' attacks) or `list` (a list query's groups) ([[#Character sheets]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `query`                                                            | A query card's id: what a `row: value` or `row: list` row shows, or what a prerequisites entry checks.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `overrides`                                                        | On a query card: the shared query it stands in for, while a card switches it on and its prerequisites hold; the highest answer wins ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `params`                                                           | On a query card: the values it takes, which its steps read as `$name` ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `find`                                                             | On a list query card: the items that find cards, in place of `steps` ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `include-carried`                                                  | On a list query card: `true` to find carried cards too ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `within`                                                           | On a number query card: the list query whose found cards its steps see ([[#Rules]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `query-params`                                                     | On a prerequisite or a `-query` step: a map of the values passed to the query's `params` (`id: power-attack`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `about`                                                            | On a card's prerequisite: `pick`, to ask the query about the card's pick ([[#Rules]], `prerequisites`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `override`                                                         | In an effect: the override query card a card switches on (`override: query-ac-unarmored-defense`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `deck`                                                             | On a `row: deck` or `row: attacks` row: the id of the character deck it lists.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `die-count`, `die-sides`                                           | Damage dice for a Medium weapon, whole numbers from 1 (`die-count: 2`, `die-sides: 6` is 2d6; `die-sides: 1` is a fixed number). On an effect: extra dice, or on `Base Damage` the attack's base dice ([[#Weapons]]). On a `roll` step, `die-sides` is its dice's faces, from 2 ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `threat`                                                           | How many faces of the d20 threaten a critical: 1 is 20 only (default), 2 is 19-20, 3 is 18-20. Counting faces makes Improved Critical a multiply.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `multiplier`                                                       | Critical multiplier, a whole number from 2 (default 2).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `damage-types`                                                     | A list of damage types that all apply at once (`[bludgeoning, piercing]`); a weapon that deals one type or another has an attack card per type.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `range`, `range-max`                                               | Range increment and maximum range in **feet**; 0 or missing when it has none.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `reach`                                                            | Reach in **feet** for a Medium wielder, when it isn't 5 ft. (a whip's 15).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `attack-query`, `damage-query`                                     | An attack's query cards for its attack bonus and its flat damage (on the attack card, else its weapon). Each is asked about that attack. On an `attack-defense` step, `attack-query` is the bonus, asked of the character taking the action ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `defense`                                                          | The query card an attack rolls against, asked about its target (on the attack card, else its weapon; default `query-ac`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `strength-rating`                                                  | A composite bow's Strength rating, a whole number from 0; queries read it with `-subject` steps.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `counts-as`                                                        | A card id the weapon, or one of its attack cards, counts as for `for` (a composite longbow counts as a `longbow`), and a weapon's for `unique` on a card that takes a pick.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `for`                                                              | On an effect: `self`, `pick` or a card id; the effect counts only for matching attacks ([[#Weapons]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `for-tags`                                                         | On an effect: a list of tags; the effect counts only for attacks with all of them between the attack and its weapon, its damage types counting as tags.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `for-query`                                                        | On an effect: a query card's id; the effect counts only for attacks that query, asked about them, answers 1 or more for.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `pick-tags`                                                        | A tag or a list of tags: the card takes a pick, a card with all of them ([[#Rules]]). Badly shaped, it is `bad_pick`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `settable-values`                                                  | The value keys an Add or Change may set on a card made from it; none listed, it takes no values from events ([[#Rules]]). Badly shaped, it is `bad_settable`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `pick`                                                             | On a character's card, never in the SRD: the id of the card it picked, set by Add or Change and refused when it doesn't fit (`bad_pick`). `settable-values` never lists it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| `threat-query`, `multiplier-query`, `confirm-query`, `hands-query` | On a `row: attacks` row, or an action's `attack` step: the query cards for faces that threaten, the critical multiplier, automatic confirmation and the hands an attack takes for its wielder, asked about each attack.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `do`, `apply`, `recoil`                                            | On an action card: its step lists, run in that order ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `attack`                                                           | In an action's `do` step: the id of the deck the picked weapon is in ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `damage`                                                           | In an action's `apply` step: the `id` of the Do `attack` or `roll` step whose damage lands on each target ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `roll`                                                             | In an action's `do` step: the query card whose answer is how many dice of `die-sides` are rolled, once for the action.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `attack-defense`                                                   | In an action's `do` step: the defense query card each target is attacked against, at the `attack-query` bonus, with no natural results.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `half-on-miss`                                                     | On a `damage` step of a `roll`: the `id` of the Do `attack-defense` step whose miss halves a target's damage.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `heal`                                                             | In an action's `apply` step: the `id` of the Do `roll` step whose total comes off each target's damage, at most the damage it has.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `target-prerequisites`                                             | On an action card: what each target must meet for the action to touch it, written as `prerequisites` ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `spend`, `amount`                                                  | In an action's `recoil` step or an `each-round` step: the card's own scalar, and how much is spent (default 1).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `of` (in a step)                                                   | On a `spend` step: the card id whose first card's scalar is spent instead of the step's own card's.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `of-tags` (in a step)                                              | On a `spend` step, instead of `of`: a tag or a list of tags; the first card with all of them gives the scalar spent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `add-card`, `deck`                                                 | In a `recoil` or `each-round` step: the card added, and the id of the character deck it goes in.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `scalars` (in a step)                                              | On an `add-card` step: the new card's starting scalars, each a whole number or a query card's id.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `remove-card`                                                      | In a `recoil` or `each-round` step: the card id whose first card on the character is removed.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `count-up`, `count-down`                                           | In a `recoil` or `each-round` step: one of the card's own scalars, counted by 1; at 0 a count-down removes the card.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `prerequisites` (in a step)                                        | On a `recoil` or `each-round` step: what the character must meet for the step to run ([[#Actions]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `each-round`                                                       | The steps a state card runs on its holder each round ([[#States and rounds]]).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `ends-with`                                                        | The id of an action among the card's starting cards whose Recoil runs when a round can't be paid.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `conditional-when-tags`                                            | On an effect: tags; the effect counts only while the character holds a card with all of them.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `conditional-when-card`                                            | On an effect: a card id or `pick`; the effect counts only while the character holds a card made from it or with that `counts-as` (`pick`: the card's own pick).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| `conditional-when-query`                                           | On an effect: a query card's id; the effect counts only while that query, asked of the character, answers `conditional-minimum` or more.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| `conditional-minimum`                                              | On an effect with `conditional-when-query`: the whole number its query must reach (default 1). With `conditional-when-card`: how many such cards, from 1 (default 1).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `duration-remaining`                                               | By convention, a state card's scalar of rounds left, counted down by its `each-round`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `rounds`                                                           | By convention, a state card's scalar of rounds it has lasted, counted up by its `each-round`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
| `id` (in a step)                                                   | A Do step's own id, which Apply steps name. The same rule as card ids.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `size`                                                             | On an ancestry card: the size of its members, and so a character's (`query-size-steps`), which the character's size modifiers read (`query-size-modifier` on attack and AC, `query-special-size-modifier` on CMB and CMD, `query-skill-stealth-size`). On a weapon: the size it was made for (default `medium`), which steps its damage dice and which queries compare with its wielder's ([[#Weapons]], Wielder size); an attack card's is never read. Lowercase: `fine`, `diminutive`, `tiny`, `small`, `medium`, `large`, `huge`, `gargantuan`, `colossal`; a weapon's or any other card's `size` that isn't one of these skips the card (`bad_attack`), and an Add or Change setting one is refused (`bad_size`). |
| `creature-type`                                                    | On an ancestry card: its creature type, lowercase (`humanoid`). Not `type`, which is the bonus type.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `creature-subtype`                                                 | On an ancestry card: its creature subtype, lowercase (`dwarf`), or a list of them (`[elf, human]`); a subtype of two words takes a hyphen (`deep-one`).                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## Checking edits

`rangoric-cli cards <SRD folder>` reads every note's `cards` and top-level `decks`, prints each problem as `path:line: code [id]: message`, and exits 1 if there are any. Its codes: `bad_effects`, `bad_steps`, `bad_prerequisites`, `bad_scalars`, `cards_not_list`, `entry_not_map`, `missing_id`, `bad_id`, `duplicate_id`, `bad_name`, `bad_tags`, `bad_decks`, `bad_capacity`, `bad_applies`, `bad_uses`, `bad_attack`, `decimal_value`, `unsupported_value`, `too_deep`, `unknown_card`, `card_cycle`, `over_capacity`, `too_many_cards`, `repeated_unique`, `decks_not_list`, `unknown_deck`, `duplicate_deck`, `bad_params`, `abstract_card`, `bad_action`, `bad_pick`, `bad_settable`. A note whose YAML doesn't parse at all shows up in `rangoric-cli srd` instead.

It then reads the query cards and prints each of their problems as `code [id]: message`, and exits 1 for those too: `no_steps`, `bad_step`, `unknown_key`, `unknown_query`, `query_cycle`, `too_deep`, `missing_type`, `bad_limit`, `unknown_template`, a `count-cards-by-template` step or `cards-by-template` item (or a value passed to one) naming no card, `not_a_list`, a `within` naming a number query, `bad_override`, and for `query-params` `unknown_param`, `missing_param` and `bad_param`, and `unknown_deck` for a capacity row's or a prerequisite's `as-of` naming a deck no card has. An effect's `for-query` or `conditional-when-query` naming no usable number query is reported on the card holding it (`unknown_query`, `bad_step` for a list query, `missing_param` for one taking params), as is a `conditional-when-card` naming no card (`unknown_template`), and the card still loads. Steps on action and state cards are checked here too: `unknown_query` and the `query-params` codes for their prerequisites and `add-card` scalars, `unknown_template` for a card they name that doesn't exist, and `bad_step` for a scalar the named card doesn't declare or an `ends-with` that isn't an action.

## Later

Ideas to come back to, not planned yet.

- **A command for query card problems**: `rangoric-cli cards` could print them too, so query cards can be checked from the command line.
- **Keep only the cards**: long term, a game keeps only each note's `cards`, dropping the rest of its frontmatter and its text right after reading it, to load in less memory.
- **Write a note's text from its cards**: way down the line, a note's text could be made from its cards, so a game never needs the text.
