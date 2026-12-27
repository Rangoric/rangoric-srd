---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 2
burn: "—"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-searing-flame
    name: "Searing Flame"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-burning-infusion
        count: 1
        as-of: levels
---

# Searing Flame

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Su)
- **Level**: 2
- **Burn**: —
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Burning Infusion|burning infusion]]

Over time, your [[rangoric-srd/class-options/wild-talents/Burning Infusion|burning infusion]] sears away your foe’s fire resistance. When you roll [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] damage from burning infusion against a foe, decrease the foe’s fire resistance by an amount equal to the unmodified burn damage; don’t apply fire resistance to this roll for the purpose of determining the reduction. This decrease lasts for a number of rounds equal to 1/2 your kineticist level. These decreases stack, to a minimum resistance of 0.
