---
srd-type: "overview"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
cards:
  - id: defensive-training
    name: "Defensive Training"
    tags: [ancestry-slot/defensive-training]
    on: AC
    type: dodge
    magnitude: 4
    for-query: query-foe-giant
  - id: query-ancestries # how many ancestries the character has
    name: "Ancestries"
    tags: [query]
    steps:
      - count-cards-by-tags: ancestry
  - id: query-ancestry-room # 1, or 0 for a character whose monster levels take the place of an ancestry (ancestries/Ogre)
    name: "Ancestry Room"
    tags: [query]
    steps:
      - count-cards-by-tags: monster-level
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-size-steps
    name: "Size (steps from Medium)"
    tags: [query]
    steps:
      - count-size-by-tags: ancestry
      - count-size-by-tags: faerie-size # a faerie's size trait, from its Medium
      - count-size-by-tags: monster-level # a monster level that changes its size (Ogre 2's Large), from Medium
  - id: query-size-steps-larger
    name: "Size Steps Larger"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-size-steps
      - subtract: $past
      - at-least: 0
  - id: query-size-steps-smaller
    name: "Size Steps Smaller"
    tags: [query]
    params: [past]
    steps:
      - subtract-query: query-size-steps
      - subtract: $past
      - at-least: 0
  - id: query-weapon-opponent-larger # 1 when the foe is larger than this character; about no foe 0
    name: "Larger Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-size-steps
      - subtract-query: query-size-steps
      - at-least: 0
      - at-most: 1
  - id: query-size-steps-apart # size categories between this character and a creature of `size` steps from Medium, either way
    name: "Size Steps Apart"
    tags: [query]
    params: [size]
    steps:
      - add-query: query-size-steps-larger # how much larger this character is, or 0
        query-params:
          past: $size
      - multiply: 2
      - subtract-query: query-size-steps # twice that, less the signed difference: the difference without its sign
      - add: $size
  - id: query-is-creature # 1 for a creature of the type or subtype `kind` names (creature-type/dragon, creature-subtype/giant)
    name: "Is a Creature of This Kind"
    tags: [query]
    params: [kind]
    steps:
      - count-cards-by-tags: $kind
      - at-most: 1
  - id: query-is-humanoid-of # 1 for a humanoid of the subtype `subtype` names (creature-subtype/human)
    name: "Is a Humanoid of This Subtype"
    tags: [query]
    params: [subtype]
    steps:
      - count-cards-by-tags: [creature-type/humanoid, $subtype]
      - at-most: 1
  - id: query-foe-human # 1 when the foe is a humanoid of the human subtype. This one and the foe queries after it are asked about an attack, for an effect's `for-query`; about no attack each is 0
    name: "Human Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/human
  - id: query-foe-elf # 1 when the foe is a humanoid of the elf subtype
    name: "Elf Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/elf
  - id: query-foe-orc # 1 when the foe is an orc; a half-orc is one
    name: "Orc Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/orc
  - id: query-foe-goblinoid # 1 when the foe is a goblinoid
    name: "Goblinoid Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/goblinoid
  - id: query-foe-orc-or-goblinoid # 1 when the foe is an orc or a goblinoid
    name: "Orc or Goblinoid Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/orc
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/goblinoid
      - at-most: 1
  - id: query-foe-kobold-or-goblinoid # 1 when the foe is a kobold, or counts as one, or a goblinoid
    name: "Kobold or Goblinoid Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-card-by-id
        query-params:
          id: kobold
      - add-opponent-query: query-is-creature
        query-params:
          kind: counts-as-ancestry/kobold
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/goblinoid
      - at-most: 1
  - id: query-foe-reptilian-or-goblinoid # 1 when the foe is a reptilian humanoid or a goblinoid
    name: "Reptilian or Goblinoid Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/reptilian
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/goblinoid
      - at-most: 1
  - id: query-foe-reptilian-or-dwarf # 1 when the foe is a humanoid of the reptilian or dwarf subtype
    name: "Reptilian or Dwarf Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/reptilian
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/dwarf
      - at-most: 1
  - id: query-foe-dragon # 1 when the foe is a dragon or a half-dragon
    name: "Dragon Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-type/dragon
      - add-opponent-query: query-card-by-id
        query-params:
          id: half-dragon
      - at-most: 1
  - id: query-foe-reptilian-or-dragon # 1 when the foe is a reptilian humanoid, a dragon or a half-dragon
    name: "Reptilian or Dragon Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-humanoid-of
        query-params:
          subtype: creature-subtype/reptilian
      - add-query: query-foe-dragon
      - at-most: 1
  - id: query-foe-giant # 1 when the foe is of the giant subtype
    name: "Giant Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/giant
  - id: query-foe-large-earth # 1 when the foe is of the earth subtype and Large or larger
    name: "Large Earth Foe"
    tags: [query]
    steps:
      - add-opponent-query: query-size-steps
      - at-least: 0
      - at-most: 1
      - multiply-opponent-query: query-is-creature
        query-params:
          kind: creature-subtype/earth
  - id: query-foe-flanked-or-without-dexterity # 1 against a foe this attack flanks, or one without his Dexterity bonus to AC; once for both
    name: "Flanked Foe, or One Denied His Dexterity Bonus"
    tags: [query]
    steps:
      - add-query: query-weapon-flanking
      - add-opponent-query: query-loses-dexterity-bonus
      - at-most: 1
  - id: query-fighter-bonus-maneuvers # the human's and gillman's Fighter bonus: two maneuvers for each Fighter level
    name: "Fighter Class Bonus Maneuvers"
    tags: [query]
    steps:
      - add-query: query-class-levels
        query-params:
          class: class-level/fighter
      - multiply: 2
  - id: query-fighter-bonus-maneuver-room # "two combat maneuvers" at each level are two different ones: no more of one than Fighter levels
    name: "Fighter Class Bonus Maneuver Room"
    tags: [query]
    params: [id]
    steps:
      - add-query: query-class-levels
        query-params:
          class: class-level/fighter
      - subtract-query: query-card-by-id
        query-params:
          id: $id
  - id: fighter-bonus-maneuver
    name: "Fighter Class Bonus Maneuver"
    tags: [abstract, fighter-class-bonus/maneuver]
  - id: fighter-bonus-bull-rush
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Bull Rush)"
    short-name: "Bull Rush"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-bull-rush
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/bull-rush
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/drag
  - id: fighter-bonus-drag
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Drag)"
    short-name: "Drag"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-drag
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/drag
  - id: fighter-bonus-trip
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Trip)"
    short-name: "Trip"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-trip
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/trip
  - id: fighter-bonus-grapple
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Grapple)"
    short-name: "Grapple"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-grapple
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/grapple
  - id: fighter-bonus-overrun
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Overrun)"
    short-name: "Overrun"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-overrun
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/overrun
  - id: fighter-bonus-disarm
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Disarm)"
    short-name: "Disarm"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-disarm
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/disarm
  - id: fighter-bonus-sunder
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Sunder)"
    short-name: "Sunder"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-sunder
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/sunder
  - id: fighter-bonus-dirty-trick
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Dirty Trick)"
    short-name: "Dirty Trick"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-dirty-trick
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/dirty-trick
  - id: fighter-bonus-steal
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Steal)"
    short-name: "Steal"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-steal
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/steal
  - id: fighter-bonus-reposition
    base: fighter-bonus-maneuver
    name: "Fighter Class Bonus (Reposition)"
    short-name: "Reposition"
    prerequisites:
      - query: query-fighter-bonus-maneuver-room
        query-params:
          id: fighter-bonus-reposition
        minimum: 1
    effects:
      - on: CMD
        type: untyped
        magnitude: 1
        for-tags: combat-maneuver/reposition
