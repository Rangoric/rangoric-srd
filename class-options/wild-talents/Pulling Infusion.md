---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["void"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-pulling-infusion
    name: "Pulling Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/void
        minimum: 1
        as-of: levels
---

# Pulling Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Void Element|void]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity]], [[rangoric-srd/class-options/wild-talents/Void Blast|void]]
- **Defense**: none

Your kinetic blast pulls foes toward you. Attempt a [[rangoric-srd/combat/Combat Maneuvers#Drag|drag]] combat maneuver check against each target damaged by your infused blast (the blast always drags the foe closer to you), using your Constitution modifier instead of your Strength modifier to determine your bonus. This infusion can pull a foe a maximum of 5 feet. You can increase the maximum distance pulled by 5 feet per additional point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] accepted.
