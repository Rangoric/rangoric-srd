---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (gnoll)"
ability-scores: "+2 Str, +2 Con"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: gnoll
    name: "Gnoll"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: gnoll
    effects:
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
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-goblin
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-orc
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/gnoll-base-speed
            value: 1
          - tag: ancestry-slot/gnoll-strength
            value: 1
          - tag: ancestry-slot/gnoll-constitution
            value: 1
          - tag: ancestry-slot/darkvision
            value: 1
          - tag: ancestry-slot/gnoll-natural-armor
            value: 1
          - tag: ancestry-slot/gnoll-languages
            value: 1
        cards: [gnoll-base-speed, gnoll-strength, gnoll-constitution, darkvision, gnoll-natural-armor, gnoll-languages]
  - id: gnoll-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/gnoll-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: gnoll-strength
    name: "Gnoll Strength +2"
    tags: [ancestry-slot/gnoll-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: gnoll-constitution
    name: "Gnoll Constitution +2"
    tags: [ancestry-slot/gnoll-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: gnoll-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/gnoll-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: gnoll-languages
    name: "Languages"
    tags: [ancestry-slot/gnoll-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-gnoll]
---

# Gnoll

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^gnoll|gnoll]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Str, +2 Con
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Gnolls can see in the dark up to 60 feet; see [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] for how it works.
- **Natural Armor**: Gnolls have a +1 natural armor bonus.

**Languages**: Gnoll

**Bonus Languages**: [[rangoric-srd/languages/Common|Common]], Draconic, Elven, [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

The gnoll is built as an example ancestry and described no further; what gnolls are like, and their size, is in the monster [[rangoric-srd/monsters/gnolls/Gnoll|Gnoll]] entry.
