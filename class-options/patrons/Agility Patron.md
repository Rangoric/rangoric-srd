---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: agility-patron
    name: "Agility Patron"
    tags: [option-type/patron]
  - id: agility-patron-spell-1
    base: witch-patron-spell
    name: "Agility Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-jump]
  - id: agility-patron-spell-2
    base: witch-patron-spell
    name: "Agility Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cats-grace]
  - id: agility-patron-spell-3
    base: witch-patron-spell
    name: "Agility Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-haste]
  - id: agility-patron-spell-4
    base: witch-patron-spell
    name: "Agility Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-freedom-of-movement]
  - id: agility-patron-spell-5
    base: witch-patron-spell
    name: "Agility Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-polymorph]
  - id: agility-patron-spell-6
    base: witch-patron-spell
    name: "Agility Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-cats-grace-mass]
  - id: agility-patron-spell-7
    base: witch-patron-spell
    name: "Agility Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ethereal-jaunt]
  - id: agility-patron-spell-8
    base: witch-patron-spell
    name: "Agility Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-animal-shapes]
  - id: agility-patron-spell-9
    base: witch-patron-spell
    name: "Agility Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: agility-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shapechange]
---

# Agility Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                            | Brief Description                                                                |
| ----------- | ---------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Jump (Spell)\|Jump]]                       | Subject gets bonus on Athletics checks.                                          |
| 4th         | [[rangoric-srd/spells/Cat’s Grace\|Cat’s Grace]]                 | Subject gains +4 to Dex for 1 min./level.                                        |
| 6th         | [[rangoric-srd/spells/Haste\|Haste]]                             | One creature/level moves faster, +1 on attack rolls, AC, and Reflex Defense.     |
| 8th         | [[rangoric-srd/spells/Freedom of Movement\|Freedom of Movement]] | Subject moves normally despite impediments.                                      |
| 10th        | [[rangoric-srd/spells/Polymorph\|Polymorph]]                     | Gives one willing subject a new form.                                            |
| 12th        | [[rangoric-srd/spells/Cat’s Grace, Mass\|Mass Cat’s Grace]]      | As cat’s grace, affects one subject/level.                                       |
| 14th        | [[rangoric-srd/spells/Ethereal Jaunt\|Ethereal Jaunt]]           | You become ethereal for 1 round/level.                                           |
| 16th        | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]]             | One ally/level polymorphs into chosen animal.                                    |
| 18th        | [[rangoric-srd/spells/Shapechange\|Shapechange]]                 | Transforms you into certain creatures, and lets you change forms once per round. |
