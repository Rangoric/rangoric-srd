---
srd-type: "class-option"
section: "Class Options"
option-type: "rogue-talent"
class: ["Rogue"]
advanced: false
sneak-attack: false
level: 2
tags: [option-type/rogue-talent]
status: draft
pi-review: 2026-11-08
cards:
  - id: rogue-talent-ki-pool
    base: ki-pool
    name: "Ki Pool"
    tags: [option-type/rogue-talent, unique]
    effects:
      - override: query-ki-ability-rogue-talent
      - override: query-ki-bonus-points-rogue-talent
    decks:
      - id: actions
        name: "Actions"
        cards: [rogue-talent-ki-movement]
  - id: rogue-talent-ki-movement
    name: "Ki Movement"
    tags: [action]
    action-type: swift
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: rogue-talent-ki-movement-active
        deck: buffs
  - id: rogue-talent-ki-movement-active
    name: "Ki Movement (+10 ft.)"
    tags: [buff, unique]
    on: Speed
    type: untyped
    magnitude: 10
    scalars:
      - id: duration-remaining
        start: 0 # until the end of her turn: 0 with `ends-at: turn-end` (workshop #2194)
    ends-at: turn-end
    each-round:
      - count-down: duration-remaining
  - id: query-ki-ability-rogue-talent
    name: "Ki Pool Ability Modifier (Rogue Talent)"
    tags: [query]
    overrides: query-ki-ability-modifier
    prerequisites:
      - query: query-class-ki-pools
        maximum: 0
    steps:
      - add-query: query-wisdom-modifier
      - at-least: 1
  - id: query-ki-bonus-points-rogue-talent
    name: "Ki Bonus Points (Rogue Talent)"
    tags: [query]
    overrides: query-ki-bonus-points
    prerequisites:
      - query: query-class-ki-pools
        minimum: 1
    steps:
      - add-query: query-wisdom-modifier
      - at-least: 0
      - divide: 2
      - at-least: 1
---

# Ki Pool

_A [[rangoric-srd/classes/Rogue#^rogue-talents|rogue talent]] (Ex)._

A rogue with this talent gains a small [[rangoric-srd/rules/Ki Pool|ki pool]]. This ki pool is similar to a [[rangoric-srd/classes/Ninja#^ninja-ki-pool|ninja’s ki pool]], but the rogue's ki pool does not grant any extra attacks. The rogue gains a number of ki points equal to her Wisdom modifier (minimum 1). If she already has a ki pool, or gains a ki pool later, she gains half her Wisdom bonus (minimum 1) as bonus ki points to her ki pool. She can spend a ki point to gain a +10-foot bonus to movement until the end of her turn.
