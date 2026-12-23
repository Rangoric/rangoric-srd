---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: death-patron
    name: "Death Patron"
    tags: [option-type/patron]
  - id: death-patron-spell-1
    base: witch-patron-spell
    name: "Death Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-deathwatch]
  - id: death-patron-spell-2
    base: witch-patron-spell
    name: "Death Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-blessing-of-courage-and-life]
  - id: death-patron-spell-3
    base: witch-patron-spell
    name: "Death Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-speak-with-dead]
  - id: death-patron-spell-4
    base: witch-patron-spell
    name: "Death Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-rest-eternal]
  - id: death-patron-spell-5
    base: witch-patron-spell
    name: "Death Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-suffocation]
  - id: death-patron-spell-6
    base: witch-patron-spell
    name: "Death Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-circle-of-death]
  - id: death-patron-spell-7
    base: witch-patron-spell
    name: "Death Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-finger-of-death]
  - id: death-patron-spell-8
    base: witch-patron-spell
    name: "Death Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-symbol-of-death]
  - id: death-patron-spell-9
    base: witch-patron-spell
    name: "Death Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: death-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-power-word-kill]
---

# Death Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                              | Brief Description                                  |
| ----------- | ---------------------------------------------------------------------------------- | -------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Deathwatch\|Deathwatch]]                                     | Reveals how near death subjects within 30 ft. are. |
| 4th         | [[rangoric-srd/spells/Blessing of Courage and Life\|Blessing of Courage and Life]] | Grants a +2 bonus on defenses vs. fear and death.  |
| 6th         | [[rangoric-srd/spells/Speak with Dead\|Speak with Dead]]                           | Corpse answers one question/two levels.            |
| 8th         | [[rangoric-srd/spells/Rest Eternal\|Rest Eternal]]                                 | Dead creature cannot be revived.                   |
| 10th        | [[rangoric-srd/spells/Suffocation\|Suffocation]]                                   | Target quickly suffocates to death.                |
| 12th        | [[rangoric-srd/spells/Circle of Death\|Circle of Death]]                           | Kills 1d4/level HD of creatures.                   |
| 14th        | [[rangoric-srd/spells/Finger of Death\|Finger of Death]]                           | Kills one subject.                                 |
| 16th        | [[rangoric-srd/spells/Symbol of Death\|Symbol of Death]]                           | Triggered rune slays nearby creatures.             |
| 18th        | [[rangoric-srd/spells/Power Word Kill\|Power Word Kill]]                           | Kills one creature with 100 hp or less.            |
