---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
kind: "Humanoid (avian)"
ability-scores: "+2 Dex, +2 Wis, –2 Con"
size: "Small"
speed: "20 ft., fly 60 ft. (average)"
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: vogel
    name: "Vogel"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: avian
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dover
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
        for: language-sylvan
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/vogel-base-speed
            value: 1
          - tag: ancestry-slot/vogel-dexterity
            value: 1
          - tag: ancestry-slot/vogel-wisdom
            value: 1
          - tag: ancestry-slot/vogel-constitution
            value: 1
          - tag: ancestry-slot/vogel-natural-armor
            value: 1
          - tag: ancestry-slot/vogel-fly-speed
            value: 1
          - tag: ancestry-slot/vogel-languages
            value: 1
        cards: [vogel-base-speed, vogel-dexterity, vogel-wisdom, vogel-constitution, vogel-natural-armor, vogel-fly-speed, vogel-languages]
  - id: vogel-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/vogel-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: vogel-dexterity
    name: "Vogel Dexterity +2"
    tags: [ancestry-slot/vogel-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: vogel-wisdom
    name: "Vogel Wisdom +2"
    tags: [ancestry-slot/vogel-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: vogel-constitution
    name: "Vogel Constitution -2"
    tags: [ancestry-slot/vogel-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: vogel-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/vogel-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: vogel-fly-speed
    name: "Fly Speed"
    tags: [ancestry-slot/vogel-fly-speed]
    effects:
      - on: Fly Maneuverability
        type: base
        magnitude: 0
      - on: Acrobatics
        type: class-skill
        magnitude: 1
  - id: vogel-languages
    name: "Languages"
    tags: [ancestry-slot/vogel-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-vogel]
---

# Vogel

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (avian)_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Wis, –2 Con
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft., fly 60 ft. (average)

## Ancestry Traits

- **Natural Armor**: Vogels have a +1 natural armor bonus.
- **Fly Speed**: Vogels have a fly speed of 60 feet (average maneuverability), which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], with flying as a use of [[rangoric-srd/skills/Acrobatics#Flying|Acrobatics]]. A vogel cannot carry more than a light load and still fly.

**Languages**: [[rangoric-srd/languages/Common|Common]], Vogel

**Bonus Languages**: Dover, Draconic, Elven, Sylvan

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Vogels are well suited as a PC ancestry. Most vogels advance as [[rangoric-srd/classes/Cleric|clerics]] or [[rangoric-srd/classes/Fighter|fighters]], although many become [[rangoric-srd/classes/Ranger|rangers]] and [[rangoric-srd/classes/Wizard|wizards]]. Other classes are always possible, but not within the normal vogel society. Their looks, ways and islands are described with the [[rangoric-srd/monsters/Vogel|vogel]].
