---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Outsider (native)"
ability-scores: "+2 Dex, +2 Cha, –2 Wis"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: ifrit
    name: "Ifrit"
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
        for: language-terran
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/ifrit-base-speed
            value: 1
          - tag: ancestry-slot/ifrit-dexterity
            value: 1
          - tag: ancestry-slot/ifrit-charisma
            value: 1
          - tag: ancestry-slot/ifrit-wisdom
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/ifrit-energy-resistance
            value: 1
          - tag: ancestry-slot/ifrit-spell-like-ability
            value: 1
          - tag: ancestry-slot/ifrit-fire-affinity
            value: 1
          - tag: ancestry-slot/ifrit-languages
            value: 1
        cards: [ifrit-base-speed, ifrit-dexterity, ifrit-charisma, ifrit-wisdom, darkvision, ifrit-energy-resistance, ifrit-spell-like-ability, ifrit-fire-affinity, ifrit-languages]
  - id: ifrit-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/ifrit-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: ifrit-dexterity
    name: "Ifrit Dexterity +2"
    tags: [ancestry-slot/ifrit-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: ifrit-charisma
    name: "Ifrit Charisma +2"
    tags: [ancestry-slot/ifrit-charisma]
    on: Charisma
    type: ancestry
    magnitude: 2
  - id: ifrit-wisdom
    name: "Ifrit Wisdom -2"
    tags: [ancestry-slot/ifrit-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: ifrit-energy-resistance
    name: "Energy Resistance"
    tags: [ancestry-slot/ifrit-energy-resistance]
    on: fire
    type: resistance
    magnitude: 5
  - id: ifrit-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/ifrit-spell-like-ability]
  - id: ifrit-fire-affinity
    name: "Fire Affinity"
    tags: [ancestry-slot/ifrit-fire-affinity]
  - id: ifrit-languages
    name: "Languages"
    tags: [ancestry-slot/ifrit-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-ignan]
---

# Ifrit

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^outsider|Outsider]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^native|native]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Cha, –2 Wis
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Ifrits can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Energy Resistance**: Ifrits have fire resistance 5 (see [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance to energy]]).
- **Spell-Like Ability**: _[[rangoric-srd/spells/Burning Hands|Burning hands]]_ 1/day (caster level equal to the ifrit's character level).
- **Fire Affinity**: Ifrit [[rangoric-srd/classes/Sorcerer|sorcerers]] with the [[rangoric-srd/class-options/bloodlines/Elemental Bloodline|elemental (fire) bloodline]] treat their Charisma score as 2 points higher for all sorcerer spells and class abilities. Ifrit spellcasters with the [[rangoric-srd/class-options/domains/Fire Domain|Fire domain]] use their domain powers and spells at +1 caster level.

**Languages**: [[rangoric-srd/languages/Common|Common]], Ignan

**Bonus Languages**: Aquan, Auran, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Gnome|Gnome]], Halfling, [[rangoric-srd/languages/Terran|Terran]]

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
| Male   | 5 ft. 2 in. | +2d8            | 110 lb.     | × 5 lb.         |
| Female | 5 ft. 0 in. | +2d8            | 90 lb.      | × 5 lb.         |

## Description

Humans whose ancestry includes beings of elemental fire such as efreet, ifrits are a passionate and fickle ancestry. No ifrit is satisfied with a sedentary life; like a wildfire, ifrits must keep moving or burn away into nothingness. Ifrits not only adore flames, but personify multiple aspects of them as well, embodying both fire's dynamic, ever-changing energy and its destructive, pitiless nature.

**Physical Description**: Ifrits vary in appearance as widely as their elemental ancestors do. Most have pointy ears, red or mottled horns on the brow, and hair that flickers and waves as if it were aflame. Some possess skin the color of polished brass or have charcoal-hued scales covering their arms and legs. Ifrits favor revealing and ostentatious clothing in bright oranges and reds, preferably paired with gaudy jewelry.

**Society**: Ifrits are most often born into human communities, and rarely form societies of their own. Those who grow up in a city are almost always imprisoned or driven off before they reach adulthood; most are simply too hot-headed and independent to fit into civilized society, and their predilection toward pyromania doesn't endear them to the local authorities. Those born into nomadic or tribal societies fare much better, since ifrits' instinctive urge to explore and conquer their surroundings can easily earn them a place among their tribe's leadership.

**Relations**: Even the best-natured ifrits tend to view other individuals as tools to use as they see fit, and as such they get along best with ancestries they can charm or browbeat into submission. Half-elves and gnomes often find themselves caught up in an ifrit's schemes, while halflings, half-orcs, and dwarves usually bridle at ifrits' controlling nature. Strangely, ifrits sometimes form incredibly close bonds with elves, whose calm, aloof nature seems to counterbalance an ifrit's impulsiveness. Most ifrits refuse to associate with sylphs, but are otherwise on peaceable terms with the other elemental-touched ancestries.

**Alignment and Religion**: Ifrits are a dichotomous people—on one hand, fiercely independent, and on the other, imperious and demanding. They are often accused of being morally impoverished, but their troublemaking behavior is rarely motivated by true malice. Ifrits are usually lawful neutral or chaotic neutral, with a few falling into true neutrality. Most ifrits lack the mindset to follow a god's teachings, and resent the strictures placed on them by organized faith. When ifrits do take to worship (usually venerating a fire-related deity), they prove to be zealous and devoted followers.

**Adventurers**: Ifrits adventure for the sheer thrill of it and for the chance to test their skill against worthy foes, but most of all they adventure in search of power. Once ifrits dedicate themselves to a task, they pursue it unflinchingly, never stopping to consider the dangers ahead of them. When this brashness finally catches up with them, ifrits often rely on sorcery or bardic magic to combat their resulting troubles.

## Alternate Ancestry Traits

An ifrit can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                             | Replaces           |
| --------------------------------------------------------------------------------- | ------------------ |
| [[rangoric-srd/ancestries/ancestry-traits/Desert Mirage\|Desert Mirage]]          | Fire affinity      |
| [[rangoric-srd/ancestries/ancestry-traits/Efreeti Magic\|Efreeti Magic]]          | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Vitality\|Fire in the Blood]] | Fire affinity      |
| [[rangoric-srd/ancestries/ancestry-traits/Elemental Insight\|Fire Insight]]       | Fire affinity      |
| [[rangoric-srd/ancestries/ancestry-traits/Fire-Starter\|Fire-Starter]]            | Fire affinity      |
| [[rangoric-srd/ancestries/ancestry-traits/Forge-Hardened\|Forge-Hardened]]        | Spell-like ability |
| [[rangoric-srd/ancestries/ancestry-traits/Hypnotic\|Hypnotic]]                    | Fire affinity      |
| [[rangoric-srd/ancestries/ancestry-traits/Wildfire Heart\|Wildfire Heart]]        | Energy resistance  |

## Class Bonuses

An ifrit gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Ifrit]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                               | Class                                                   |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------- |
| [[rangoric-srd/class-options/archetypes/sorcerer/Wishcrafter (Archetype)\|Wishcrafter]] | [[rangoric-srd/classes/Sorcerer\|Sorcerer]]             |
| [[rangoric-srd/class-options/archetypes/inquisitor/Immolator (Archetype)\|Immolator]]   | [[rangoric-srd/classes/Inquisitor (Class)\|Inquisitor]] |
