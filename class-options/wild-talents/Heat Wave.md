---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 3
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-heat-wave
    name: "Heat Wave"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-heat-adaptation
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-searing-flesh
        count: 1
        as-of: levels
---

# Heat Wave

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Sp)
- **Level**: 3
- **Burn**: 1
- **Prerequisites**: [[rangoric-srd/class-options/wild-talents/Heat Adaptation|heat adaptation]], [[rangoric-srd/class-options/wild-talents/Searing Flesh|searing flesh]]

You create an aura of shimmering heat that distorts the area around you. Until the next time your [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] is removed, you can begin or end the heat aura as a swift action. The temperature in the area 30 feet around you rises by 5° F per kineticist level you possess, to a maximum modified temperature of 120° F. If this brings the temperature to at least 90° F, all attacks made by creatures within 5 feet of you suffer a 20% miss chance due to concealment. You are immune to these effects, as are those immune to fire or benefiting from _[[rangoric-srd/spells/Endure Elements|endure elements]]_.
