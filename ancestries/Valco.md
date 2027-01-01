---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
kind: "Humanoid (caprine)"
ability-scores: "+2 Str, +2 Con, –2 Dex, –2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: valco
    name: "Valco"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: caprine
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dover
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-picker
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
          - tag: ancestry-slot/valco-base-speed
            value: 1
          - tag: ancestry-slot/valco-strength
            value: 1
          - tag: ancestry-slot/valco-constitution
            value: 1
          - tag: ancestry-slot/valco-dexterity
            value: 1
          - tag: ancestry-slot/valco-charisma
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/valco-natural-armor
            value: 1
          - tag: ancestry-slot/valco-hardy
            value: 1
          - tag: ancestry-slot/valco-languages
            value: 1
        cards: [valco-base-speed, valco-strength, valco-constitution, valco-dexterity, valco-charisma, low-light-vision, valco-natural-armor, valco-hardy, valco-languages]
  - id: valco-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/valco-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: valco-strength
    name: "Valco Strength +2"
    tags: [ancestry-slot/valco-strength]
    on: Strength
    type: ancestry
    magnitude: 2
  - id: valco-constitution
    name: "Valco Constitution +2"
    tags: [ancestry-slot/valco-constitution]
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: valco-dexterity
    name: "Valco Dexterity -2"
    tags: [ancestry-slot/valco-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: -2
  - id: valco-charisma
    name: "Valco Charisma -2"
    tags: [ancestry-slot/valco-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: valco-natural-armor
    name: "Natural Armor"
    tags: [ancestry-slot/valco-natural-armor]
    on: AC
    type: natural-armor
    magnitude: 1
  - id: valco-hardy
    name: "Hardy"
    tags: [ancestry-slot/valco-hardy]
  - id: valco-languages
    name: "Languages"
    tags: [ancestry-slot/valco-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-valco]
---

# Valco

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (caprine)_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Str, +2 Con, –2 Dex, –2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Low-Light Vision**: Valcos have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Natural Armor**: Valcos have a +1 natural armor bonus.
- **Hardy**: Valcos are able to eat and derive sustenance from nearly any organic substance. Valcos also have a +2 ancestry bonus to all their Defenses against poison or disease.

**Languages**: [[rangoric-srd/languages/Common|Common]], Valco

**Bonus Languages**: Dover, Elven, Picker, Sylvan, [[rangoric-srd/languages/Undercommon|Undercommon]]

## Description

Valcos are suitable to be used as PCs. Most valco characters are [[rangoric-srd/classes/Fighter|fighters]], although some are [[rangoric-srd/classes/Druid|druids]], a few are [[rangoric-srd/classes/Rogue|rogues]], and even fewer are [[rangoric-srd/classes/Sorcerer|sorcerers]]. Their looks, ways and camps are described with the [[rangoric-srd/monsters/Valco|valco]].
