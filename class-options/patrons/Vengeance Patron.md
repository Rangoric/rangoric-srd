---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: vengeance-patron
    name: "Vengeance Patron"
    tags: [option-type/patron]
  - id: vengeance-patron-spell-1
    base: witch-patron-spell
    name: "Vengeance Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-burning-hands]
  - id: vengeance-patron-spell-2
    base: witch-patron-spell
    name: "Vengeance Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-burning-gaze]
  - id: vengeance-patron-spell-3
    base: witch-patron-spell
    name: "Vengeance Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-pain-strike]
  - id: vengeance-patron-spell-4
    base: witch-patron-spell
    name: "Vengeance Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shout]
  - id: vengeance-patron-spell-5
    base: witch-patron-spell
    name: "Vengeance Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-symbol-of-pain]
  - id: vengeance-patron-spell-6
    base: witch-patron-spell
    name: "Vengeance Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-pain-strike-mass]
  - id: vengeance-patron-spell-7
    base: witch-patron-spell
    name: "Vengeance Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-phantasmal-revenge]
  - id: vengeance-patron-spell-8
    base: witch-patron-spell
    name: "Vengeance Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-incendiary-cloud]
  - id: vengeance-patron-spell-9
    base: witch-patron-spell
    name: "Vengeance Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: vengeance-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-winds-of-vengeance]
---

# Vengeance Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                          | Brief Description                                     |
| ----------- | -------------------------------------------------------------- | ----------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Burning Hands\|Burning Hands]]           | 1d4/level fire damage (max 5d4).                      |
| 4th         | [[rangoric-srd/spells/Burning Gaze\|Burning Gaze]]             | Inflict 1d6 fire damage to creature by looking at it. |
| 6th         | [[rangoric-srd/spells/Pain Strike\|Pain Strike]]               | Inflicts 1d6 nonlethal damage 1 round/level.          |
| 8th         | [[rangoric-srd/spells/Shout\|Shout]]                           | Deafens all within cone and deals 5d6 sonic damage.   |
| 10th        | [[rangoric-srd/spells/Symbol of Pain\|Symbol of Pain]]         | Triggered rune wracks nearby creatures with pain.     |
| 12th        | [[rangoric-srd/spells/Pain Strike, Mass\|Mass Pain Strike]]    | As pain strike, but affects multiple creatures.       |
| 14th        | [[rangoric-srd/spells/Phantasmal Revenge\|Phantasmal Revenge]] | Ghost from corpse hunts killer.                       |
| 16th        | [[rangoric-srd/spells/Incendiary Cloud\|Incendiary Cloud]]     | Cloud deals 6d6 fire damage/round.                    |
| 18th        | [[rangoric-srd/spells/Winds of Vengeance\|Winds of Vengeance]] | Gives you the ability to fly and attack with wind.    |
