---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-negative-admixture
    name: "Negative Admixture"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-negative-blast
        count: 1
        as-of: levels
      - query: query-energy-simple-blasts
        minimum: 2
        as-of: levels
---

# Negative Admixture

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Negative Blast|negative blast]], any other energy simple blast
- **Blast Type**: energy
- **Damage**: see text

Choose another simple energy blast you know. Negative admixture’s damage is half negative energy, and half the chosen blast’s type.
