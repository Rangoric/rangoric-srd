---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: deception-patron
    name: "Deception Patron"
    tags: [option-type/patron]
  - id: deception-patron-spell-1
    base: witch-patron-spell
    name: "Deception Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ventriloquism]
  - id: deception-patron-spell-2
    base: witch-patron-spell
    name: "Deception Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-invisibility]
  - id: deception-patron-spell-3
    base: witch-patron-spell
    name: "Deception Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-blink]
  - id: deception-patron-spell-4
    base: witch-patron-spell
    name: "Deception Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-confusion]
  - id: deception-patron-spell-5
    base: witch-patron-spell
    name: "Deception Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-passwall]
  - id: deception-patron-spell-6
    base: witch-patron-spell
    name: "Deception Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-programmed-image]
  - id: deception-patron-spell-7
    base: witch-patron-spell
    name: "Deception Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-invisibility-mass]
  - id: deception-patron-spell-8
    base: witch-patron-spell
    name: "Deception Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-scintillating-pattern]
  - id: deception-patron-spell-9
    base: witch-patron-spell
    name: "Deception Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: deception-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-time-stop]
---

# Deception Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                | Brief Description                                   |
| ----------- | -------------------------------------------------------------------- | --------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Ventriloquism\|Ventriloquism]]                 | Throws voice for 1 min./level.                      |
| 4th         | [[rangoric-srd/spells/Invisibility\|Invisibility]]                   |                                                     |
| 6th         | [[rangoric-srd/spells/Blink\|Blink]]                                 | You randomly vanish and reappear for 1 round/level. |
| 8th         | [[rangoric-srd/spells/Confusion\|Confusion]]                         | Subjects behave oddly for 1 round/level.            |
| 10th        | [[rangoric-srd/spells/Passwall\|Passwall]]                           | Creates passage through wood or stone wall.         |
| 12th        | [[rangoric-srd/spells/Programmed Image\|Programmed Image]]           | As major image, plus triggered by event.            |
| 14th        | [[rangoric-srd/spells/Invisibility, Mass\|Mass Invisibility]]        | As invisibility, but affects all in range.          |
| 16th        | [[rangoric-srd/spells/Scintillating Pattern\|Scintillating Pattern]] |                                                     |
| 18th        | [[rangoric-srd/spells/Time Stop\|Time Stop]]                         | You act freely for 1d4+1 rounds.                    |
