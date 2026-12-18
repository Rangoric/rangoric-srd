---
srd-type: "class-option"
section: "Class Options"
option-type: "ninja-trick"
class: ["Ninja"]
master: true
sneak-attack: false
level: 10
tags: [option-type/ninja-trick]
status: draft
pi-review: 2026-11-08
cards:
  - id: ninja-trick-unarmed-combat-mastery
    name: "Unarmed Combat Mastery"
    tags: [option-type/ninja-trick, master-ninja-trick, unique]
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 4
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 8
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 12
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 16
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
        conditional-when-query: query-unarmed-damage-monk-level
        conditional-minimum: 20
  - id: query-unarmed-combat-mastery-ninja-levels # ninja level while Unarmed Combat Mastery is held, else 0
    name: "Unarmed Combat Mastery Ninja Levels"
    tags: [query]
    steps:
      - count-cards-by-template: ninja-trick-unarmed-combat-mastery
      - multiply-query: query-ninja-level
  - id: query-unarmed-combat-mastery-levels # ninja level - 4 while Unarmed Combat Mastery is held, else 0
    name: "Unarmed Combat Mastery Levels"
    tags: [query]
    steps:
      - count-cards-by-template: ninja-trick-unarmed-combat-mastery
      - multiply: -4
      - add-query: query-unarmed-combat-mastery-ninja-levels
---

# Unarmed Combat Mastery

_A [[rangoric-srd/classes/Ninja#^ninja-master-tricks|master trick]]._

A ninja who selects this trick deals damage with her unarmed strikes as if she were a [[rangoric-srd/classes/Monk|monk]] of her ninja level –4. If the ninja has levels in monk, this ability stacks with monk levels to determine how much damage she can do with her unarmed strikes. A ninja must have the [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] feat before taking this trick.
