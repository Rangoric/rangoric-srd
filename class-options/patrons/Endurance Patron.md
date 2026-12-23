---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: endurance-patron
    name: "Endurance Patron"
    tags: [option-type/patron]
  - id: endurance-patron-spell-1
    base: witch-patron-spell
    name: "Endurance Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-endure-elements]
  - id: endurance-patron-spell-2
    base: witch-patron-spell
    name: "Endurance Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bears-endurance]
  - id: endurance-patron-spell-3
    base: witch-patron-spell
    name: "Endurance Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-protection-from-energy]
  - id: endurance-patron-spell-4
    base: witch-patron-spell
    name: "Endurance Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-spell-immunity]
  - id: endurance-patron-spell-5
    base: witch-patron-spell
    name: "Endurance Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-spell-resistance]
  - id: endurance-patron-spell-6
    base: witch-patron-spell
    name: "Endurance Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bears-endurance-mass]
  - id: endurance-patron-spell-7
    base: witch-patron-spell
    name: "Endurance Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-restoration-greater]
  - id: endurance-patron-spell-8
    base: witch-patron-spell
    name: "Endurance Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-iron-body]
  - id: endurance-patron-spell-9
    base: witch-patron-spell
    name: "Endurance Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: endurance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-miracle]
---

# Endurance Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                  | Brief Description                                                                 |
| ----------- | ---------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Endure Elements\|Endure Elements]]               | Exist comfortably in hot or cold environments.                                    |
| 4th         | [[rangoric-srd/spells/Bear’s Endurance\|Bear’s Endurance]]             | Subject gains +4 to Con for 1 min./level.                                         |
| 6th         | [[rangoric-srd/spells/Protection from Energy\|Protection from Energy]] | Absorb 12 points/level of damage from one kind of energy.                         |
| 8th         | [[rangoric-srd/spells/Spell Immunity\|Spell Immunity]]                 | Subject is immune to one spell per four levels.                                   |
| 10th        | [[rangoric-srd/spells/Spell Resistance\|Spell Resistance]]             | Subject gains SR 12 + level.                                                      |
| 12th        | [[rangoric-srd/spells/Bear’s Endurance, Mass\|Mass Bear’s Endurance]]  | As bear’s endurance, affects one subject/ level.                                  |
| 14th        | [[rangoric-srd/spells/Restoration, Greater\|Greater Restoration]]      | As restoration, plus removes all negative levels and restores all ability scores. |
| 16th        | [[rangoric-srd/spells/Iron Body\|Iron Body]]                           | Your body becomes living iron.                                                    |
| 18th        | [[rangoric-srd/spells/Miracle\|Miracle]]                               | Requests a deity’s intercession.                                                  |
