---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (vanara)"
ability-scores: "+2 Dex, +2 Wis, –2 Cha"
size: "Medium"
speed: "30 ft., climb 30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: vanara
    name: "Vanara"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: vanara
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-celestial
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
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
        for: language-sylvan
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/vanara-base-speed
            value: 1
          - tag: ancestry-slot/vanara-dexterity
            value: 1
          - tag: ancestry-slot/vanara-wisdom
            value: 1
          - tag: ancestry-slot/vanara-charisma
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/vanara-climb-speed
            value: 1
          - tag: ancestry-slot/vanara-nimble
            value: 1
          - tag: ancestry-slot/prehensile-tail
            value: 1
          - tag: ancestry-slot/vanara-languages
            value: 1
        cards: [vanara-base-speed, vanara-dexterity, vanara-wisdom, vanara-charisma, low-light-vision, vanara-climb-speed, vanara-nimble, prehensile-tail, vanara-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [vanara-fighter-bonus]
  - id: vanara-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/vanara-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: vanara-dexterity
    name: "Vanara Dexterity +2"
    tags: [ancestry-slot/vanara-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: vanara-wisdom
    name: "Vanara Wisdom +2"
    tags: [ancestry-slot/vanara-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: vanara-charisma
    name: "Vanara Charisma -2"
    tags: [ancestry-slot/vanara-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: vanara-climb-speed
    name: "Climb Speed"
    tags: [ancestry-slot/vanara-climb-speed]
  - id: vanara-nimble
    name: "Nimble"
    tags: [ancestry-slot/vanara-nimble]
    effects:
      - on: Acrobatics
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
  - id: vanara-languages
    name: "Languages"
    tags: [ancestry-slot/vanara-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-vanaran]
---

# Vanara

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^vanara|vanara]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Cha
- **Size** Medium
- **Speed** 30 ft., climb 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Vanaras have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Climb Speed**: Vanaras have a climb speed of 30 feet (along with the +8 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to climb a climb speed affords; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]]).
- **Nimble**: +2 ancestry bonus on [[rangoric-srd/skills/Acrobatics|Acrobatics]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.
- **Prehensile Tail**: Vanaras have a [[rangoric-srd/ancestries/ancestry-traits/Prehensile Tail|prehensile tail]].

**Languages**: [[rangoric-srd/languages/Common|Common]], Vanaran

**Bonus Languages**: Aklo, Celestial, Elven, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Sylvan

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 14 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 30 years   | 45 years | 60 years  | +2d10 years |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 4 ft. 8 in. | +2d8            | 105 lb.     | × 5 lb.         |
| Female | 4 ft. 2 in. | +2d8            | 90 lb.      | × 5 lb.         |

## Description

Vanaras are intelligent, monkeylike humanoids that live in deep, warm forests and lush jungles. A vanara's body is covered in a thin coat of soft fur, and individuals with chestnut, ivory, and even golden coats are common. Despite their fur, vanaras can grow lengthy hair on their head just as humans can, and both male and female vanaras take pains to wear elaborate hairstyles for important social functions. The hair on a vanara's head matches the color of its fur. All vanaras have long, prehensile tails and handlike feet capable of well-articulated movements. A vanara stands slightly shorter and weighs slightly less than a typical human.

## Alternate Ancestry Traits

A vanara can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                    | Replaces        |
| ------------------------------------------------------------------------ | --------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Tree Stranger\|Tree Stranger]] | The climb speed |
| [[rangoric-srd/ancestries/ancestry-traits/Whitecape\|Whitecape]]         | Prehensile tail |

## Class Bonuses

A vanara gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Vanara]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                             | Class                               |
| ------------------------------------------------------------------------------------- | ----------------------------------- |
| [[rangoric-srd/class-options/archetypes/monk/Treetop Monk (Archetype)\|Treetop Monk]] | [[rangoric-srd/classes/Monk\|Monk]] |
