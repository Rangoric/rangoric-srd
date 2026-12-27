---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth"]
talent-type: "utility"
talent-level: 4
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-earthmeld
    name: "Earthmeld"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/4, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/earth
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-earth-climb
        count: 1
        as-of: levels
---

# Earthmeld

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: utility (Sp)
- **Level**: 4
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Earth Climb|earth climb]]

You meld a creature into stone, where it can listen to conversations without being detected. This functions as the _[[rangoric-srd/spells/Meld into Stone|meld into stone]]_ spell, except it can work on any willing creature, not just you, and it lasts for 10 minutes per kineticist level or until you use earthmeld again. The melded creature, not you, decides when to step out of the stone.

You can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to increase the duration of an earthmeld until the next time you recover burn. Such increased earthmelds don’t end if you use earthmeld again, allowing you to maintain multiple earthmelds.