decks:
  - id: fighter-bonus-maneuvers
    name: "Fighter Class Bonus"
    capacity:
      - tag: fighter-class-bonus/maneuver
        value: query-fighter-bonus-maneuvers
---

## Ancestries

Each ancestry has its own note:

- [[rangoric-srd/ancestries/Aasimar|Aasimar]]
- [[rangoric-srd/ancestries/Bogie|Bogie]]
- [[rangoric-srd/ancestries/Catfolk|Catfolk]]
- [[rangoric-srd/ancestries/Changeling|Changeling]]
- [[rangoric-srd/ancestries/Deep Fey|Deep Fey]]
- [[rangoric-srd/ancestries/Deep One Hybrid|Deep One Hybrid]]
- [[rangoric-srd/ancestries/Dhampir|Dhampir]]
- [[rangoric-srd/ancestries/Dover|Dover]]
- [[rangoric-srd/ancestries/Drow|Drow]]
- [[rangoric-srd/ancestries/Duergar|Duergar]]
- [[rangoric-srd/ancestries/Dwarf|Dwarf]]
- [[rangoric-srd/ancestries/Elf|Elf]]
- [[rangoric-srd/ancestries/Faerie|Faerie]]
- [[rangoric-srd/ancestries/Feeorin|Feeorin]]
- [[rangoric-srd/ancestries/Fetchling|Fetchling]]
- [[rangoric-srd/ancestries/Gillman|Gillman]]
- [[rangoric-srd/ancestries/Gnoll|Gnoll]]
- [[rangoric-srd/ancestries/Gnome|Gnome]]
- [[rangoric-srd/ancestries/Goblin|Goblin]]
- [[rangoric-srd/ancestries/Grippli|Grippli]]
- [[rangoric-srd/ancestries/Half-Elf|Half-Elf]]
- [[rangoric-srd/ancestries/Half-Fey|Half-Fey]]
- [[rangoric-srd/ancestries/Half-Orc|Half-Orc]]
- [[rangoric-srd/ancestries/Halfling|Halfling]]
- [[rangoric-srd/ancestries/Hobgoblin|Hobgoblin]]
- [[rangoric-srd/ancestries/Human|Human]]
- [[rangoric-srd/ancestries/Ifrit|Ifrit]]
- [[rangoric-srd/ancestries/Kitsune|Kitsune]]
- [[rangoric-srd/ancestries/Knük|Knük]]
- [[rangoric-srd/ancestries/Kobold|Kobold]]
- [[rangoric-srd/ancestries/Lizardfolk|Lizardfolk]]
- [[rangoric-srd/ancestries/Merfolk|Merfolk]]
- [[rangoric-srd/ancestries/Nymph|Nymph]]
- [[rangoric-srd/ancestries/Ogre|Ogre]] (class levels that take the place of an ancestry)
- [[rangoric-srd/ancestries/Orc|Orc]]
- [[rangoric-srd/ancestries/Oread|Oread]]
- [[rangoric-srd/ancestries/Picker|Picker]]
- [[rangoric-srd/ancestries/Ratfolk|Ratfolk]]
- [[rangoric-srd/ancestries/Scath|Scath]]
- [[rangoric-srd/ancestries/Sprite|Sprite]]
- [[rangoric-srd/ancestries/Strix|Strix]]
- [[rangoric-srd/ancestries/Svirfneblin|Svirfneblin]]
- [[rangoric-srd/ancestries/Sylph|Sylph]]
- [[rangoric-srd/ancestries/Tengu|Tengu]]
- [[rangoric-srd/ancestries/Tiefling|Tiefling]]
- [[rangoric-srd/ancestries/Undine|Undine]]
- [[rangoric-srd/ancestries/Valco|Valco]]
- [[rangoric-srd/ancestries/Vanara|Vanara]]
- [[rangoric-srd/ancestries/Vishkanya|Vishkanya]]
- [[rangoric-srd/ancestries/Vogel|Vogel]]

