---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (changeling)"
ability-scores: "+2 Wis, +2 Cha, –2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: changeling
    name: "Changeling"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: changeling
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
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-giant
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnoll
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/changeling-base-speed
            value: 1
          - tag: ancestry-slot/changeling-wisdom
            value: 1
          - tag: ancestry-slot/changeling-charisma
            value: 1
          - tag: ancestry-slot/changeling-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/changeling-natural-armor
            value: 1
          - tag: ancestry-slot/changeling-claws
            value: 1
          - tag: ancestry-slot/changeling-hag-ancestry-trait
            value: 1
          - tag: ancestry-slot/changeling-languages
            value: 1
        cards: [changeling-base-speed, changeling-wisdom, changeling-charisma, changeling-constitution, darkvision, changeling-natural-armor, changeling-claws, changeling-hag-ancestry-trait, changeling-languages]
      - id: changeling-hag-trait
        name: "Hag Ancestry Trait"
        capacity:
          - tag: ancestry-choice/changeling-hag
            value: 1
  - id: changeling-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/changeling-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: changeling-wisdom
    name: "Changeling Wisdom +2"
    tags: [ancestry-slot/changeling-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: changeling-charisma
    name: "Changeling Charisma +2"
    tags: [ancestry-slot/changeling-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: changeling-constitution
    name: "Changeling Constitution -2"
    tags: [ancestry-slot/changeling-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: changeling-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/changeling-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: changeling-claws
    name: "Claws"
    tags: [ancestry-slot/changeling-claws]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [claw, claw-second]
  - id: changeling-hag-ancestry-trait
    name: "Hag Ancestry Trait"
    tags: [ancestry-slot/changeling-hag-ancestry-trait]
  - id: changeling-languages
    name: "Languages"
    tags: [ancestry-slot/changeling-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
      - id: changeling-language
        name: "One Other Language"
        capacity:
          - tag: ancestry-choice/changeling-language
            value: 1
  - id: changeling-language
    name: "Changeling Language"
    tags: [ancestry-choice/changeling-language, unique]
    pick-tags: [language]
    prerequisites:
      - query: query-language-known
        about: pick
        maximum: 0
      - query: query-secret-language
        about: pick
        maximum: 0
    on: Known Language
    type: base
    magnitude: 1
    for: pick
---

# Changeling

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^changeling|changeling]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Wis, +2 Cha, –2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Changelings can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Natural Armor**: Changelings have a +1 natural armor bonus.
- **Claws**: Changelings' fingernails are hard and sharp, granting them two claw attacks (1d4 points of damage each; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Hag Ancestry Trait**: A changeling inherits one of the following ancestry traits, depending on her mother's hag type: [[rangoric-srd/ancestries/ancestry-traits/Hulking Changeling|Hulking Changeling]] ([[rangoric-srd/monsters/hags/Annis|annis]]), [[rangoric-srd/ancestries/ancestry-traits/Green Widow|Green Widow]] ([[rangoric-srd/monsters/hags/Green Hag|green hag]]), or [[rangoric-srd/ancestries/ancestry-traits/Sea Lungs|Sea Lungs]] ([[rangoric-srd/monsters/hags/Sea Hag|sea hag]]).

**Languages**: [[rangoric-srd/languages/Common|Common]], One other language of her choice (not a secret language, such as Druidic)

**Bonus Languages**: Aklo, Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Giant|Giant]], Gnoll, [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 15 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 35 years   | 53 years | 70 years  | +2d20 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Female | 4 ft. 2 in. | +2d4            | 85 lb.      | × 5 lb.         |

## Description

Changelings are the offspring of hags and their lovers taken through magic or madness. Dropped off on doorsteps of prospective foster parents, changelings are raised by strangers. Typically tall, slender, dark haired, and attractive, changelings otherwise resemble their fathers' ancestry. They are always female, and their mismatched colored eyes and abnormally pale skin hint at their true heritage. At puberty, changelings receive "the call," a hypnotic spiritual voice that beckons them to travel and discover their true origins. Changelings who ignore this call choose their own destiny; those who heed it discover their "mother" and may come into great power by transforming into hags themselves.

## Alternate Ancestry Traits

A changeling can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                          | Replaces           |
| ------------------------------------------------------------------------------ | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Mist Child\|Mist Child]]             | Hulking changeling |
| [[rangoric-srd/ancestries/ancestry-traits/Object of Desire\|Object of Desire]] | Green widow        |
| [[rangoric-srd/ancestries/ancestry-traits/Ocean's Daughter\|Ocean's Daughter]] | Sea lungs          |

## Class Bonuses

A changeling gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Changeling]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                            | Class                                 |
| ------------------------------------------------------------------------------------ | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/witch/Dreamweaver (Archetype)\|Dreamweaver]] | [[rangoric-srd/classes/Witch\|Witch]] |
