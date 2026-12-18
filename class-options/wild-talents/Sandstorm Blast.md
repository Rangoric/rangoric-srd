---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air", "earth"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-sandstorm-blast
    name: "Sandstorm Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-air-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-earth-blast
        count: 1
        as-of: levels
---

# Sandstorm Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Air Element|air]] and [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Air Blast|air blast]], [[rangoric-srd/class-options/wild-talents/Earth Blast|earth blast]]
- **Blast Type**: physical
- **Damage**: piercing and slashing

You use your air to churn up sand, firing a flensing gust at a foe.
