---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 12
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-cobra-breath
    name: "Cobra Breath"
    tags: [option-type/ki-power, ki-power-level/12, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-diamond-body
        count: 1
        as-of: levels
---

# Cobra Breath

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

Whenever a monk with this ki power uses [[rangoric-srd/class-options/ki-powers/Diamond Body (Ki Power)|diamond body]] to neutralize a poison, he can instead release that poison as a ranged touch attack against a single foe within 30 feet. If the attack hits, the poison attacks the foe’s defense (using its original attack bonus), and on a hit the foe suffers the poison's effects, even if it was not originally a contact poison. A monk must be at least 12th level and must possess the [[rangoric-srd/class-options/ki-powers/Diamond Body (Ki Power)|diamond body ki power]] before selecting this ki power.
