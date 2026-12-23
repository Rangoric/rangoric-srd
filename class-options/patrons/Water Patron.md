---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: water-patron
    name: "Water Patron"
    tags: [option-type/patron]
  - id: water-patron-spell-1
    base: witch-patron-spell
    name: "Water Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bless-water]
  - id: water-patron-spell-2
    base: witch-patron-spell
    name: "Water Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-slipstream]
  - id: water-patron-spell-3
    base: witch-patron-spell
    name: "Water Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-water-breathing]
  - id: water-patron-spell-4
    base: witch-patron-spell
    name: "Water Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-control-water]
  - id: water-patron-spell-5
    base: witch-patron-spell
    name: "Water Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-geyser]
  - id: water-patron-spell-6
    base: witch-patron-spell
    name: "Water Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-elemental-body-iii]
  - id: water-patron-spell-7
    base: witch-patron-spell
    name: "Water Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-elemental-body-iv]
  - id: water-patron-spell-8
    base: witch-patron-spell
    name: "Water Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-seamantle]
  - id: water-patron-spell-9
    base: witch-patron-spell
    name: "Water Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-tsunami]
---

# Water Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                                                | Brief Description                                |
| ----------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| 2nd         | [[rangoric-srd/spells/Bless Water\|Bless Water]] or [[rangoric-srd/spells/Curse Water\|Curse Water]] | Makes holy water. Or: Makes unholy water.        |
| 4th         | [[rangoric-srd/spells/Slipstream\|Slipstream]]                                                       | Wave boosts creature's speed.                    |
| 6th         | [[rangoric-srd/spells/Water Breathing\|Water Breathing]]                                             | Subjects can breathe underwater.                 |
| 8th         | [[rangoric-srd/spells/Control Water\|Control Water]]                                                 | Raises or lowers bodies of water.                |
| 10th        | [[rangoric-srd/spells/Geyser\|Geyser]]                                                               | Creates a geyser of boiling water.               |
| 12th        | [[rangoric-srd/spells/Elemental Body III\|Elemental Body III]] (water only)                          | You become a Small, Medium or Large elemental.   |
| 14th        | [[rangoric-srd/spells/Elemental Body IV\|Elemental Body IV]] (water only)                            | You become a Small to Huge elemental.            |
| 16th        | [[rangoric-srd/spells/Seamantle\|Seamantle]]                                                         | Sheathes you in protective water.                |
| 18th        | [[rangoric-srd/spells/Tsunami\|Tsunami]]                                                             | Huge wave damages and sweeps up all in its path. |
