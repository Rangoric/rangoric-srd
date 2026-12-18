---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air", "water"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-charged-water-blast
    name: "Charged Water Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-electric-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-water-blast
        count: 1
        as-of: levels
---

# Charged Water Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Air Element|air]] and [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Electric Blast|electric blast]], [[rangoric-srd/class-options/wild-talents/Water Blast|water blast]]
- **Blast Type**: physical
- **Damage**: half bludgeoning, half electricity

You slam a single foe with a stream of electrically charged water.
