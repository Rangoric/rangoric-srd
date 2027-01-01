---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-04
kind: "Humanoid (reptilian)"
ability-scores: "+2 Dex, +2 Int, –2 Con, –2 Wis"
size: "Small"
speed: "20 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: picker
    name: "Picker"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: reptilian
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dover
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
        for: language-undercommon
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/picker-base-speed
            value: 1
          - tag: ancestry-slot/picker-dexterity
            value: 1
          - tag: ancestry-slot/picker-intelligence
            value: 1
          - tag: ancestry-slot/picker-constitution
            value: 1
          - tag: ancestry-slot/picker-wisdom
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/picker-skilled
            value: 1
          - tag: ancestry-slot/picker-detect-magic
            value: 1
          - tag: ancestry-slot/picker-enhanced-memory
            value: 1
          - tag: ancestry-slot/picker-languages
            value: 1
        cards: [picker-base-speed, picker-dexterity, picker-intelligence, picker-constitution, picker-wisdom, low-light-vision, picker-skilled, picker-detect-magic, picker-enhanced-memory, picker-languages]
  - id: picker-base-speed
    name: "Base Speed 20 ft."
    tags: [ancestry-slot/picker-base-speed]
    on: Speed
    type: base
    magnitude: 20
  - id: picker-dexterity
    name: "Picker Dexterity +2"
    tags: [ancestry-slot/picker-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: picker-intelligence
    name: "Picker Intelligence +2"
    tags: [ancestry-slot/picker-intelligence]
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: picker-constitution
    name: "Picker Constitution -2"
    tags: [ancestry-slot/picker-constitution]
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: picker-wisdom
    name: "Picker Wisdom -2"
    tags: [ancestry-slot/picker-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: picker-skilled
    name: "Skilled"
    tags: [ancestry-slot/picker-skilled]
    effects:
      - on: Appraise
        type: ancestry
        magnitude: 2
      - on: Sleight of Hand
        type: ancestry
        magnitude: 2
  - id: picker-detect-magic
    name: "Detect Magic"
    tags: [ancestry-slot/picker-detect-magic]
  - id: picker-enhanced-memory
    name: "Enhanced Memory"
    tags: [ancestry-slot/picker-enhanced-memory]
  - id: picker-languages
    name: "Languages"
    tags: [ancestry-slot/picker-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-draconic]
---

# Picker

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^reptilian|reptilian]])_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +2 Dex, +2 Int, –2 Con, –2 Wis
- **Size** [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
- **Speed** 20 ft.

## Ancestry Traits

- **Low-Light Vision**: Pickers have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Skilled**: Pickers have a +2 ancestry bonus on [[rangoric-srd/skills/Appraise|Appraise]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks.
- **Detect Magic**: Pickers can use _[[rangoric-srd/spells/Detect Magic|detect magic]]_ at will as a spell-like ability (caster level equal to the picker's character level).
- **Enhanced Memory**: A picker can recall with great precision every detail that it knows about any object of interest that it has seen, heard of, or read about. This only applies to items; a picker's memory is normal in regards to everything else.

**Languages**: [[rangoric-srd/languages/Common|Common]], Draconic

**Bonus Languages**: Dover, [[rangoric-srd/languages/Dwarven|Dwarven]], Elven, [[rangoric-srd/languages/Undercommon|Undercommon]]

## Description

Pickers are easily adaptable as player characters. They are commonly [[rangoric-srd/classes/Rogue|rogues]], although some prefer wizardry. Their looks, ways and camps are described with the [[rangoric-srd/monsters/Picker|picker]].
