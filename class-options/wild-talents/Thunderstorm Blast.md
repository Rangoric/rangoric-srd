---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["air"]
talent-type: "composite blast"
talent-level: "—"
burn: "2"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-thunderstorm-blast
    name: "Thunderstorm Blast"
    tags: [option-type/wild-talent, wild-talent-type/composite-blast, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: air-element
        count: 1
        as-of: levels
      - query: query-expanded-element-primary
        minimum: 1
        as-of: levels
---

# Thunderstorm Blast

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Air Element|air]]
- **Type**: composite blast (Sp)
- **Level**: —
- **Burn**: 2
- **Prerequisites**: [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|primary element]] ([[rangoric-srd/class-options/elements/Air Element|air]]), [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]] ([[rangoric-srd/class-options/elements/Air Element|air]])
- **Blast Type**: physical
- **Damage**: half bludgeoning, half electricity

You batter a single foe with a gust of air crackling with electricity.
