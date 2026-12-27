---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-positive-admixture
    name: "Positive Admixture"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-positive-blast
        count: 1
        as-of: levels
      - query: query-energy-simple-blasts
        minimum: 2
        as-of: levels
---

# Positive Admixture

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Positive Blast|positive blast]], any other energy simple blast
- **Blast Type**: energy
- **Damage**: see text

Choose another energy simple blast you know. Positive admixture’s damage is half positive energy and half the chosen blast’s type.
