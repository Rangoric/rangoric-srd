---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: healing-patron
    name: "Healing Patron"
    tags: [option-type/patron]
  - id: healing-patron-spell-1
    base: witch-patron-spell
    name: "Healing Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-remove-fear]
  - id: healing-patron-spell-2
    base: witch-patron-spell
    name: "Healing Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-restoration-lesser]
  - id: healing-patron-spell-3
    base: witch-patron-spell
    name: "Healing Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-remove-disease]
  - id: healing-patron-spell-4
    base: witch-patron-spell
    name: "Healing Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-restoration]
  - id: healing-patron-spell-5
    base: witch-patron-spell
    name: "Healing Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cleanse]
  - id: healing-patron-spell-6
    base: witch-patron-spell
    name: "Healing Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-pillar-of-life]
  - id: healing-patron-spell-7
    base: witch-patron-spell
    name: "Healing Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-restoration-greater]
  - id: healing-patron-spell-8
    base: witch-patron-spell
    name: "Healing Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cure-critical-wounds-mass]
  - id: healing-patron-spell-9
    base: witch-patron-spell
    name: "Healing Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: healing-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-true-resurrection]
---

# Healing Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                         | Brief Description                                                                           |
| ----------- | ----------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Remove Fear\|Remove Fear]]                              | Suppresses fear or gives +4 on defenses against fear for one subject + one per four levels. |
| 4th         | [[rangoric-srd/spells/Restoration, Lesser\|Lesser Restoration]]               | Dispels magical ability penalty or repairs 1d4 ability damage.                              |
| 6th         | [[rangoric-srd/spells/Remove Disease\|Remove Disease]]                        | Cures all diseases affecting subject.                                                       |
| 8th         | [[rangoric-srd/spells/Restoration\|Restoration]]                              | Removes negative levels and ability drain.                                                  |
| 10th        | [[rangoric-srd/spells/Cleanse\|Cleanse]]                                      | As heal, but only cures 4d8 damage +1/level (max +25).                                      |
| 12th        | [[rangoric-srd/spells/Pillar of Life\|Pillar of Life]]                        | Created pillar heals 2d8 + 1/level (max +20).                                               |
| 14th        | [[rangoric-srd/spells/Restoration, Greater\|Greater Restoration]]             | As restoration, plus removes all negative levels and restores all ability scores.           |
| 16th        | [[rangoric-srd/spells/Cure Critical Wounds, Mass\|Mass Cure Critical Wounds]] | Cures 4d8 damage +1/level for many creatures.                                               |
| 18th        | [[rangoric-srd/spells/True Resurrection\|True Resurrection]]                  | As resurrection, plus remains aren’t needed.                                                |
