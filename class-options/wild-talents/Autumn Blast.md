---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth", "wood"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-autumn-blast
    name: "Autumn Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-earth-blast
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-wood-blast
        count: 1
        as-of: levels
---

# Autumn Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Earth Element|earth]] and [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Earth Blast|earth blast]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood blast]]
- **Blast Type**: physical
- **Damage**: any two of bludgeoning, piercing, and slashing (half each)

A burst of fallen leaves and earthy decay batters a single foe.