##### Ancestry and Languages

Most characters know how to speak Common, and an ancestry’s note lists it among its languages when its members do. An ancestry that isn’t human or close to it, such as a feral or xenophobic one, may not know it; Common can be a bonus language for almost anyone. A dwarf, elf, gnome, half-elf, half-orc, or halfling also speaks an ancestry language, as appropriate. A character who has an Intelligence bonus at 1st level speaks other languages as well, one extra language per point of Intelligence bonus as a starting character.

**Literacy**: Any character can read and write all the languages he or she speaks. ^literacy

**Class-Related Languages**: Clerics, druids, and wizards can choose certain languages as bonus languages even if they’re not on the lists found in the ancestry descriptions. These class-related languages are as follows:  
 ^class-related-languages

_Cleric_: Abyssal, Celestial, Infernal.

_Druid_: Sylvan.

_Wizard_: Draconic.

##### Alternate Ancestry Traits

Each ancestry lists alternate ancestry traits, notes in `ancestries/ancestry-traits`. A character can exchange one or several of their ancestry's normal traits for alternate ones, as each alternate trait says, but can't exchange the same ancestry trait more than once. An ancestry's subtypes are bundles of its alternate traits. ^alternate-racial-traits

##### Class Bonuses

Members of an ancestry gain bonuses from their training in some classes. Each ancestry note's Class Bonuses section lists its ancestry's, which are notes in `ancestries/class-bonuses`, and each class note lists the ones for that class, by ancestry. ^class-bonuses

