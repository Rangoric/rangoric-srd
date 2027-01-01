---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (aquatic)"
ability-scores: "+2 Con, +2 Cha, –2 Wis"
size: "Medium"
speed: "30 ft., swim 30 ft."
image: "[[rangoric-art/pictures/ancestry-gillman.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: gillman
    name: "Gillman"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: aquatic
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/gillman-base-speed
            value: 1
          - tag: ancestry-slot/gillman-constitution
            value: 1
          - tag: ancestry-slot/gillman-charisma
            value: 1
          - tag: ancestry-slot/gillman-wisdom
            value: 1
          - tag: ancestry-slot/gillman-enchantment-resistance
            value: 1
          - tag: ancestry-slot/gillman-swim-speed
            value: 1
          - tag: ancestry-slot/amphibious
            value: 1
          - tag: ancestry-slot/gillman-water-dependent
            value: 1
          - tag: ancestry-slot/gillman-languages
            value: 1
        cards: [gillman-base-speed, gillman-constitution, gillman-charisma, gillman-wisdom, gillman-enchantment-resistance, gillman-swim-speed, amphibious, gillman-water-dependent, gillman-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [gillman-fighter-bonus]
  - id: gillman-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/gillman-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: gillman-constitution
    name: "Gillman Constitution +2"
    tags: [ancestry-slot/gillman-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: gillman-charisma
    name: "Gillman Charisma +2"
    tags: [ancestry-slot/gillman-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: gillman-wisdom
    name: "Gillman Wisdom -2"
    tags: [ancestry-slot/gillman-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: gillman-enchantment-resistance
    name: "Enchantment Resistance"
    tags: [ancestry-slot/gillman-enchantment-resistance]
  - id: gillman-swim-speed
    name: "Swim Speed"
    tags: [ancestry-slot/gillman-swim-speed]
  - id: gillman-water-dependent
    name: "Water Dependent"
    tags: [ancestry-slot/gillman-water-dependent]
  - id: gillman-languages
    name: "Languages"
    tags: [ancestry-slot/gillman-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-aboleth]
---

# Gillman

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^aquatic|aquatic]])_

![[rangoric-art/pictures/ancestry-gillman.png|300]]

- **Ability Scores** +2 Con, +2 Cha, –2 Wis
- **Size** Medium
- **Speed** 30 ft., swim 30 ft.

## Ancestry Traits

- **Enchantment Resistance**: Gillmen gain a +2 ancestry bonus on defenses against non-aboleth enchantment spells and effects, but take a –2 penalty on those defenses against aboleth sources.
- **Swim Speed**: Gillmen have a swim speed of 30 feet, which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], and [[rangoric-srd/skills/Athletics|Athletics]] is always a class skill for them.
- **Amphibious**: Gillmen have the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^aquatic|aquatic subtype]], but can breathe both water and air (see [[rangoric-srd/monsters/abilities/Amphibious|amphibious]]).
- **Water Dependent**: A gillman's body requires constant submersion in fresh or salt water. Gillmen who spend more than 1 day without fully submerging themselves in water risk internal organ failure, painful cracking of the skin, and death within 4d6 hours.

**Languages**: [[rangoric-srd/languages/Common|Common]], Aboleth

**Bonus Languages**: Aklo, Aquan, Draconic, Elven

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 20 years  | +1d6      | +2d6        | +3d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 62 years   | 93 years | 125 years | +3d20 years |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 10 in. | +2d10           | 120 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d10           | 85 lb.      | × 5 lb.         |

## Description

Gillmen are the remnants of a race of surface-dwelling humanoids whose homeland was drowned in a great cataclysm at the hands of the aboleth. The aboleths rescued a few survivors, warping them into an amphibious ancestry to serve as emissaries to the surface world. Modern gillmen remain reclusive and suspicious, scarred by both the loss of their ancient heritage and the sure knowledge that aboleths do nothing without expecting to profit from it. Physically gillmen have expressive brows, pale skin, dark hair, and bright purple eyes. Three slim gills mark each side of their necks, near the shoulder, but they are otherwise close enough in appearance to humans that they can pass as such (for a time) without fear of detection.

## Alternate Ancestry Traits

A gillman can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                | Replaces                                                |
| -------------------------------------------------------------------- | ------------------------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Riverfolk\|Riverfolk]]     | Water dependent                                         |
| [[rangoric-srd/ancestries/ancestry-traits/Slimehunter\|Slimehunter]] | Enchantment resistance                                  |
| [[rangoric-srd/ancestries/ancestry-traits/Throwback\|Throwback]]     | Aquatic, amphibious, the swim speed and water dependent |

## Class Bonuses

A gillman gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Gillman]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                    | Class                                 |
| -------------------------------------------------------------------------------------------- | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/rogue/Eldritch Raider (Archetype)\|Eldritch Raider]] | [[rangoric-srd/classes/Rogue\|Rogue]] |
