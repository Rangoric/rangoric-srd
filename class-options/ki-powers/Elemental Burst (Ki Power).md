---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 18
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-elemental-burst
    name: "Elemental Burst"
    tags: [option-type/ki-power, ki-power-level/18, unique, action]
    action-type: standard
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-elemental-fury
        count: 1
        as-of: levels
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
        amount: 4
---

# Elemental Burst

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

A monk with this ability can spend 4 ki points to unleash a gout of energy in a 30-foot cone. Creatures within the cone take 20d6 points of damage of the same type as the monk's elemental fury ki power. It attacks Reflex at 1/2 the monk's level + his Wisdom modifier, and a miss halves the damage. A monk must be at least 18th level and must possess the [[rangoric-srd/class-options/ki-powers/Elemental Fury (Ki Power)|elemental fury ki power]] before selecting this ki power.
