---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water", "wood"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-winter-blast
    name: "Winter Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-cold-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-wood-blast
        count: 1
        as-of: levels
---

# Winter Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Water Element|water]] and [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Cold Blast|cold blast]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood blast]]
- **Blast Type**: physical
- **Damage**: half cold and half bludgeoning, piercing, or slashing

You unleash a blast of frigid frost and jagged, bare branches at your target.
