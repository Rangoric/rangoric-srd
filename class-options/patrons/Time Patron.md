---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: time-patron
    name: "Time Patron"
    tags: [option-type/patron]
  - id: time-patron-spell-1
    base: witch-patron-spell
    name: "Time Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ventriloquism]
  - id: time-patron-spell-2
    base: witch-patron-spell
    name: "Time Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-silence]
  - id: time-patron-spell-3
    base: witch-patron-spell
    name: "Time Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-haste]
  - id: time-patron-spell-4
    base: witch-patron-spell
    name: "Time Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-threefold-aspect]
  - id: time-patron-spell-5
    base: witch-patron-spell
    name: "Time Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-teleport]
  - id: time-patron-spell-6
    base: witch-patron-spell
    name: "Time Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-disintegrate]
  - id: time-patron-spell-7
    base: witch-patron-spell
    name: "Time Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-expend]
  - id: time-patron-spell-8
    base: witch-patron-spell
    name: "Time Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-temporal-stasis]
  - id: time-patron-spell-9
    base: witch-patron-spell
    name: "Time Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: time-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-time-stop]
---

# Time Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                      | Brief Description                                                            |
| ----------- | ---------------------------------------------------------- | ---------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Ventriloquism\|Ventriloquism]]       | Throws voice for 1 min./level.                                               |
| 4th         | [[rangoric-srd/spells/Silence\|Silence]]                   | Negates sound in 15-ft. radius.                                              |
| 6th         | [[rangoric-srd/spells/Haste\|Haste]]                       | One creature/level moves faster, +1 on attack rolls, AC, and Reflex Defense. |
| 8th         | [[rangoric-srd/spells/Threefold Aspect\|Threefold Aspect]] | Appear older or younger.                                                     |
| 10th        | [[rangoric-srd/spells/Teleport\|Teleport]]                 | Instantly transports you as far as 100 miles/level.                          |
| 12th        | [[rangoric-srd/spells/Disintegrate\|Disintegrate]]         | Makes one creature or object vanish.                                         |
| 14th        | [[rangoric-srd/spells/Expend\|Expend]]                     | Wastes creatures' limited use magical ability.                               |
| 16th        | [[rangoric-srd/spells/Temporal Stasis\|Temporal Stasis]]   | Puts subject into suspended animation.                                       |
| 18th        | [[rangoric-srd/spells/Time Stop\|Time Stop]]               | You act freely for 1d4+1 rounds.                                             |
