---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (aquatic)"
ability-scores: "+2 Dex, +2 Con, +2 Cha"
size: "Medium"
speed: "5 ft., swim 50 ft."
image: "[[rangoric-art/pictures/ancestry-merfolk.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: merfolk
    name: "Merfolk"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: aquatic
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aboleth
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
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/merfolk-dexterity
            value: 1
          - tag: ancestry-slot/merfolk-constitution
            value: 1
          - tag: ancestry-slot/merfolk-charisma
            value: 1
          - tag: ancestry-slot/merfolk-swim-speed
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/merfolk-armor
            value: 1
          - tag: ancestry-slot/merfolk-legless
            value: 1
          - tag: ancestry-slot/merfolk-slow-speed
            value: 1
          - tag: ancestry-slot/amphibious
            value: 1
          - tag: ancestry-slot/merfolk-languages
            value: 1
        cards: [merfolk-dexterity, merfolk-constitution, merfolk-charisma, merfolk-swim-speed, low-light-vision, merfolk-armor, merfolk-legless, merfolk-slow-speed, amphibious, merfolk-languages]
  - id: merfolk-dexterity
    name: "Merfolk Dexterity +2"
    tags: [ancestry-slot/merfolk-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: merfolk-constitution
    name: "Merfolk Constitution +2"
    tags: [ancestry-slot/merfolk-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: merfolk-charisma
    name: "Merfolk Charisma +2"
    tags: [ancestry-slot/merfolk-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: merfolk-swim-speed
    name: "Swim 50 ft."
    tags: [ancestry-slot/merfolk-swim-speed]
  - id: merfolk-armor
    name: "Armor"
    tags: [ancestry-slot/merfolk-armor]
    on: AC
    type: natural-armor
    magnitude: 2
  - id: merfolk-legless
    name: "Legless"
    tags: [ancestry-slot/merfolk-legless]
  - id: merfolk-slow-speed
    name: "Slow Speed"
    tags: [ancestry-slot/merfolk-slow-speed]
    on: Speed
    type: base
    magnitude: 5
  - id: merfolk-languages
    name: "Languages"
    tags: [ancestry-slot/merfolk-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-aquan]
---

# Merfolk

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^aquatic|aquatic]])_

![[rangoric-art/pictures/ancestry-merfolk.png|300]]

- **Ability Scores** +2 Dex, +2 Con, +2 Cha
- **Size** Medium
- **Speed** 5 ft., swim 50 ft.

## Ancestry Traits

- **Low-Light Vision**: Merfolk have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Armor**: Merfolk have a +2 natural armor bonus.
- **Legless**: Merfolk have no legs, and cannot be [[rangoric-srd/combat/Combat Maneuvers#Trip|tripped]].
- **Slow Speed**: Merfolk have a base speed of 5 feet. They have a swim speed of 50 feet, which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]].
- **Amphibious**: Merfolk are [[rangoric-srd/monsters/abilities/Amphibious|amphibious]], but prefer not to spend long periods out of the water.

**Languages**: [[rangoric-srd/languages/Common|Common]], Aquan

**Bonus Languages**: Aboleth, Aklo, Draconic, Elven, Sylvan

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 15 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 35 years   | 53 years | 70 years  | +2d20 years |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 5 ft. 10 in. | +2d10           | 145 lb.     | × 5 lb.         |
| Female | 5 ft. 8 in.  | +2d10           | 135 lb.     | × 5 lb.         |

## Description

Merfolk have the upper torsos of well-built and attractive humans and lower halves consisting of the tail and fins of a great fish. Their hair and scales span a wide range of hues, with merfolk in a given region closely resembling each other. Merfolk can breathe air freely but move on dry land only with difficulty, and rarely spend long periods out of water. As an ancestry, merfolk are insular and distrustful of strangers, but individuals, especially adventuring merfolk, break the mold and can be quite garrulous. Merfolk concern themselves more with nature and the arts than with morality and ethical debates, and have a strong inclination toward neutral alignments.

## Alternate Ancestry Traits

A merfolk can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                               | Replaces         |
| ----------------------------------------------------------------------------------- | ---------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Darkvision (Ancestry Trait)\|Darkvision]] | Low-light vision |
| [[rangoric-srd/ancestries/ancestry-traits/Seasinger\|Seasinger]]                    | Low-light vision |
| [[rangoric-srd/ancestries/ancestry-traits/Strongtail\|Strongtail]]                  | Slow speed       |

## Class Bonuses

A merfolk gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Merfolk]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                             | Class                                   |
| ------------------------------------------------------------------------------------- | --------------------------------------- |
| [[rangoric-srd/class-options/archetypes/ranger/Wave Warden (Archetype)\|Wave Warden]] | [[rangoric-srd/classes/Ranger\|Ranger]] |
