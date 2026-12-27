---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 7
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-green-tongue-greater
    name: "Green Tongue, Greater"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-green-tongue
        count: 1
        as-of: levels
---

# Green Tongue, Greater

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Su)
- **Level**: 7
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Green Tongue|green tongue]]

You can spend 10 minutes in any outdoor location that would be valid for _[[rangoric-srd/spells/Commune with Nature|commune with nature]]_ in order to contact and chat with fey and leshy spirits, allowing you to gain three pieces of information as per _commune with nature_.
