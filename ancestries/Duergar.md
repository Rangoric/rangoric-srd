---
srd-type: "ancestry"
section: "Ancestries"
ancestry-points: 8
status: draft
pi-review: 2026-11-10
kind: "Humanoid (dwarf)"
ability-scores: "+2 Con, +2 Wis, –4 Cha"
size: "Medium"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-duergar.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: duergar
    name: "Duergar"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: dwarf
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
          - tag: ancestry-slot/duergar-base-speed
            value: 1
          - tag: ancestry-slot/duergar-constitution
            value: 1
          - tag: ancestry-slot/duergar-wisdom
            value: 1
          - tag: ancestry-slot/duergar-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/light-sensitivity
            value: 1
          - tag: ancestry-slot/duergar-duergar-immunities
            value: 1
          - tag: ancestry-slot/dwarf-stability
            value: 1
          - tag: ancestry-slot/slow-and-steady
            value: 1
          - tag: ancestry-slot/duergar-stealthy
            value: 1
          - tag: ancestry-slot/duergar-enlarge-person
            value: 1
          - tag: ancestry-slot/duergar-invisibility
            value: 1
          - tag: ancestry-slot/duergar-languages
            value: 1
        cards: [duergar-base-speed, duergar-constitution, duergar-wisdom, duergar-charisma, darkvision, light-sensitivity, duergar-duergar-immunities, dwarf-stability, slow-and-steady, duergar-stealthy, duergar-enlarge-person, duergar-invisibility, duergar-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [duergar-fighter-bonus]
  - id: duergar-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/duergar-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: duergar-constitution
    name: "Duergar Constitution +2"
    tags: [ancestry-slot/duergar-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: duergar-wisdom
    name: "Duergar Wisdom +2"
    tags: [ancestry-slot/duergar-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: duergar-charisma
    name: "Duergar Charisma -4"
    tags: [ancestry-slot/duergar-charisma]
    on: Charisma
    type: ancestry
    magnitude: -4
  - id: duergar-duergar-immunities
    name: "Duergar Immunities"
    tags: [ancestry-slot/duergar-duergar-immunities]
    on: Poison Immunity
    type: base
    magnitude: 1
  - id: duergar-stealthy
    name: "Stealthy"
    tags: [ancestry-slot/duergar-stealthy]
    on: Stealth
    type: ancestry
    magnitude: 4
  - id: duergar-enlarge-person
    name: "Spell-Like Ability (Enlarge Person)"
    tags: [ancestry-slot/duergar-enlarge-person]
  - id: duergar-invisibility
    name: "Spell-Like Ability (Invisibility)"
    tags: [ancestry-slot/duergar-invisibility]
  - id: duergar-languages
    name: "Languages"
    tags: [ancestry-slot/duergar-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-dwarven, language-undercommon]
---

# Duergar

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^dwarf|dwarf]])_

![[rangoric-art/pictures/ancestry-duergar.png|300]]

- **Ability Scores** +2 Con, +2 Wis, –4 Cha
- **Size** Medium
- **Speed** 20 ft.

## Ancestry Traits

- **Superior Darkvision**: Duergar can see in the dark up to 120 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Light Sensitivity**: Duergar have [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]].
- **Duergar Immunities**: Duergar are immune to paralysis, phantasms, and poison. They gain a +2 ancestry bonus on defenses against spells and spell-like abilities.
- **Stability**: Duergar have the [[rangoric-srd/ancestries/Dwarf|dwarf]]'s [[rangoric-srd/ancestries/Dwarf#^stability|stability]].
- **Slow and Steady**: A duergar's speed is never modified by armor or encumbrance.
- **Stealthy**: +4 ancestry bonus on [[rangoric-srd/skills/Stealth|Stealth]] checks.
- **Spell-Like Abilities**: Duergar can use _[[rangoric-srd/spells/Enlarge Person|enlarge person]]_ and _[[rangoric-srd/spells/Invisibility|invisibility]]_ once each per day as spell-like abilities, affecting only themselves (caster level equal to the duergar's character level).

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Dwarven|Dwarven]], [[rangoric-srd/languages/Undercommon|Undercommon]]

**Bonus Languages**: Aklo, Draconic, [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]], [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 40 years  | +3d6      | +5d6        | +7d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 125 years  | 188 years | 250 years | +2d% years  |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 3 ft. 9 in. | +2d4            | 150 lb.     | × 7 lb.         |
| Female | 3 ft. 7 in. | +2d4            | 120 lb.     | × 7 lb.         |

## Description

Duergar dwell in subterranean caverns far from the touch of light. They detest all ancestries living beneath the sun, but that hatred pales beside their loathing of their surface-dwarf cousins. Dwarves and duergar once were one ancestry, but the dwarves left the deeps for their mountain strongholds. Duergar still consider themselves the only true dwarves, and the rightful heirs of all beneath the world's surface. In appearance, duergar resemble gray-skinned dwarves, bearded but bald, with cold, lightless eyes. They favor taking captives in battle over wanton slaughter, save for surface dwarves, who are slain without hesitation. Duergar view life as ceaseless toil ended only by death. Though few can be described as anything other than vile and cruel, duergar still value honor and rarely break their word.

## Alternate Ancestry Traits

A duergar can take any of these in place of the traits they replace. The four marked "through Dwarf Traits" are the dwarf traits a duergar can take through its **Dwarf Traits** alternate trait: any that replaces stability, and any that replaces hardy, which a duergar takes by giving up duergar immunities instead (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                                 | Replaces                                                 |
| ------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Blood Enmity\|Blood Enmity]]                | The invisibility spell-like ability                      |
| [[rangoric-srd/ancestries/ancestry-traits/Daysighted\|Daysighted]]                    | Light sensitivity; modifies: superior darkvision         |
| [[rangoric-srd/ancestries/ancestry-traits/Deep Magic\|Deep Magic]]                    | The enlarge person and invisibility spell-like abilities |
| [[rangoric-srd/ancestries/ancestry-traits/Ironskinned\|Ironskinned]]                  | The enlarge person spell-like ability                    |
| [[rangoric-srd/ancestries/ancestry-traits/Magic Resistant\|Magic Resistant]]          | Duergar immunities (through Dwarf Traits)                |
| [[rangoric-srd/ancestries/ancestry-traits/Mountaineer (Ancestry Trait)\|Mountaineer]] | Stability (through Dwarf Traits)                         |
| [[rangoric-srd/ancestries/ancestry-traits/Relentless\|Relentless]]                    | Stability (through Dwarf Traits)                         |
| [[rangoric-srd/ancestries/ancestry-traits/Stubborn\|Stubborn]]                        | Duergar immunities (through Dwarf Traits)                |
| [[rangoric-srd/ancestries/ancestry-traits/Twilight-Touched\|Twilight-Touched]]        | The invisibility spell-like ability                      |

## Class Bonuses

A duergar gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Duergar]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                               | Class                               |
| --------------------------------------------------------------------------------------- | ----------------------------------- |
| [[rangoric-srd/class-options/archetypes/monk/Gray Disciple (Archetype)\|Gray Disciple]] | [[rangoric-srd/classes/Monk\|Monk]] |
