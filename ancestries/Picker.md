---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-04
cards:
  - id: picker
    name: "Picker"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: reptilian
    effects:
      - on: Speed
        type: base
        magnitude: 20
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
        cards: [picker-dexterity, picker-intelligence, picker-constitution, picker-wisdom, low-light-vision, picker-skilled, picker-detect-magic, picker-enhanced-memory]
      - id: languages
        name: "Languages"
        capacity:
          - tag: language
            value: unlimited
        cards: [language-common, language-draconic]
  - id: picker-dexterity
    name: "Picker Dexterity +2"
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: picker-intelligence
    name: "Picker Intelligence +2"
    on: Intelligence
    type: ancestry
    magnitude: 2
  - id: picker-constitution
    name: "Picker Constitution -2"
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: picker-wisdom
    name: "Picker Wisdom -2"
    on: Wisdom
    type: ancestry
    magnitude: -2
  - id: picker-skilled
    name: "Skilled"
    effects:
      - on: Appraise
        type: ancestry
        magnitude: 2
      - on: Sleight of Hand
        type: ancestry
        magnitude: 2
  - id: picker-detect-magic
    name: "Detect Magic"
  - id: picker-enhanced-memory
    name: "Enhanced Memory"
---

## Pickers

Type: [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] ([[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^reptilian|reptilian]])
Size: [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
Base Speed: 20ft
Ability Scores: +2 Dexterity, +2 Intelligence, -2 Constitution, -2 Wisdom
Ancestry Traits:

- Low-Light Vision: Pickers have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- Skilled: Pickers have a +2 ancestry bonus on [[rangoric-srd/skills/Appraise|Appraise]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks.
- Detect Magic: Pickers can use _[[rangoric-srd/spells/Detect Magic|detect magic]]_ at will as a spell-like ability (caster level equal to the picker's character level).
- Enhanced Memory: A picker can recall with great precision every detail that it knows about any object of interest that it has seen, heard of, or read about. This only applies to items; a picker's memory is normal in regards to everything else.

Languages:

- [[rangoric-srd/languages/Common|Common]]
- Draconic

Bonus Languages:

- Dover
- [[rangoric-srd/languages/Dwarven|Dwarven]]
- Elven
- [[rangoric-srd/languages/Undercommon|Undercommon]]

### Description

Pickers are easily adaptable as player characters. They are commonly [[rangoric-srd/classes/Rogue|rogues]], although some prefer wizardry. Their looks, ways and camps are described with the [[rangoric-srd/monsters/Picker|picker]].
