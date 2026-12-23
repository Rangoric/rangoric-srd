---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: wisdom-patron
    name: "Wisdom Patron"
    tags: [option-type/patron]
  - id: wisdom-patron-spell-1
    base: witch-patron-spell
    name: "Wisdom Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shield-of-faith]
  - id: wisdom-patron-spell-2
    base: witch-patron-spell
    name: "Wisdom Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-owls-wisdom]
  - id: wisdom-patron-spell-3
    base: witch-patron-spell
    name: "Wisdom Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-magic-vestment]
  - id: wisdom-patron-spell-4
    base: witch-patron-spell
    name: "Wisdom Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-globe-of-invulnerability-lesser]
  - id: wisdom-patron-spell-5
    base: witch-patron-spell
    name: "Wisdom Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-dream]
  - id: wisdom-patron-spell-6
    base: witch-patron-spell
    name: "Wisdom Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-globe-of-invulnerability]
  - id: wisdom-patron-spell-7
    base: witch-patron-spell
    name: "Wisdom Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-spell-turning]
  - id: wisdom-patron-spell-8
    base: witch-patron-spell
    name: "Wisdom Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-protection-from-spells]
  - id: wisdom-patron-spell-9
    base: witch-patron-spell
    name: "Wisdom Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wisdom-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-mages-disjunction]
---

# Wisdom Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                                                     | Brief Description                                                 |
| ----------- | ----------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Shield of Faith\|Shield of Faith]]                                  | Aura grants +2 or higher deflection bonus.                        |
| 4th         | [[rangoric-srd/spells/Owl’s Wisdom\|Owl’s Wisdom]]                                        | Subject gains +4 to Wis for 1 min./level.                         |
| 6th         | [[rangoric-srd/spells/Magic Vestment\|Magic Vestment]]                                    | Armor or shield gains +1 enhancement per four levels.             |
| 8th         | [[rangoric-srd/spells/Globe of Invulnerability, Lesser\|Lesser Globe of Invulnerability]] | Stops 1st- through 3rd-level spell effects.                       |
| 10th        | [[rangoric-srd/spells/Dream\|Dream]]                                                      | Sends message to anyone sleeping.                                 |
| 12th        | [[rangoric-srd/spells/Globe of Invulnerability\|Globe of Invulnerability]]                | As lesser globe of invulnerability, plus 4th-level spell effects. |
| 14th        | [[rangoric-srd/spells/Spell Turning\|Spell Turning]]                                      | Reflect 1d4+6 spell levels back at caster.                        |
| 16th        | [[rangoric-srd/spells/Protection from Spells\|Protection from Spells]]                    | Confers +8 resistance bonus.                                      |
| 18th        | [[rangoric-srd/spells/Mage’s Disjunction\|Mage’s Disjunction]]                            | Dispels magic, suppresses magic items.                            |
