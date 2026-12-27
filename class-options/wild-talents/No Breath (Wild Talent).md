---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "utility"
talent-level: 2
burn: "—"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-no-breath
    name: "No Breath"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-emptiness
        count: 1
        as-of: levels
---

# No Breath

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: utility (Su)
- **Level**: 2
- **Burn**: —
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Emptiness|emptiness]]

You gain [[rangoric-srd/monsters/abilities/No Breath|no breath]], as per the monster ability, and you can survive in the vacuum of space.
