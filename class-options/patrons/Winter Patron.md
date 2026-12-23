---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: winter-patron
    name: "Winter Patron"
    tags: [option-type/patron]
  - id: winter-patron-spell-1
    base: witch-patron-spell
    name: "Winter Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-unshakable-chill]
  - id: winter-patron-spell-2
    base: witch-patron-spell
    name: "Winter Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-resist-energy]
  - id: winter-patron-spell-3
    base: witch-patron-spell
    name: "Winter Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ice-storm]
  - id: winter-patron-spell-4
    base: witch-patron-spell
    name: "Winter Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-wall-of-ice]
  - id: winter-patron-spell-5
    base: witch-patron-spell
    name: "Winter Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cone-of-cold]
  - id: winter-patron-spell-6
    base: witch-patron-spell
    name: "Winter Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-freezing-sphere]
  - id: winter-patron-spell-7
    base: witch-patron-spell
    name: "Winter Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-control-weather]
  - id: winter-patron-spell-8
    base: witch-patron-spell
    name: "Winter Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-polar-ray]
  - id: winter-patron-spell-9
    base: witch-patron-spell
    name: "Winter Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: winter-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-polar-midnight]
---

# Winter Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                            | Brief Description                                                                    |
| ----------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 2nd         | [[rangoric-srd/spells/Unshakable Chill\|Unshakable Chill]]       | Target is afflicted with severe cold.                                                |
| 4th         | [[rangoric-srd/spells/Resist Energy\|Resist Energy]] (cold only) | Ignores 10 (or more) points of damage/attack from specified energy type.             |
| 6th         | [[rangoric-srd/spells/Ice Storm\|Ice Storm]]                     | Hail deals 5d6 damage in cylinder 40 ft. across.                                     |
| 8th         | [[rangoric-srd/spells/Wall of Ice\|Wall of Ice]]                 | Ice plane creates wall with 15 hp +1/level, or hemisphere can trap creatures inside. |
| 10th        | [[rangoric-srd/spells/Cone of Cold\|Cone of Cold]]               | 1d6/level cold damage.                                                               |
| 12th        | [[rangoric-srd/spells/Freezing Sphere\|Freezing Sphere]]         | Freezes water or deals cold damage.                                                  |
| 14th        | [[rangoric-srd/spells/Control Weather\|Control Weather]]         | Changes weather in local area.                                                       |
| 16th        | [[rangoric-srd/spells/Polar Ray\|Polar Ray]]                     | Ranged touch attack deals 1d6/level cold damage and 1d4 Dex drain.                   |
| 18th        | [[rangoric-srd/spells/Polar Midnight\|Polar Midnight]]           | Cold darkness paralyzes and deals damage.                                            |
