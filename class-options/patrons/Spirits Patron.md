---
srd-type: "class-option"
section: "Class Options"
option-type: "patron"
class: ["Witch"]
tags: [option-type/patron]
status: draft
pi-review: 2026-11-07
cards:
  - id: spirits-patron
    name: "Spirits Patron"
    tags: [option-type/patron]
  - id: spirits-patron-spell-1
    base: witch-patron-spell
    name: "Spirits Patron Spell (1st)"
    tags: [witch-patron-spell/1]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ghostbane-dirge]
  - id: spirits-patron-spell-2
    base: witch-patron-spell
    name: "Spirits Patron Spell (2nd)"
    tags: [witch-patron-spell/2]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-invisibility]
  - id: spirits-patron-spell-3
    base: witch-patron-spell
    name: "Spirits Patron Spell (3rd)"
    tags: [witch-patron-spell/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-speak-with-dead]
  - id: spirits-patron-spell-4
    base: witch-patron-spell
    name: "Spirits Patron Spell (4th)"
    tags: [witch-patron-spell/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-spiritual-ally]
  - id: spirits-patron-spell-5
    base: witch-patron-spell
    name: "Spirits Patron Spell (5th)"
    tags: [witch-patron-spell/5]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ghostbane-dirge-mass]
  - id: spirits-patron-spell-6
    base: witch-patron-spell
    name: "Spirits Patron Spell (6th)"
    tags: [witch-patron-spell/6]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-shadow-walk]
  - id: spirits-patron-spell-7
    base: witch-patron-spell
    name: "Spirits Patron Spell (7th)"
    tags: [witch-patron-spell/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-ethereal-jaunt]
  - id: spirits-patron-spell-8
    base: witch-patron-spell
    name: "Spirits Patron Spell (8th)"
    tags: [witch-patron-spell/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-planar-ally]
  - id: spirits-patron-spell-9
    base: witch-patron-spell
    name: "Spirits Patron Spell (9th)"
    tags: [witch-patron-spell/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: spirits-patron
        count: 1
    decks:
      - id: stored-spells
        cards: [spell-etherealness]
---

# Spirits Patron

_A [[rangoric-srd/classes/Witch#^witch-patron|witch’s patron]]. At each level shown, the patron adds its spell to the witch’s spells known, and her familiar stores it._

| Witch Level | Spell                                                               | Brief Description                                               |
| ----------- | ------------------------------------------------------------------- | --------------------------------------------------------------- |
| 2nd         | [[rangoric-srd/spells/Ghostbane Dirge\|Ghostbane Dirge]]            | Incorporeal creature takes half damage from nonmagical weapons. |
| 4th         | [[rangoric-srd/spells/Invisibility\|Invisibility]]                  |                                                                 |
| 6th         | [[rangoric-srd/spells/Speak with Dead\|Speak with Dead]]            | Corpse answers one question/two levels.                         |
| 8th         | [[rangoric-srd/spells/Spiritual Ally\|Spiritual Ally]]              | Creates a divine ally to aid you.                               |
| 10th        | [[rangoric-srd/spells/Ghostbane Dirge, Mass\|Mass Ghostbane Dirge]] | As ghostbane dirge, but affects multiple creatures.             |
| 12th        | [[rangoric-srd/spells/Shadow Walk\|Shadow Walk]]                    | Step into shadow to travel rapidly.                             |
| 14th        | [[rangoric-srd/spells/Ethereal Jaunt\|Ethereal Jaunt]]              | You become ethereal for 1 round/level.                          |
| 16th        | [[rangoric-srd/spells/Planar Ally\|Planar Ally]]                    | As lesser planar ally, but up to 12 HD.                         |
| 18th        | [[rangoric-srd/spells/Etherealness\|Etherealness]]                  | Travel to Ethereal Plane with companions.                       |
