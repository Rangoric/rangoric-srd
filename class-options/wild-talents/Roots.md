---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-roots
    name: "Roots"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Roots

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Su)
- **Level**: 1
- **Burn**: 0

Your body sinks roots into soft surfaces, making it hard to move you. This functions as the [[rangoric-srd/class-options/wild-talents/Earth Walk|earth walk]] wild talent, except it works only on soft surfaces (like soil or snow) and not on stone.

If you have both roots and earth walk, the bonuses stack while you’re on soft earth surfaces.
