---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
cards:
  - id: valco
    name: "Valco"
    tags: [ancestry]
    size: medium
    creature-type: humanoid
    creature-subtype: caprine
    effects:
      - on: Speed
        type: base
        magnitude: 30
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
        cards: [valco-strength, valco-constitution, valco-dexterity, valco-charisma, low-light-vision, valco-natural-armor, valco-hardy]
      - id: languages
        name: "Languages"
        capacity:
          - tag: language
            value: unlimited
        cards: [language-common, language-valco]
  - id: valco-strength
    name: "Valco Strength +2"
    on: Strength
    type: ancestry
    magnitude: 2
  - id: valco-constitution
    name: "Valco Constitution +2"
    on: Constitution
    type: ancestry
    magnitude: 2
  - id: valco-dexterity
    name: "Valco Dexterity -2"
    on: Dexterity
    type: ancestry
    magnitude: -2
  - id: valco-charisma
    name: "Valco Charisma -2"
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: valco-natural-armor
    name: "Natural Armor"
    on: AC
    type: natural-armor
    magnitude: 1
  - id: valco-hardy
    name: "Hardy"
---

## Valcos

Type: [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (caprine)
Size: Medium
Base Speed: 30ft
Ability Scores: +2 Strength, +2 Constitution, -2 Dexterity, -2 Charisma
Ancestry Traits:

- Low-Light Vision: Valcos have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- Natural Armor: Valcos have a +1 natural armor bonus.
- Hardy: Valcos are able to eat and derive sustenance from nearly any organic substance. Valcos also have a +2 ancestry bonus to all their Defenses against poison or disease.

Languages:

- [[rangoric-srd/languages/Common|Common]]
- Valco

Bonus Languages:

- Dover
- Elven
- Picker
- Sylvan
- [[rangoric-srd/languages/Undercommon|Undercommon]]

### Description

Valcos are suitable to be used as PCs. Most valco characters are [[rangoric-srd/classes/Fighter|fighters]], although some are [[rangoric-srd/classes/Druid|druids]], a few are [[rangoric-srd/classes/Rogue|rogues]], and even fewer are [[rangoric-srd/classes/Sorcerer|sorcerers]]. Their looks, ways and camps are described with the [[rangoric-srd/monsters/Valco|valco]].
