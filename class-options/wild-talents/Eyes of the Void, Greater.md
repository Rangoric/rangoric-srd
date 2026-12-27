---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "utility"
talent-level: 5
burn: "—"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-eyes-of-the-void-greater
    name: "Eyes of the Void, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-eyes-of-the-void
        count: 1
        as-of: levels
---

# Eyes of the Void, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: utility (Su)
- **Level**: 5
- **Burn**: —
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Eyes of the Void (Wild Talent)|eyes of the void]]

You can see in darkness, as per the [[rangoric-srd/monsters/abilities/See in Darkness|see in darkness]] monster ability.
