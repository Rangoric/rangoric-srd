---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: occult-patron
    name: "Occult Patron"
    tags: [option-type/patron]
  - id: occult-patron-spell-1
    base: witch-patron-spell
    name: "Occult Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-detect-undead]
  - id: occult-patron-spell-2
    base: witch-patron-spell
    name: "Occult Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-command-undead]
  - id: occult-patron-spell-3
    base: witch-patron-spell
    name: "Occult Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-twilight-knife]
  - id: occult-patron-spell-4
    base: witch-patron-spell
    name: "Occult Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-black-tentacles]
  - id: occult-patron-spell-5
    base: witch-patron-spell
    name: "Occult Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-snake-staff]
  - id: occult-patron-spell-6
    base: witch-patron-spell
    name: "Occult Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-create-undead]
  - id: occult-patron-spell-7
    base: witch-patron-spell
    name: "Occult Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-waves-of-exhaustion]
  - id: occult-patron-spell-8
    base: witch-patron-spell
    name: "Occult Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-trap-the-soul]
  - id: occult-patron-spell-9
    base: witch-patron-spell
    name: "Occult Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: occult-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-gate]
---

# Occult Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                            | Brief Description                             |
| ----------- | ---------------------------------------------------------------- | --------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Detect Undead\|Detect Undead]]             | Reveals undead within 60 ft.                  |
| 4th         | [[rangoric-srd/spells/Command Undead\|Command Undead]]           | Undead creature obeys your commands.          |
| 6th         | [[rangoric-srd/spells/Twilight Knife\|Twilight Knife]]           | Floating knife attacks with you.              |
| 8th         | [[rangoric-srd/spells/Black Tentacles\|Black Tentacles]]         |                                               |
| 10th        | [[rangoric-srd/spells/Snake Staff\|Snake Staff]]                 | Transforms wood into snakes to fight for you. |
| 12th        | [[rangoric-srd/spells/Create Undead\|Create Undead]]             | Create ghouls, ghasts, mummies, or mohrgs.    |
| 14th        | [[rangoric-srd/spells/Waves of Exhaustion\|Waves of Exhaustion]] |                                               |
| 16th        | [[rangoric-srd/spells/Trap the Soul\|Trap the Soul]]             | Imprisons subject within gem.                 |
| 18th        | [[rangoric-srd/spells/Gate\|Gate]]                               | Connects two planes for travel or summoning.  |
