---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "defense"
talent-level: "—"
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-shroud-of-water
    name: "Shroud of Water"
    tags: [option-type/wild-talent, wild-talent-type/defense, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Shroud of Water

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Defense Wild Talents|defense wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: defense (Su)
- **Level**: —
- **Burn**: 0

You surround yourself with a shroud of water, ice, or both that protects you from harm. The shroud can either cover your body, functioning as armor, or float around you and block attacks, functioning as a shield. It grants either a +4 armor bonus to AC or a +2 shield bonus to AC, and you can change the type of bonus as a standard action. This bonus increases by 1 for every 4 kineticist levels you possess beyond 2nd. By accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you can increase the bonus by 1 until the next time your burn is removed. You can increase the bonus multiple times in this way, but it can’t be increased by more than 50% of its starting value. When you change the shroud to grant a shield bonus, any bonus in excess of this limit doesn’t apply, but it remains if you change the shroud’s bonus type again. Whenever you accept burn while using a water wild talent, the water coalescing around you allows your shroud to grant both the armor bonus and the shield bonus for 1 round. You can dismiss or restore this effect as an immediate action.
