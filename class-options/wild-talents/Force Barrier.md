---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-force-barrier
    name: "Force Barrier"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-force-ward
        count: 1
        as-of: levels
---

# Force Barrier

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Force Ward|force ward]]

You create an immobile sphere or hemisphere of force around your square or squares. The force barrier functions as a _[[rangoric-srd/spells/Wall of Force|wall of force]]_ in all other ways. Activating this ability is a standard action, and the barrier lasts until the beginning of your next turn. Each round, just before the barrier would disappear, you can extend its duration by accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]]. If an attack manages to destroy the force barrier, you immediately take 1 point of burn.