- **Every level, automatically**: a character gains their ancestry's bonus for a class for each level they have in that class. There's no choosing among classes: a character with levels in several classes gains each listed class's bonus for that class's levels, so a dwarf fighter 2/cleric 3 has the dwarf fighter bonus twice and the dwarf cleric bonus three times.
- **They add up**: unless a bonus says otherwise, the bonuses from each level stack. A bonus of +1/2, +1/3, +1/4 or +1/6 per level adds up the same way, and the total is rounded down (minimum 0): a 3rd-level dwarf alchemist adds 3/4 to his natural armor bonus when using his mutagen, which is +0, and a 4th-level one adds +1.
- **Limits**: a bonus with a limit ("maximum bonus of +4", "to a minimum of 1 round") stops there; levels after that add nothing more to it.
- **Choices**: when a bonus asks for a choice (a domain power, a weapon, an energy type), the choice is made at each level, and different levels can choose differently, unless the bonus says otherwise. A choice that can't be made yet, because the character doesn't have anything to choose from at that level, is made as soon as there is something.
- **Companions**: a bonus given to an animal companion, mount, eidolon, familiar or spirit animal stays with the character: if the companion is ever replaced, the new one gains it.
- **Only the classes listed**: an ancestry has bonuses only for the classes its note lists, and levels in prestige classes give none.

##### Ancestry Attitudes

Members of an ancestry often favor some classes and distrust others, but these are only the typical attitudes of the people a character grew up among, never limits on which classes a character can take or on how a character must think or act. ^racial-attitudes

##### Defensive Training

An ancestry with defensive training gets a +4 dodge bonus to Armor Class against monsters of the giant type. Any time a creature loses its Dexterity bonus (if any) to Armor Class, such as when it’s caught [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]], it loses its dodge bonus, too. ^defensive-training

##### Level Adjustment

Some ancestries are more powerful than the common ancestries and have a level adjustment, given in the ancestry note. It works as described in [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|Level Adjustment and Effective Character Level]]; a character can buy it down as it gains class levels ([[rangoric-srd/unearthed-arcana/Reducing Level Adjustments|Reducing Level Adjustments]]). How strong an ancestry is can also be measured in ancestry points with the [[rangoric-srd/ancestries/ancestry builder/Ancestry Builder|Ancestry Builder]]. A character with an unusual ancestor can instead have a bloodline that grows with it, paid for with [[rangoric-srd/unearthed-arcana/bloodlines/Bloodline Levels|bloodline levels]] rather than a level adjustment. ^level-adjustment

##### Fey Characters

The fey ancestries (such as the faeries and feeorin) have a level adjustment like other powerful ancestries, and share [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]. A fey character can start at 1st level with the other characters, where its extra physical abilities, spell-like abilities and role-playing benefits may outshine them, while its level adjustment keeps it behind them later; or it can join when the other characters have reached a higher level, where its abilities are more in line with theirs. ^fey-characters

The [[rangoric-srd/ancestries/aspects-of-nature/Aspects of Nature|Aspects of Nature]] change a character’s body further, with small bonuses and matching penalties, and are open to fey and other creatures alike. The [[rangoric-srd/ancestries/prestige-ancestries/Prestige Ancestries|prestige ancestries]] change it more deeply, through enchantments of the flesh. The optional [[rangoric-srd/classes/Fey Class Adjustments|fey class adjustments]] widen some classes’ spells for fey characters.

##### Small Characters

A Small character gets a +1 size bonus to Armor Class, a +1 size bonus on attack rolls, and a +4 size bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks. A Small character’s carrying capacity is three-quarters of that of a Medium character.

A Small character generally moves about two-thirds as fast as a Medium character.

A Small character must use smaller weapons than a Medium character.

##### Large Characters

A Large character gets a −1 size penalty to Armor Class, a −1 size penalty on attack rolls, a +1 bonus on combat maneuver checks and to CMD (the [[rangoric-srd/combat/Combat Maneuvers#^special-size-modifier|special size modifier]]), and a −4 size penalty on [[rangoric-srd/skills/Stealth|Stealth]] checks. A Large character’s carrying capacity is twice that of a Medium character (see [[rangoric-srd/rules/Carrying, Movement, and Exploration#Carrying Capacity|carrying capacity]]).

A Large character takes up a space 10 feet by 10 feet and has a reach of 5 feet, unless its ancestry or class levels give it a longer reach (see [[rangoric-srd/combat/Combat Movement#Big and Little Creatures in Combat|big and little creatures in combat]]).

A Large character must use larger weapons than a Medium character (see weapon size in [[rangoric-srd/equipment/Equipment Weapons#Weapon Categories|Equipment Weapons]]).
