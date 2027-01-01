---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (grippli)"
ability-scores: "+2 Dex, +2 Wis, –2 Str"
size: "Small"
speed: "30 ft., climb 20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: grippli
    name: "Grippli"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: grippli
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-boggard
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
          - tag: ancestry-slot/grippli-base-speed
            value: 1
          - tag: ancestry-slot/grippli-dexterity
            value: 1
          - tag: ancestry-slot/grippli-wisdom
            value: 1
          - tag: ancestry-slot/grippli-strength
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/grippli-weapon-familiarity
            value: 1
          - tag: ancestry-slot/grippli-climb-speed
            value: 1
          - tag: ancestry-slot/grippli-swamp-stride
            value: 1
          - tag: ancestry-slot/grippli-camouflage
            value: 1
          - tag: ancestry-slot/grippli-languages
            value: 1
        cards: [grippli-base-speed, grippli-dexterity, grippli-wisdom, grippli-strength, darkvision, grippli-weapon-familiarity, grippli-climb-speed, grippli-swamp-stride, grippli-camouflage, grippli-languages]
  - id: grippli-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/grippli-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: grippli-dexterity
    name: "Grippli Dexterity +2"
    tags: [ancestry-slot/grippli-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: grippli-wisdom
    name: "Grippli Wisdom +2"
    tags: [ancestry-slot/grippli-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: grippli-strength
    name: "Grippli Strength -2"
    tags: [ancestry-slot/grippli-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: grippli-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/grippli-weapon-familiarity]
    on: Proficient
    type: base
    magnitude: 1
    for: net
  - id: grippli-climb-speed
    name: "Climb Speed"
    tags: [ancestry-slot/grippli-climb-speed]
  - id: grippli-swamp-stride
    name: "Swamp Stride"
    tags: [ancestry-slot/grippli-swamp-stride]
  - id: grippli-camouflage
    name: "Camouflage"
    tags: [ancestry-slot/grippli-camouflage]
  - id: grippli-languages
    name: "Languages"
    tags: [ancestry-slot/grippli-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-grippli]
---

# Grippli

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^grippli|grippli]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Str
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 30 ft., climb 20 ft.

## Ancestry Traits

- **Darkvision**: Gripplis can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Weapon Familiarity**: Gripplis are proficient with [[rangoric-srd/equipment/weapons/Net|nets]].
- **Climb Speed**: Gripplis have a climb speed of 20 feet (along with the +8 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to climb a climb speed affords; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]]).
- **Swamp Stride**: A grippli can move through difficult terrain at its normal speed while within a swamp. Magically altered terrain affects a grippli normally.
- **Camouflage**: Gripplis receive a +4 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks in marshes and forested areas.

**Languages**: [[rangoric-srd/languages/Common|Common]], Grippli

**Bonus Languages**: Boggard, Draconic, Elven, [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Sylvan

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
| Male   | 1 ft. 7 in. | +2d4            | 25 lb.      | × 1 lb.         |
| Female | 1 ft. 5 in. | +2d4            | 20 lb.      | × 1 lb.         |

## Description

Gripplis stand just over 2 feet tall and have mottled green-and-brown skin. Most gripplis are primitive hunter gatherers, living on large insects and fish found near their treetop homes, and are unconcerned about events outside their swamps. The rare grippli who leaves the safety of the swamp tends to be a [[rangoric-srd/classes/Ranger|ranger]] or [[rangoric-srd/classes/Alchemist|alchemist]] seeking to trade for metals and gems.

## Alternate Ancestry Traits

A grippli can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                              | Replaces                            |
| ------------------------------------------------------------------ | ----------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Glider\|Glider]]         | Swamp stride                        |
| [[rangoric-srd/ancestries/ancestry-traits/Jumper\|Jumper]]         | Camouflage                          |
| [[rangoric-srd/ancestries/ancestry-traits/Princely\|Princely]]     | Swamp stride and weapon familiarity |
| [[rangoric-srd/ancestries/ancestry-traits/Toxic Skin\|Toxic Skin]] | Swamp stride and camouflage         |

## Class Bonuses

A grippli gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Grippli]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                            | Class                                         |
| ---------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/alchemist/Bogborn Alchemist (Archetype)\|Bogborn Alchemist]] | [[rangoric-srd/classes/Alchemist\|Alchemist]] |
