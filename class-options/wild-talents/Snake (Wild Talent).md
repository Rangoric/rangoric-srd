---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["universal"]
talent-type: "form infusion"
talent-level: 3
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-snake
    name: "Snake"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wild-talent-extended-range
        count: 1
        as-of: levels
---

# Snake

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|form infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Elements#Universal|universal]]
- **Type**: form infusion
- **Level**: 3
- **Burn**: 2
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Extended Range|extended range]]
- **Associated Blasts**: any
- **Defense**: none

You have fine control over your kinetic blast, allowing you to alter its path to avoid obstacles. You can trace out any path no more than 120 feet long for your blast, potentially allowing you to avoid cover (even total cover). You can choose a path that leads into squares you cannot see.
