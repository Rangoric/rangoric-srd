---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 26
status: draft
pi-review: 2026-11-10
kind: "Humanoid (gnome)"
ability-scores: "+2 Dex, +2 Wis, –2 Str, –4 Cha"
size: "Small"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-svirfneblin.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: svirfneblin
    name: "Svirfneblin"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: gnome
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aklo
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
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
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/svirfneblin-base-speed
            value: 1
          - tag: ancestry-slot/svirfneblin-dexterity
            value: 1
          - tag: ancestry-slot/svirfneblin-wisdom
            value: 1
          - tag: ancestry-slot/svirfneblin-strength
            value: 1
          - tag: ancestry-slot/svirfneblin-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/svirfneblin-defensive-training
            value: 1
          - tag: ancestry-slot/svirfneblin-fortunate
            value: 1
          - tag: ancestry-slot/svirfneblin-spell-resistance
            value: 1
          - tag: ancestry-slot/svirfneblin-hatred
            value: 1
          - tag: ancestry-slot/svirfneblin-weapon-familiarity
            value: 1
          - tag: ancestry-slot/svirfneblin-skilled
            value: 1
          - tag: ancestry-slot/dwarf-stonecunning
            value: 1
          - tag: ancestry-slot/svirfneblin-svirfneblin-magic
            value: 1
          - tag: ancestry-slot/svirfneblin-languages
            value: 1
        cards: [svirfneblin-base-speed, svirfneblin-dexterity, svirfneblin-wisdom, svirfneblin-strength, svirfneblin-charisma, darkvision, low-light-vision, svirfneblin-defensive-training, svirfneblin-fortunate, svirfneblin-spell-resistance, svirfneblin-hatred, svirfneblin-weapon-familiarity, svirfneblin-skilled, dwarf-stonecunning, svirfneblin-svirfneblin-magic, svirfneblin-languages]
  - id: svirfneblin-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/svirfneblin-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: svirfneblin-dexterity
    name: "Svirfneblin Dexterity +2"
    tags: [ancestry-slot/svirfneblin-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: svirfneblin-wisdom
    name: "Svirfneblin Wisdom +2"
    tags: [ancestry-slot/svirfneblin-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: svirfneblin-strength
    name: "Svirfneblin Strength -2"
    tags: [ancestry-slot/svirfneblin-strength]
    on: Strength
    type: ancestry
    magnitude: -2
  - id: svirfneblin-charisma
    name: "Svirfneblin Charisma -4"
    tags: [ancestry-slot/svirfneblin-charisma]
    on: Charisma
    type: ancestry
    magnitude: -4
  - id: svirfneblin-fortunate
    name: "Fortunate"
    tags: [ancestry-slot/svirfneblin-fortunate]
    effects:
      - on: Fortitude
        type: ancestry
        magnitude: 2
      - on: Reflex
        type: ancestry
        magnitude: 2
      - on: Will
        type: ancestry
        magnitude: 2
  - id: svirfneblin-spell-resistance
    name: "Spell Resistance"
    tags: [ancestry-slot/svirfneblin-spell-resistance]
  - id: svirfneblin-hatred
    name: "Hatred"
    tags: [ancestry-slot/svirfneblin-hatred]
    on: Attack
    type: untyped
    magnitude: 1
    for-query: query-foe-reptilian-or-dwarf
  - id: svirfneblin-weapon-familiarity
    name: "Weapon Familiarity"
    tags: [ancestry-slot/svirfneblin-weapon-familiarity]
    on: Familiar
    type: base
    magnitude: 1
    for-tags: [weapon-familiarity/gnome]
  - id: svirfneblin-skilled
    name: "Skilled"
    tags: [ancestry-slot/svirfneblin-skilled]
    effects:
      - on: Stealth
        type: ancestry
        magnitude: 2
      - on: Alchemy
        type: ancestry
        magnitude: 2
      - on: Perception
        type: ancestry
        magnitude: 2
  - id: svirfneblin-svirfneblin-magic
    name: "Svirfneblin Magic"
    tags: [ancestry-slot/svirfneblin-svirfneblin-magic]
  - id: svirfneblin-languages
    name: "Languages"
    tags: [ancestry-slot/svirfneblin-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-gnome, language-undercommon]
---

# Svirfneblin

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^gnome|gnome]])_

![[rangoric-art/pictures/ancestry-svirfneblin.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Str, –4 Cha
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Senses**: Svirfneblin can see in the dark up to 120 feet (see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]]) and have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Defensive Training**: Svirfneblin have [[rangoric-srd/ancestries/ancestry-traits/Defensive Training (Svirfneblin Trait)|their own defensive training]].
- **Fortunate**: +2 ancestry bonus on all defenses.
- **Spell Resistance**: Svirfneblin have [[rangoric-srd/monsters/abilities/Spell Resistance|spell resistance]] equal to 11 plus their class levels.
- **Hatred**: +1 bonus on attack rolls against humanoid creatures of the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^reptilian|reptilian]] and [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^dwarf|dwarf]] subtypes.
- **Weapon Familiarity**: Svirfneblin treat any weapon with the word “gnome” in its name as a martial weapon.
- **Skilled**: +2 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks, which improves to +4 underground, and +2 ancestry bonus on [[rangoric-srd/skills/Alchemy|Alchemy]] and [[rangoric-srd/skills/Perception|Perception]] checks.
- **Stonecunning**: Svirfneblin have the [[rangoric-srd/ancestries/Dwarf|dwarf]]'s [[rangoric-srd/ancestries/Dwarf#^dwarf-stonecunning|stonecunning]].
- **Svirfneblin Magic**: Add +1 to the attack bonus of all illusion spells cast by svirfneblin. Svirfneblin also have the following spell-like abilities: Constant—_[[rangoric-srd/spells/Nondetection|nondetection]]_; 1/day—_[[rangoric-srd/spells/Blindness-Deafness|blindness/deafness]]_, _[[rangoric-srd/spells/Blur|blur]]_, _[[rangoric-srd/spells/Disguise Self|disguise self]]_ (caster level equal to the svirfneblin's character level).

**Languages**: [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Undercommon|Undercommon]]

**Bonus Languages**: Aklo, [[rangoric-srd/languages/Common|Common]], Draconic, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 40 years  | +4d6      | +6d6        | +9d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 100 years  | 150 years | 200 years | +3d% years  |

| Gender | Base Height  | Height Modifier | Base Weight | Weight Modifier |
| ------ | ------------ | --------------- | ----------- | --------------- |
| Male   | 3 ft. 0 in.  | +2d4            | 35 lb.      | × 1 lb.         |
| Female | 2 ft. 10 in. | +2d4            | 30 lb.      | × 1 lb.         |

## Description

In the dark below earth, svirfneblin protect their enclaves, keeping their small communities safe from the terrors of the lightless depths. Serious creatures with slate-gray skin, these gnomes vary greatly from their surface cousins by choosing to live in the shadowy depths and protect the world above from the foul creatures sharing their chambers, vaults, and tunnels.

## Alternate Ancestry Traits

A svirfneblin can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                            | Replaces          |
| ---------------------------------------------------------------- | ----------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Healthy\|Healthy]]     | Fortunate         |
| [[rangoric-srd/ancestries/ancestry-traits/Stoneseer\|Stoneseer]] | Svirfneblin magic |

## Class Bonuses

A svirfneblin gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Svirfneblin]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                | Class                                         |
| ---------------------------------------------------------------------------------------- | --------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/alchemist/Deep Bomber (Archetype)\|Deep Bomber]] | [[rangoric-srd/classes/Alchemist\|Alchemist]] |
