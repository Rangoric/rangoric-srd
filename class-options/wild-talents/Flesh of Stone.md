---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["earth"]
talent-type: "defense"
talent-level: "—"
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flesh-of-stone
    name: "Flesh of Stone"
    tags: [option-type/wild-talent, wild-talent-type/defense, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/earth
        minimum: 1
        as-of: levels
---

# Flesh of Stone

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Defense Wild Talents|defense wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Earth Element|earth]]
- **Type**: defense (Su)
- **Level**: —
- **Burn**: 0

Your skin hardens like stone, dampening the impact of most attacks. You gain DR 1/adamantine. This DR increases by 1 for every 2 kineticist levels you possess beyond 2nd. By accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you can increase the DR by 1 until the next time your burn is removed, to a maximum DR equal to your kineticist level. Whenever you accept burn while using an earth wild talent, the energy surging through you causes your [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|damage reduction]] to change from DR/adamantine to DR/— for 1 round. You can dismiss and restore this effect as an immediate action.
