---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "utility"
talent-level: 2
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-veil-of-mists
    name: "Veil of Mists"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Veil of Mists

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Su)
- **Level**: 2
- **Burn**: 0

You create a misty veil over your features, disguising yourself as _[[rangoric-srd/spells/Disguise Self|disguise self]]_ for a number of minutes equal to your Constitution modifier. If you accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], until the next time your burn is removed, each use of this wild talent lasts until you dismiss it.
