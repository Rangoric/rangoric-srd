---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (vishkanya)"
ability-scores: "+2 Dex, +2 Cha, –2 Wis"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-vishkanya.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: vishkanya
    name: "Vishkanya"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: vishkanya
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
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/vishkanya-base-speed
            value: 1
          - tag: ancestry-slot/vishkanya-dexterity
            value: 1
          - tag: ancestry-slot/vishkanya-charisma
            value: 1
          - tag: ancestry-slot/vishkanya-wisdom
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/vishkanya-poison-resistance
            value: 1
          - tag: ancestry-slot/poison-use
            value: 1
          - tag: ancestry-slot/vishkanya-toxic
            value: 1
          - tag: ancestry-slot/vishkanya-weapon-familiarity
            value: 1
          - tag: ancestry-slot/vishkanya-keen-senses
            value: 1
          - tag: ancestry-slot/vishkanya-limber
            value: 1
          - tag: ancestry-slot/vishkanya-languages
            value: 1
        cards: [vishkanya-base-speed, vishkanya-dexterity, vishkanya-charisma, vishkanya-wisdom, low-light-vision, vishkanya-poison-resistance, poison-use, vishkanya-toxic, vishkanya-weapon-familiarity, vishkanya-keen-senses, vishkanya-limber, vishkanya-languages]
  - id: vishkanya-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/vishkanya-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: vishkanya-dexterity
    name: "Vishkanya Dexterity +2"
    tags: [ancestry-slot/vishkanya-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: vishkanya-charisma
    name: "Vishkanya Charisma +2"
    tags: [ancestry-slot/vishkanya-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: vishkanya-wisdom
    name: "Vishkanya Wisdom -2"
    tags: [ancestry-slot/vishkanya-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: vishkanya-poison-resistance
    name: "Poison Resistance"
    tags: [ancestry-slot/vishkanya-poison-resistance]
  - id: vishkanya-toxic
    name: "Toxic"
    tags: [ancestry-slot/vishkanya-toxic]
  - id: vishkanya-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/vishkanya-weapon-familiarity]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for: blowgun
      - on: Proficient
        type: base
        magnitude: 1
        for: kukri
      - on: Proficient
        type: base
        magnitude: 1
        for: shuriken
  - id: vishkanya-keen-senses
    name: "Keen Senses"
    tags: [ancestry-slot/vishkanya-keen-senses]
    on: Perception
    type: ancestry
    magnitude: 2
  - id: vishkanya-limber
    name: "Limber"
    tags: [ancestry-slot/vishkanya-limber]
    effects:
      - on: Escape Artist
        type: ancestry
        magnitude: 2
      - on: Stealth
        type: ancestry
        magnitude: 2
  - id: vishkanya-languages
    name: "Languages"
    tags: [ancestry-slot/vishkanya-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-vishkanya]
---

# Vishkanya

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^vishkanya|vishkanya]])_

![[rangoric-art/pictures/ancestry-vishkanya.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Wis
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Vishkanyas have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Poison Resistance**: A vishkanya has an ancestry bonus on defenses against poison equal to its character level.
- **Poison Use**: Vishkanyas have [[rangoric-srd/ancestries/ancestry-traits/Poison Use|poison use]].
- **Toxic**: A number of times per day equal to his Constitution modifier (minimum 1/day), a vishkanya can envenom a weapon that he wields with his toxic saliva or blood (using blood requires the vishkanya to be injured when he uses this ability). Applying venom in this way is a swift action. _Vishkanya Venom_: Injury; _attack_ +1/2 the vishkanya's Hit Dice + the vishkanya's Constitution modifier vs Fortitude; _frequency_ 1/round for 6 rounds; _effect_ 1d2 Dex; _cure_ 1 miss. How poisons work is under [[rangoric-srd/rules/Afflictions#Poison|poison]].
- **Weapon Familiarity**: Vishkanyas are always proficient with [[rangoric-srd/equipment/weapons/Blowgun|blowguns]], [[rangoric-srd/equipment/weapons/Kukri|kukri]], and [[rangoric-srd/equipment/weapons/Shuriken|shuriken]].
- **Keen Senses**: +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] checks.
- **Limber**: +2 ancestry bonus on [[rangoric-srd/skills/Escape Artist|Escape Artist]] and [[rangoric-srd/skills/Stealth|Stealth]] checks.

**Languages**: [[rangoric-srd/languages/Common|Common]], Vishkanya

**Bonus Languages**: Aklo, Draconic, Elven, [[rangoric-srd/languages/Goblin|Goblin]], Sylvan, [[rangoric-srd/languages/Undercommon|Undercommon]]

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
| Male   | 5 ft. 3 in. | +2d8            | 85 lb.      | × 5 lb.         |
| Female | 5 ft. 1 in. | +2d8            | 75 lb.      | × 5 lb.         |

## Description

Vishkanyas are a race of exotic humanoids with poisonous blood. Possessed of an alien beauty, these graceful humanoids see the world through serpentine eyes of burnished gold. Their supple skin is covered with tiny scales, often of a light green, which are sometimes arrayed in patterns not unlike those of a serpent. They cannot be generalized as good or evil, but since they truly speak with forked tongues, they are content to accept the gold they're offered and leave questions of morality to others.

## Alternate Ancestry Traits

A vishkanya can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                            | Replaces         |
| -------------------------------------------------------------------------------- | ---------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Sensual\|Sensual]]                     | Keen senses      |
| [[rangoric-srd/ancestries/ancestry-traits/Subtle Appearance\|Subtle Appearance]] | Low-light vision |

## Class Bonuses

A vishkanya gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Vishkanya]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                      | Class                                 |
| ---------------------------------------------------------------------------------------------- | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/rogue/Deadly Courtesan (Archetype)\|Deadly Courtesan]] | [[rangoric-srd/classes/Rogue\|Rogue]] |
