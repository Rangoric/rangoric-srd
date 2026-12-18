---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Enchantment"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-obey
    name: "Obey (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-implements
        count: 1
        as-of: levels
---

# Obey

_A focus power of [[rangoric-srd/class-options/implement-schools/Enchantment Implements|enchantment implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can issue a command to one living creature by expending 1 point of mental focus. This functions as _[[rangoric-srd/spells/Command|command]]_. The target must be within 30 feet and capable of understanding your order. It attacks the target’s Will, and a miss negates this effect. If the creature is the same creature type as you, it takes a –2 penalty to this defense.
