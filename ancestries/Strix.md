---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (strix)"
ability-scores: "+2 Dex, –2 Cha"
size: "Medium"
speed: "30 ft., fly 60 ft. (average)"
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: strix
    name: "Strix"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: strix
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-auran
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
        for: language-giant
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
        for: language-infernal
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/strix-base-speed
            value: 1
          - tag: ancestry-slot/strix-dexterity
            value: 1
          - tag: ancestry-slot/strix-charisma
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/strix-suspicious
            value: 1
          - tag: ancestry-slot/strix-hatred
            value: 1
          - tag: ancestry-slot/strix-fly-speed
            value: 1
          - tag: ancestry-slot/strix-nocturnal
            value: 1
          - tag: ancestry-slot/strix-languages
            value: 1
        cards: [strix-base-speed, strix-dexterity, strix-charisma, low-light-vision, darkvision, strix-suspicious, strix-hatred, strix-fly-speed, strix-nocturnal, strix-languages]
      - id: class-bonuses
        name: "Class Bonuses"
        cards: [strix-fighter-bonus]
  - id: strix-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/strix-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: strix-dexterity
    name: "Strix Dexterity +2"
    tags: [ancestry-slot/strix-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: strix-charisma
    name: "Strix Charisma -2"
    tags: [ancestry-slot/strix-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: strix-suspicious
    name: "Suspicious"
    tags: [ancestry-slot/strix-suspicious]
  - id: strix-hatred
    name: "Hatred"
    tags: [ancestry-slot/strix-hatred]
    on: Attack
    type: ancestry
    magnitude: 1
    for-query: query-foe-human
  - id: strix-fly-speed
    name: "Fly Speed"
    tags: [ancestry-slot/strix-fly-speed]
    effects:
      - on: Fly Maneuverability
        type: base
        magnitude: 0
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: strix-nocturnal
    name: "Nocturnal"
    tags: [ancestry-slot/strix-nocturnal]
  - id: strix-languages
    name: "Languages"
    tags: [ancestry-slot/strix-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-strix]
---

# Strix

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^strix|strix]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, –2 Cha
- **Size** Medium
- **Speed** 30 ft., fly 60 ft. (average)

## Ancestry Traits

- **Senses**: Strix have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]] and can see in the dark up to 60 feet (see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]]).
- **Suspicious**: Strix receive a +2 ancestry bonus on defenses against illusion spells and effects.
- **Hatred**: Strix receive a +1 ancestry bonus on attack rolls against humanoid creatures with the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human subtype]] because of their special training against these hated foes.
- **Fly Speed**: Strix have a fly speed of 60 feet (average maneuverability), which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], with flying as a use of [[rangoric-srd/skills/Acrobatics#Flying|Acrobatics]].
- **Nocturnal**: Strix gain a +2 ancestry bonus on [[rangoric-srd/skills/Perception|Perception]] and [[rangoric-srd/skills/Stealth|Stealth]] checks in dim light or darkness.

**Languages**: Strix

**Bonus Languages**: Auran, [[rangoric-srd/languages/Common|Common]], Draconic, [[rangoric-srd/languages/Giant|Giant]], [[rangoric-srd/languages/Gnome|Gnome]], [[rangoric-srd/languages/Goblin|Goblin]], Infernal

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
| Male   | 5 ft. 4 in. | +2d8            | 125 lb.     | × 5 lb.         |
| Female | 5 ft. 2 in. | +2d8            | 115 lb.     | × 5 lb.         |

## Description

Human neighbors tell horrific tales of slaughter woven with frightened suspicion when speaking of strix. Strix, however, tell a tale of encroachment and a struggle for land and resources. For ages, humans invaded strix lands fighting bloody battles against the fierce, black-skinned creatures they thought to be winged devils. Over time, strix have developed a hatred for humankind and now fiercely protect their dwindling numbers.

## Alternate Ancestry Traits

A strix can take any of these in place of the traits they replace (see [[rangoric-srd/ancestries/PC Ancestries#Alternate Ancestry Traits|alternate ancestry traits]]).

| Trait                                                                  | Replaces                |
| ---------------------------------------------------------------------- | ----------------------- |
| [[rangoric-srd/ancestries/ancestry-traits/Dayguard\|Dayguard]]         | Nocturnal               |
| [[rangoric-srd/ancestries/ancestry-traits/Frightening\|Frightening]]   | Nocturnal               |
| [[rangoric-srd/ancestries/ancestry-traits/Nimble\|Nimble]]             | Suspicious              |
| [[rangoric-srd/ancestries/ancestry-traits/Tough\|Tough]]               | Suspicious              |
| [[rangoric-srd/ancestries/ancestry-traits/Wing-Clipped\|Wing-Clipped]] | Modifies: the fly speed |

## Class Bonuses

A strix gains these [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonuses]] for each level in the class each one names.

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Strix]]

## Ancestry Archetypes

The [[rangoric-srd/class-options/archetypes/Archetypes#Ancestry Archetypes|ancestry archetypes]] available to members of this ancestry.

| Archetype                                                                                          | Class                                     |
| -------------------------------------------------------------------------------------------------- | ----------------------------------------- |
| [[rangoric-srd/class-options/archetypes/fighter/Airborne Ambusher (Archetype)\|Airborne Ambusher]] | [[rangoric-srd/classes/Fighter\|Fighter]] |
