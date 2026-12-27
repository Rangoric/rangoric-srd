---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 7
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-tree-step
    name: "Tree Step"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-woodland-step-greater
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-woodland-step
        count: 1
        as-of: levels
---

# Tree Step

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 7
- **Burn**: 1
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Woodland Step, Greater|greater woodland step]], [[rangoric-srd/class-options/wild-talents/Woodland Step|woodland step]]

You can enter a tree and magically transport to a different tree of the same type within range, as per _[[rangoric-srd/spells/Tree Stride|tree stride]]_. Each time you activate this ability, it lasts until you have taken a number of tree steps equal to your kineticist level, your [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] is removed, or you accept burn again to refresh it.

Each time your burn is removed, you can automatically activate this ability once and ignore the burn cost. You can accept 1 additional point of burn while this ability is active to use all remaining tree steps at once, adding up the total distance traveled and instantly reaching your destination tree even if there wouldn’t have been enough trees along the way to make the journey one at a time.
