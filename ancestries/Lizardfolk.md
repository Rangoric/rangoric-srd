---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "Humanoid (reptilian)"
ability-scores: "+2 Str, +2 Con"
size: "Medium"
speed: "30 ft., swim 30 ft."
image: "[[rangoric-art/pictures/ancestry-lizardfolk.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: lizardfolk
    name: "Lizardfolk"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: reptilian
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-gnoll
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
          - tag: ancestry-slot/lizardfolk-base-speed
            value: 1
          - tag: ancestry-slot/lizardfolk-strength
            value: 1
          - tag: ancestry-slot/lizardfolk-constitution
            value: 1
          - tag: ancestry-slot/lizardfolk-natural-armor
            value: 1
          - tag: ancestry-slot/lizardfolk-natural-weapons
            value: 1
          - tag: ancestry-slot/lizardfolk-swim-speed
            value: 1
          - tag: ancestry-slot/lizardfolk-languages
            value: 1
        cards: [lizardfolk-base-speed, lizardfolk-strength, lizardfolk-constitution, lizardfolk-natural-armor, lizardfolk-natural-weapons, lizardfolk-swim-speed, lizardfolk-languages]
  - id: lizardfolk-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/lizardfolk-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: lizardfolk-strength
    name: "Lizardfolk Strength +2"
    tags: [ancestry-slot/lizardfolk-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: lizardfolk-constitution
    name: "Lizardfolk Constitution +2"
    tags: [ancestry-slot/lizardfolk-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: lizardfolk-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/lizardfolk-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: lizardfolk-natural-weapons
    name: "Natural Weapons"
    tags: [ancestry-slot/lizardfolk-natural-weapons]
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [lizardfolk-bite, claw, claw-second]
  - id: lizardfolk-bite
    base: bite
    name: "Bite"
    counts-as: bite
    die-sides: 3
  - id: lizardfolk-swim-speed
    name: "Swim Speed"
    tags: [ancestry-slot/lizardfolk-swim-speed]
  - id: lizardfolk-languages
    name: "Languages"
    tags: [ancestry-slot/lizardfolk-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-draconic]
---

# Lizardfolk

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^reptilian|reptilian]])_

![[rangoric-art/pictures/ancestry-lizardfolk.png|300]]

- **Ability Scores** +2 Str, +2 Con
- **Size** Medium
- **Speed** 30 ft., swim 30 ft.

## Ancestry Traits

- **Natural Armor**: Lizardfolk have tough scaly skin, granting them a +1 natural armor bonus.
- **Natural Weapons**: Lizardfolk have a bite attack that deals 1d3 points of damage, a primary attack, or a secondary attack if the lizardfolk is wielding manufactured weapons, and two claw attacks that deal 1d4 points of damage, which are primary natural attacks (see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]).
- **Swim Speed**: Lizardfolk have a swim speed of 30 feet (along with the +8 ancestry bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim a swim speed affords; see [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]]).

**Languages**: Draconic

**Bonus Languages**: Aquan, [[rangoric-srd/languages/Common|Common]], Gnoll, [[rangoric-srd/languages/Goblin|Goblin]], [[rangoric-srd/languages/Orc|Orc]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

The lizardfolk is built as an example ancestry and described no further; what lizardfolk are like, and their size, is in the monster [[rangoric-srd/monsters/lizardfolk/Lizardfolk|Lizardfolk]] entry.
