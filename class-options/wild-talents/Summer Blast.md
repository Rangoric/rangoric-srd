---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire", "wood"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-summer-blast
    name: "Summer Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-fire-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-wood-blast
        count: 1
        as-of: levels
---

# Summer Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Fire Element|fire]] and [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Fire Blast|fire blast]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood blast]]
- **Blast Type**: physical
- **Damage**: half fire and half bludgeoning, piercing, or slashing

A burning blast of heat and sun-dried foliage tears at your foe.
