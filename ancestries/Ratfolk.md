---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (ratfolk)"
ability-scores: "+2 Dex, +2 Int, –2 Str"
size: "Small"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: ratfolk
    name: "Ratfolk"
    tags: [ancestry, has-tail]
    size: small
    creature-type: humanoid
    creature-subtype: ratfolk
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dwarven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnoll
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
      - on: Proficient # with tail attacks made with a tailblade, also while she wears none, so a feat can pick it
        type: base
        magnitude: 1
        for: tailblade
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/ratfolk-base-speed
            value: 1
          - tag: ancestry-slot/ratfolk-dexterity
            value: 1
          - tag: ancestry-slot/ratfolk-intelligence
            value: 1
          - tag: ancestry-slot/ratfolk-strength
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/ratfolk-swarming
            value: 1
          - tag: ancestry-slot/ratfolk-tinker
            value: 1
          - tag: ancestry-slot/ratfolk-rodent-empathy
            value: 1
          - tag: ancestry-slot/ratfolk-languages
            value: 1
        cards: [ratfolk-base-speed, ratfolk-dexterity, ratfolk-intelligence, ratfolk-strength, darkvision, ratfolk-swarming, ratfolk-tinker, ratfolk-rodent-empathy, ratfolk-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [ratfolk-fighter-bonus]
  - id: ratfolk-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/ratfolk-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: ratfolk-dexterity
    name: "Ratfolk Dexterity +2"
    tags: [ancestry-slot/ratfolk-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: ratfolk-intelligence
    name: "Ratfolk Intelligence +2"
    tags: [ancestry-slot/ratfolk-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: ratfolk-strength
    name: "Ratfolk Strength -2"
    tags: [ancestry-slot/ratfolk-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: ratfolk-swarming
    name: "Swarming"
    tags: [ancestry-slot/ratfolk-swarming]
  - id: ratfolk-tinker
    name: "Tinker"
    tags: [ancestry-slot/ratfolk-tinker]
    effects:
      - on: Alchemy
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
      - on: Emulation
        type: ancestry
        magnitude: 2
  - id: ratfolk-rodent-empathy
    name: "Rodent Empathy"
    tags: [ancestry-slot/ratfolk-rodent-empathy]
  - id: ratfolk-languages
    name: "Languages"
    tags: [ancestry-slot/ratfolk-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
  - id: query-ancestry-ratfolk
    name: "Ratfolk Ancestry"
    tags: [query]
    find:
      - cards-by-template: ratfolk
      - cards-by-tags: counts-as-ancestry/ratfolk
  - id: query-ratfolk-with-tail # 1 for a ratfolk, or one who counts as it, with a tail of her own: who attacks with a tailblade
    name: "Ratfolk with a Tail"
    tags: [query]
    steps:
      - add-query: query-ancestry-ratfolk
      - at-most: 1
      - multiply-query: query-has-tail
---

# Ratfolk

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^ratfolk|ratfolk]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Int, –2 Str
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Darkvision**: Ratfolk can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Swarming**: Ratfolk are used to living and fighting communally, and are adept at swarming foes for their own gain and their foes' detriment. Up to two ratfolk can share the same square at the same time. If two ratfolk in the same square attack the same foe, they are considered to be [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] that foe as if they were in two opposite squares.
- **Tinker**: +2 ancestry bonus on [[rangoric-srd/skills/Alchemy|Alchemy]], [[rangoric-srd/skills/Perception|Perception]], and [[rangoric-srd/skills/Emulation|Emulation]] checks.
- **Rodent Empathy**: +4 ancestry bonus on [[rangoric-srd/skills/Animal Handling|Animal Handling]] checks made to influence rodents.

**Languages**: [[rangoric-srd/languages/Common|Common]]

**Bonus Languages**: Aklo, Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Gnoll, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Halfling, [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Undercommon|Undercommon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 12 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 20 years   | 30 years | 40 years  | +1d20 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 3 ft. 7 in. | +2d4            | 65 lb.      | × 3 lb.         |
| Female | 3 ft. 4 in. | +2d4            | 50 lb.      | × 3 lb.         |

## Description

Ratfolk are small, rodentlike humanoids; originally native to subterranean areas in dry deserts and plains, they are now more often found in nomadic trading caravans. Much like the pack rats they resemble, ratfolk are tinkerers and hoarders by nature, and as a whole are masters of commerce, especially when it comes to acquiring and repairing mechanical or magical devices. Though some are shrewd merchants who carefully navigate the shifting alliances of black markets and bazaars, many ratfolk love their stockpiles of interesting items far more than money, and would rather trade for more such prizes to add to their hoards over mere coins. It's common to see a successful crew of ratfolk traders rolling out of town with an even larger bundle than they entered with, the whole mess piled precariously high on a cart drawn by giant rats.

**Physical Description**: Typical ratfolk are average 4 feet tall and weigh 80 pounds. They often wear robes to stay cool in the desert or conceal their forms in cities, as they know other humanoids find their rodent features distasteful. Ratfolk have a strong attraction to shiny jewelry, especially copper, bronze, and gold, and many decorate their ears and tails with small rings made of such metals. They are known to train giant rats (dire rats with the [[rangoric-srd/monsters/simple-templates/Giant Creature|giant creature simple template]]), which they often use as pack animals and mounts.

**Society**: Ratfolk are extremely communal, and live in large warrens with plenty of hidden crannies in which to stash their hoards or flee in times of danger, gravitating toward subterranean tunnels or tightly packed tenements in city slums. They feel an intense bond with their large families and kin networks, as well as with ordinary rodents of all sorts, living in chaotic harmony and fighting fiercely to defend each other when threatened. They are quick to use their stockpiles of gear in combat, but prefer to work out differences and settle disputes with mutually beneficial trades.

When a specific ratfolk warren grows overcrowded and the surrounding environment won't support a larger community, young ratfolk instinctively seek out new places in which to dwell. If a large enough group of ratfolk immigrants all settle down in a new, fertile area, they may create a new warren, often with strong political ties to their original homeland. Otherwise, individual ratfolk are inclined to simply leave home and take up residence elsewhere, or wander on caravan trips that last most of the year, reducing the pressure of overcrowding at home.

**Relations**: Ratfolk tend to get along quite well with humans, and often develop ratfolk societies dwelling in the sewers, alleys, and shadows of human cities. Ratfolk find dwarves too hidebound and territorial, and often mistake even mild criticisms from dwarves as personal attacks. Ratfolk have no particular feelings about gnomes and halflings, although in areas where those ancestries and ratfolk must compete for resources, clan warfare can become dogma for generations. Ratfolk enjoy the company of elves and half-elves, often seeing them as the calmest and most sane of the civilized humanoid ancestries. Ratfolk are particularly fond of elven music and art, and many ratfolk warrens are decorated with elven art pieces acquired through generations of friendly trade.

**Alignment and Religion**: Ratfolk individuals are driven by a desire to acquire interesting items and a compulsion to tinker with complex objects. The strong ties of ratfolk communities give them an appreciation for the benefits of an orderly society, even if they are willing to bend those rules when excited about accomplishing their individual goals.

**Adventurers**: Ratfolk are often driven by a desire to seek out new opportunities for trade, both for themselves and for their warrens. Ratfolk adventurers may seek potential markets for their clan's goods, keep an eye out for sources of new commodities, or just wander about in hopes of unearthing enough treasure to fund less dangerous business ventures. Ratfolk battles are often decided by cunning traps, ambushes, or sabotage of enemy positions, and accordingly young ratfolk heroes often take up classes such as [[rangoric-srd/classes/Alchemist|alchemist]], [[rangoric-srd/classes/Gunslinger|gunslinger]], and [[rangoric-srd/classes/Rogue|rogue]].

## Alternate Ancestry Traits

A ratfolk can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                          | Replaces                                 |
| ------------------------------------------------------------------------------ | ---------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Cheek Pouches\|Cheek Pouches]]       | Swarming                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Cleanliness\|Cleanliness]]           | Rodent empathy                           |
| [[rangoric-srd/ancestries/ancestry-traits/Cornered Fury\|Cornered Fury]]       | Swarming                                 |
| [[rangoric-srd/ancestries/ancestry-traits/Lab Rat\|Lab Rat]]                   | Tinker                                   |
| [[rangoric-srd/ancestries/ancestry-traits/Scent (Ratfolk Trait)\|Scent]]       | Tinker                                   |
| [[rangoric-srd/ancestries/ancestry-traits/Skulk\|Skulk]]                       | Tinker                                   |
| [[rangoric-srd/ancestries/ancestry-traits/Surface Sprinter\|Surface Sprinter]] | Darkvision and the base speed of 20 feet |
| [[rangoric-srd/ancestries/ancestry-traits/Unnatural\|Unnatural]]               | Rodent empathy                           |

## Class Bonuses

A ratfolk gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Ratfolk]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                      | Class                                           |
| ---------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/gunslinger/Gulch Gunner (Archetype)\|Gulch Gunner]]    | [[rangoric-srd/classes/Gunslinger\|Gunslinger]] |
| [[rangoric-srd/class-options/archetypes/alchemist/Plague Bringer (Archetype)\|Plague Bringer]] | [[rangoric-srd/classes/Alchemist\|Alchemist]]   |
