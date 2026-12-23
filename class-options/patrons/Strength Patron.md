---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: strength-patron
    name: "Strength Patron"
    tags: [option-type/patron]
  - id: strength-patron-spell-1
    base: witch-patron-spell
    name: "Strength Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-divine-favor]
  - id: strength-patron-spell-2
    base: witch-patron-spell
    name: "Strength Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bulls-strength]
  - id: strength-patron-spell-3
    base: witch-patron-spell
    name: "Strength Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-magic-weapon-greater]
  - id: strength-patron-spell-4
    base: witch-patron-spell
    name: "Strength Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-divine-power]
  - id: strength-patron-spell-5
    base: witch-patron-spell
    name: "Strength Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-righteous-might]
  - id: strength-patron-spell-6
    base: witch-patron-spell
    name: "Strength Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bulls-strength-mass]
  - id: strength-patron-spell-7
    base: witch-patron-spell
    name: "Strength Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-giant-form-i]
  - id: strength-patron-spell-8
    base: witch-patron-spell
    name: "Strength Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-giant-form-ii]
  - id: strength-patron-spell-9
    base: witch-patron-spell
    name: "Strength Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: strength-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shapechange]
---

# Strength Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                               | Brief Description                                                                                 |
| ----------- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Divine Favor\|Divine Favor]]                  | You gain +1 per three levels on attack and damage rolls.                                          |
| 4th         | [[rangoric-srd/spells/Bull’s Strength\|Bull’s Strength]]            | Subject gains +4 to Str for 1 min./level.                                                         |
| 6th         | [[rangoric-srd/spells/Magic Weapon, Greater\|Greater Magic Weapon]] | +1 bonus/four levels (max +5).                                                                    |
| 8th         | [[rangoric-srd/spells/Divine Power\|Divine Power]]                  | You gain +1 per three levels on attacks, damage, and Str checks, 1 hp/level, and an extra attack. |
| 10th        | [[rangoric-srd/spells/Righteous Might\|Righteous Might]]            | Your size increases, and you gain combat bonuses.                                                 |
| 12th        | [[rangoric-srd/spells/Bull’s Strength, Mass\|Mass Bull’s Strength]] | As bull’s strength, affects one subject/level.                                                    |
| 14th        | [[rangoric-srd/spells/Giant Form I\|Giant Form I]]                  | Turns you into a Large giant.                                                                     |
| 16th        | [[rangoric-srd/spells/Giant Form II\|Giant Form II]]                | Turns you into a Huge giant.                                                                      |
| 18th        | [[rangoric-srd/spells/Shapechange\|Shapechange]]                    | Transforms you into certain creatures, and lets you change forms once per round.                  |
