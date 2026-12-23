---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: ancestors-patron
    name: "Ancestors Patron"
    tags: [option-type/patron]
  - id: ancestors-patron-spell-1
    base: witch-patron-spell
    name: "Ancestors Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-bless]
  - id: ancestors-patron-spell-2
    base: witch-patron-spell
    name: "Ancestors Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-aid]
  - id: ancestors-patron-spell-3
    base: witch-patron-spell
    name: "Ancestors Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-prayer]
  - id: ancestors-patron-spell-4
    base: witch-patron-spell
    name: "Ancestors Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-blessing-of-fervor]
  - id: ancestors-patron-spell-5
    base: witch-patron-spell
    name: "Ancestors Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-commune]
  - id: ancestors-patron-spell-6
    base: witch-patron-spell
    name: "Ancestors Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-heroism-greater]
  - id: ancestors-patron-spell-7
    base: witch-patron-spell
    name: "Ancestors Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-refuge]
  - id: ancestors-patron-spell-8
    base: witch-patron-spell
    name: "Ancestors Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-euphoric-tranquility]
  - id: ancestors-patron-spell-9
    base: witch-patron-spell
    name: "Ancestors Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ancestors-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-weird]
---

# Ancestors Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                              | Brief Description                                                                       |
| ----------- | ------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Bless\|Bless]]                               | Allies gain +1 on attack rolls and defenses against fear.                               |
| 4th         | [[rangoric-srd/spells/Aid\|Aid]]                                   | +1 on attack rolls and defenses against fear, 1d8 temporary hp +1/level (max +10).      |
| 6th         | [[rangoric-srd/spells/Prayer\|Prayer]]                             | Allies +1 bonus on most rolls, enemies –1 penalty.                                      |
| 8th         | [[rangoric-srd/spells/Blessing of Fervor\|Blessing of Fervor]]     | Gives allies a choice of benefits.                                                      |
| 10th        | [[rangoric-srd/spells/Commune\|Commune]]                           | Deity answers one yes-or-no question/level.                                             |
| 12th        | [[rangoric-srd/spells/Heroism, Greater\|Greater Heroism]]          | Gives +4 bonus on attack rolls, defenses, skill checks; immunity to fear; temporary hp. |
| 14th        | [[rangoric-srd/spells/Refuge\|Refuge]]                             | Alters item to transport its possessor to you.                                          |
| 16th        | [[rangoric-srd/spells/Euphoric Tranquility\|Euphoric Tranquility]] | Makes a creature friendly.                                                              |
| 18th        | [[rangoric-srd/spells/Weird\|Weird]]                               | As phantasmal killer, but affects all within 30 ft.                                     |
