---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: transformation-patron
    name: "Transformation Patron"
    tags: [option-type/patron]
  - id: transformation-patron-spell-1
    base: witch-patron-spell
    name: "Transformation Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-jump]
  - id: transformation-patron-spell-2
    base: witch-patron-spell
    name: "Transformation Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bears-endurance]
  - id: transformation-patron-spell-3
    base: witch-patron-spell
    name: "Transformation Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-beast-shape-i]
  - id: transformation-patron-spell-4
    base: witch-patron-spell
    name: "Transformation Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-beast-shape-ii]
  - id: transformation-patron-spell-5
    base: witch-patron-spell
    name: "Transformation Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-beast-shape-iii]
  - id: transformation-patron-spell-6
    base: witch-patron-spell
    name: "Transformation Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-form-of-the-dragon-i]
  - id: transformation-patron-spell-7
    base: witch-patron-spell
    name: "Transformation Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-form-of-the-dragon-ii]
  - id: transformation-patron-spell-8
    base: witch-patron-spell
    name: "Transformation Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-form-of-the-dragon-iii]
  - id: transformation-patron-spell-9
    base: witch-patron-spell
    name: "Transformation Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transformation-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shapechange]
---

# Transformation Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                  | Brief Description                                                                   |
| ----------- | ---------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Jump (Spell)\|Jump]]                             | Subject gets bonus on Athletics checks.                                             |
| 4th         | [[rangoric-srd/spells/Bear’s Endurance\|Bear’s Endurance]]             | Subject gains +4 to Con for 1 min./level.                                           |
| 6th         | [[rangoric-srd/spells/Beast Shape I\|Beast Shape I]]                   | You take the form and some of the powers of a Small or Medium animal.               |
| 8th         | [[rangoric-srd/spells/Beast Shape II\|Beast Shape II]]                 | You take the form and some of the powers of a Tiny or Large animal.                 |
| 10th        | [[rangoric-srd/spells/Beast Shape III\|Beast Shape III]]               | You take the form of a Diminutive or Huge animal, or Small or Medium magical beast. |
| 12th        | [[rangoric-srd/spells/Form of the Dragon I\|Form of the Dragon I]]     | You become a Medium dragon.                                                         |
| 14th        | [[rangoric-srd/spells/Form of the Dragon II\|Form of the Dragon II]]   | You become a Medium or Large dragon.                                                |
| 16th        | [[rangoric-srd/spells/Form of the Dragon III\|Form of the Dragon III]] | You become a Medium, Large or Huge dragon.                                          |
| 18th        | [[rangoric-srd/spells/Shapechange\|Shapechange]]                       | Transforms you into certain creatures, and lets you change forms once per round.    |
