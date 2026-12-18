---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth", "fire"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-magma-blast
    name: "Magma Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-earth-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-fire-blast
        count: 1
        as-of: levels
---

# Magma Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Earth Element|earth]] and [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Earth Blast|earth blast]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire blast]]
- **Blast Type**: physical
- **Damage**: half bludgeoning, half fire

You use your fire to superheat the earth into a flow of magma, which you send against a single foe.
