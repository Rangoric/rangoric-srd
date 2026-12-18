---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 8
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-light-steps
    name: "Light Steps"
    tags: [option-type/ki-power, ki-power-level/8, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-feather-balance
        count: 1
        as-of: levels
---

# Light Steps

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Ex)._

A monk with this ki power can move effortlessly across nearly any surface. Whenever the monk activates his [[rangoric-srd/class-options/ki-powers/Feather Balance (Ki Power)|feather balance ki power]], he can also ignore all difficult terrain. In addition, while active, he can cross any solid surface, even if it would normally not support his weight. This does not allow him to walk on liquids. A monk must be at least 8th level and have the [[rangoric-srd/class-options/ki-powers/Feather Balance (Ki Power)|feather balance ki power]] before selecting this ki power.
