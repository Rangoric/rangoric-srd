---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: plague-patron
    name: "Plague Patron"
    tags: [option-type/patron]
  - id: plague-patron-spell-1
    base: witch-patron-spell
    name: "Plague Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-detect-undead]
  - id: plague-patron-spell-2
    base: witch-patron-spell
    name: "Plague Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-command-undead]
  - id: plague-patron-spell-3
    base: witch-patron-spell
    name: "Plague Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-contagion]
  - id: plague-patron-spell-4
    base: witch-patron-spell
    name: "Plague Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-animate-dead]
  - id: plague-patron-spell-5
    base: witch-patron-spell
    name: "Plague Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-giant-vermin]
  - id: plague-patron-spell-6
    base: witch-patron-spell
    name: "Plague Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-create-undead]
  - id: plague-patron-spell-7
    base: witch-patron-spell
    name: "Plague Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-control-undead]
  - id: plague-patron-spell-8
    base: witch-patron-spell
    name: "Plague Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-create-greater-undead]
  - id: plague-patron-spell-9
    base: witch-patron-spell
    name: "Plague Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: plague-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-energy-drain]
---

# Plague Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                | Brief Description                                          |
| ----------- | -------------------------------------------------------------------- | ---------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Detect Undead\|Detect Undead]]                 | Reveals undead within 60 ft.                               |
| 4th         | [[rangoric-srd/spells/Command Undead\|Command Undead]]               | Undead creature obeys your commands.                       |
| 6th         | [[rangoric-srd/spells/Contagion\|Contagion]]                         | Infects subject with chosen disease.                       |
| 8th         | [[rangoric-srd/spells/Animate Dead\|Animate Dead]]                   | Creates undead skeletons and zombies.                      |
| 10th        | [[rangoric-srd/spells/Giant Vermin\|Giant Vermin]]                   | Turns centipedes, scorpions, or spiders into giant vermin. |
| 12th        | [[rangoric-srd/spells/Create Undead\|Create Undead]]                 | Create ghouls, ghasts, mummies, or mohrgs.                 |
| 14th        | [[rangoric-srd/spells/Control Undead\|Control Undead]]               | Undead don’t attack you while under your command.          |
| 16th        | [[rangoric-srd/spells/Create Greater Undead\|Create Greater Undead]] | Create shadows, wraiths, spectres, or devourers.           |
| 18th        | [[rangoric-srd/spells/Energy Drain\|Energy Drain]]                   | Subject gains 2d4 negative levels.                         |
