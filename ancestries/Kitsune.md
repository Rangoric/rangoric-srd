---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (kitsune, shapechanger)"
ability-scores: "+2 Dex, +2 Cha, –2 Str"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: kitsune
    name: "Kitsune"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: [kitsune, shapechanger]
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
        for: language-tengu
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/kitsune-base-speed
            value: 1
          - tag: ancestry-slot/kitsune-dexterity
            value: 1
          - tag: ancestry-slot/kitsune-charisma
            value: 1
          - tag: ancestry-slot/kitsune-strength
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/kitsune-natural-weapon
            value: 1
          - tag: ancestry-slot/kitsune-agile
            value: 1
          - tag: ancestry-slot/kitsune-change-shape-su
            value: 1
          - tag: ancestry-slot/kitsune-kitsune-magic
            value: 1
          - tag: ancestry-slot/kitsune-languages
            value: 1
        cards: [kitsune-base-speed, kitsune-dexterity, kitsune-charisma, kitsune-strength, low-light-vision, kitsune-natural-weapon, kitsune-agile, kitsune-change-shape-su, kitsune-kitsune-magic, kitsune-languages]
  - id: kitsune-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/kitsune-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: kitsune-dexterity
    name: "Kitsune Dexterity +2"
    tags: [ancestry-slot/kitsune-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: kitsune-charisma
    name: "Kitsune Charisma +2"
    tags: [ancestry-slot/kitsune-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: kitsune-strength
    name: "Kitsune Strength -2"
    tags: [ancestry-slot/kitsune-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: kitsune-natural-weapon
    name: "Natural Weapon"
    tags: [ancestry-slot/kitsune-natural-weapon]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [kitsune-bite]
  - id: kitsune-bite
    base: bite
    name: "Bite"
    counts-as: bite
    die-sides: 4
  - id: kitsune-agile
    name: "Agile"
    tags: [ancestry-slot/kitsune-agile]
    on: Acrobatics
    type: ancestry
    magnitude: 2
  - id: kitsune-change-shape-su
    name: "Change Shape (Su)"
    tags: [ancestry-slot/kitsune-change-shape-su]
  - id: kitsune-kitsune-magic
    name: "Kitsune Magic"
    tags: [ancestry-slot/kitsune-kitsune-magic]
  - id: kitsune-languages
    name: "Languages"
    tags: [ancestry-slot/kitsune-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-sylvan]
---

# Kitsune

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^kitsune|kitsune]], [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^shapechanger|shapechanger]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Str
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Kitsune have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Natural Weapon**: In her natural form, a kitsune has a bite attack that deals 1d4 points of damage (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Agile**: +2 ancestry bonus on [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks.
- **Change Shape (Su)**: A kitsune can assume the appearance of a specific single human form of the same sex. The kitsune always takes this specific form when she uses this ability. A kitsune in human form cannot use her bite attack, but gains a +10 ancestry bonus on [[rangoric-srd/skills/Imitation|Imitation]] checks made to appear human. Changing shape is a standard action. This ability otherwise functions as _[[rangoric-srd/spells/Alter Self|alter self]]_, except that the kitsune does not adjust her ability scores and the form lasts 1 hour per character level.
- **Kitsune Magic**: Kitsune add +1 to the attack bonus of enchantment spells that they cast. Kitsune with a Charisma score of 11 or higher gain the following spell-like ability: 3/day—_[[rangoric-srd/spells/Dancing Lights|dancing lights]]_ (caster level equal to the kitsune's character level).

**Languages**: [[rangoric-srd/languages/Common|Common]], Sylvan

**Bonus Languages**: Aklo, Celestial, Elven, [[rangoric-srd/languages/Gnome|Gnome]], Tengu

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 15 years  | +1d4      | +1d6        | +2d6    |

| Middle Age | Old      | Venerable | Maximum Age |
| ---------- | -------- | --------- | ----------- |
| 32 years   | 50 years | 65 years  | +3d12 years |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 4 ft. 10 in. | +2d8            | 100 lb.     | × 5 lb.         |
| Female | 4 ft. 5 in.  | +2d8            | 85 lb.      | × 5 lb.         |

## Description

Kitsune, or fox folk, are vulpine shapeshifters known for their love of both trickery and art. Kitsune possess two forms: that of an attractive human of slender build with salient eyes, and their true form of an anthropomorphic fox. Despite an irrepressible penchant for deception, kitsune prize loyalty and make true companions. They delight in the arts, particularly riddles and storytelling, and settle in ancestral clans, taking their wisdom from both the living and spirits.

Quick-witted and nimble, kitsune make excellent [[rangoric-srd/classes/Bard|bards]] and [[rangoric-srd/classes/Rogue|rogues]]. It is not uncommon for one to pursue sorcery, while those few born with white fur and pale eyes usually become [[rangoric-srd/classes/Oracle|oracles]].

## Alternate Ancestry Traits

A kitsune can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                  | Replaces      |
| ---------------------------------------------------------------------- | ------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Fast Shifter\|Fast Shifter]] | Kitsune magic |
| [[rangoric-srd/ancestries/ancestry-traits/Gregarious\|Gregarious]]     | Agile         |

## Class Bonuses

A kitsune gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Kitsune]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                        | Class                                 |
| ------------------------------------------------------------------------------------------------ | ------------------------------------- |
| [[rangoric-srd/class-options/archetypes/rogue/Kitsune Trickster (Archetype)\|Kitsune Trickster]] | [[rangoric-srd/classes/Rogue\|Rogue]] |
