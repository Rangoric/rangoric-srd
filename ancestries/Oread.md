---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Str, +2 Wis, –2 Cha"
size: "Medium"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: oread
    name: "Oread"
    tags: [ancestry]
    size: medium
    creature-type: outsider
    creature-subtype: native
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-auran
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
        for: language-gnome
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-halfling
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-ignan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/oread-base-speed
            value: 1
          - tag: ancestry-slot/oread-strength
            value: 1
          - tag: ancestry-slot/oread-wisdom
            value: 1
          - tag: ancestry-slot/oread-charisma
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/oread-energy-resistance
            value: 1
          - tag: ancestry-slot/oread-spell-like-ability
            value: 1
          - tag: ancestry-slot/oread-earth-affinity
            value: 1
          - tag: ancestry-slot/oread-languages
            value: 1
        cards: [oread-base-speed, oread-strength, oread-wisdom, oread-charisma, darkvision, oread-energy-resistance, oread-spell-like-ability, oread-earth-affinity, oread-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [oread-fighter-bonus]
  - id: oread-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/oread-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: oread-strength
    name: "Oread Strength +2"
    tags: [ancestry-slot/oread-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: oread-wisdom
    name: "Oread Wisdom +2"
    tags: [ancestry-slot/oread-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: oread-charisma
    name: "Oread Charisma -2"
    tags: [ancestry-slot/oread-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: oread-energy-resistance
    name: "Energy Resistance"
    tags: [ancestry-slot/oread-energy-resistance]
    on: acid
    type: resistance
    magnitude: 5
  - id: oread-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/oread-spell-like-ability]
  - id: oread-earth-affinity
    name: "Earth Affinity"
    tags: [ancestry-slot/oread-earth-affinity]
  - id: oread-languages
    name: "Languages"
    tags: [ancestry-slot/oread-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-terran]
---

# Oread

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Str, +2 Wis, –2 Cha
- **Size** Medium
- **Speed** 20 ft.

## Ancestry Traits

- **Darkvision**: Oreads can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Energy Resistance**: Oreads have acid resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Spell-Like Ability**: _[[rangoric-srd/spells/Magic Stone|Magic stone]]_ 1/day (caster level equal to the oread's character level).
- **Earth Affinity**: Oread [[rangoric-srd/classes/Sorcerer|sorcerers]] with the [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|elemental (earth) bloodline]] treat their Charisma score as 2 points higher for all sorcerer spells and class abilities. Oread spellcasters with the [[rangoric-srd/class-options/domains/Earth Domain|Earth domain]] use their domain powers and spells at +1 caster level.

**Languages**: [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Terran|Terran]]

**Bonus Languages**: Aquan, Auran, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, Ignan, [[rangoric-srd/languages/Undercommon|Undercommon]]

## Age, Height and Weight

How these numbers are used is in [[rangoric-srd/rules/Alignment and Description#Vital Statistics|Vital Statistics]]. Starting age dice are by [[rangoric-srd/rules/Alignment and Description#^starting-age-groups|class group]]; each age category brings the [[rangoric-srd/rules/Alignment and Description#^aging-effects|aging effects]].

| Adulthood | Intuitive | Self-Taught | Trained |
| --------- | --------- | ----------- | ------- |
| 60 years  | +4d6      | +6d6        | +8d6    |

| Middle Age | Old       | Venerable | Maximum Age |
| ---------- | --------- | --------- | ----------- |
| 150 years  | 200 years | 250 years | +6d% years  |

| Gender | Base Height | Height Modifier | Base Weight | Weight Modifier |
| ------ | ----------- | --------------- | ----------- | --------------- |
| Male   | 4 ft. 0 in. | +2d6            | 150 lb.     | × 7 lb.         |
| Female | 3 ft. 9 in. | +2d6            | 120 lb.     | × 7 lb.         |

## Description

Oreads are humans whose ancestry includes the touch of an elemental being of earth somewhere along the line, often that of a shaitan genie. Stoic and contemplative, oreads are a race not easily moved, yet almost unstoppable when spurred to action. They remain a mystery to most of the world thanks to their reclusive nature, but those who seek them out in their secluded mountain hideaways find oreads to be quiet, dependable, and protective of their friends.

**Physical Description**: Oreads are strong and solidly built, with skin and hair colored stony shades of black, brown, gray, or white. While all oreads appear vaguely earthy, a few bear more pronounced signs of their elemental heritage—skin that shines like polished onyx, rocky outcroppings protruding from their flesh, glowing gemstones for eyes, or hair like crystalline spikes. They often dress in earthy tones, wearing practical clothing well suited to vigorous physical activity and preferring fresh flowers, simple gemstones, and other natural accents to complex manufactured jewelry.

**Society**: As a minor offshoot of the human ancestry, oreads have no real established society of their own. Instead, most oreads grow up in human communities learning the customs of their parents. Adult oreads have a well-deserved reputation among other ancestries for being hermits and loners. Few take well to the bustle of city life, preferring instead to spend their days in quiet contemplation atop some remote mountain peak or deep below the earth in a secluded cavern. Oreads with a greater tolerance for life among humans often join the city watch, or find some other way to serve their community in a position of responsibility.

**Relations**: Oreads feel comfortable in the company of dwarves, with whom they have much in common. They find gnomes too strange and many halflings far too brash, and so avoid these ancestries in general. Oreads gladly associate with half-orcs and half-elves, feeling a sense of kinship with the other part-human ancestries despite inevitable personality conflicts. Among the elemental-touched ancestries, oreads have few friends but no true enemies.

**Alignment and Religion**: Oreads are, perhaps above all else, set in their ways, and any disruption of their routine is met with quiet disapproval. Oreads are fiercely protective of their friends, but don't seem particularly concerned with the well-being of those outside their small circle of acquaintances. As such, most oreads are lawful neutral. Religious life comes easily to the earth-touched. They appreciate the quiet, contemplative life of the monastic order, and most dedicate themselves to the worship of earth- or nature-related deities.

**Adventurers**: Oreads are initially hesitant adventurers. They dislike leaving their homes and don't handle the shock of new experiences well. Usually it takes some outside force to rouse oreads into action, often by threatening their homes, lives, or friends. Once the initial threat is dealt with, however, oreads often find they've grown accustomed to the adventuring life, and continue to pursue it through the rest of their days. Oreads make good [[rangoric-srd/classes/Monk|monks]] and [[rangoric-srd/classes/Fighter|fighters]] thanks to their prodigious strength and self-discipline.

## Alternate Ancestry Traits

An oread can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                              | Replaces           |
| ---------------------------------------------------------------------------------- | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Crystalline Form\|Crystalline Form]]     | Earth affinity     |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Insight\|Earth Insight]]       | Earth affinity     |
| [[rangoric-srd/ancestries/ancestry-traits/Ferrous Growth\|Ferrous Growth]]         | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Fertile Soil\|Fertile Soil]]             | Earth affinity     |
| [[rangoric-srd/ancestries/ancestry-traits/Granite Skin\|Granite Skin]]             | Energy resistance  |
| [[rangoric-srd/ancestries/ancestry-traits/Mountain-Born\|Mountain-Born]]           | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Vitality\|Stone in the Blood]] | Earth affinity     |
| [[rangoric-srd/ancestries/ancestry-traits/Treacherous Earth\|Treacherous Earth]]   | Spell-like ability |

## Class Bonuses

An oread gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Oread]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                     | Class                                       |
| --------------------------------------------------------------------------------------------- | ------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/summoner/Shaitan Binder (Archetype)\|Shaitan Binder]] | [[rangoric-srd/classes/Summoner\|Summoner]] |
| [[rangoric-srd/class-options/archetypes/monk/Student of Stone (Archetype)\|Student of Stone]] | [[rangoric-srd/classes/Monk\|Monk]]         |
