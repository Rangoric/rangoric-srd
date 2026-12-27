---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether", "air", "earth", "void", "water", "wood"]
talent-type: "substance infusion"
talent-level: 1
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-pushing-infusion
    name: "Pushing Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, unique]
    prerequisites:
      - query: query-kinetic-elements-6
        query-params:
          first: kinetic-element/aether
          second: kinetic-element/air
          third: kinetic-element/earth
          fourth: kinetic-element/void
          fifth: kinetic-element/water
          sixth: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Pushing Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Aether Element|aether]], [[rangoric-srd/class-options/elements/Air Element|air]], [[rangoric-srd/class-options/elements/Earth Element|earth]], [[rangoric-srd/class-options/elements/Void Element|void]], [[rangoric-srd/class-options/elements/Water Element|water]], or [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: substance infusion
- **Level**: 1
- **Burn**: 1
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Air Blast|air]], [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn]], [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard]], [[rangoric-srd/class-options/wild-talents/Charged Water Blast|charged water]], [[rangoric-srd/class-options/wild-talents/Earth Blast|earth]], [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma]], [[rangoric-srd/class-options/wild-talents/Metal Blast|metal]], [[rangoric-srd/class-options/wild-talents/Mud Blast|mud]], [[rangoric-srd/class-options/wild-talents/Sandstorm Blast|sandstorm]], [[rangoric-srd/class-options/wild-talents/Spring Blast|spring]], [[rangoric-srd/class-options/wild-talents/Steam Blast|steam]], [[rangoric-srd/class-options/wild-talents/Summer Blast|summer]], [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinetic]], [[rangoric-srd/class-options/wild-talents/Verdant Blast|verdant]], [[rangoric-srd/class-options/wild-talents/Void Blast|void]], [[rangoric-srd/class-options/wild-talents/Water Blast|water]], [[rangoric-srd/class-options/wild-talents/Winter Blast|winter]], [[rangoric-srd/class-options/wild-talents/Wood Blast|wood]]
- **Defense**: none

The momentum of your kinetic blast knocks foes back. Attempt a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] combat maneuver check against each target damaged by your infused blast, using your Constitution modifier instead of your Strength modifier to determine your bonus. This infusion can push a foe back by a maximum of 5 feet. You can increase the [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] cost of this infusion to increase the maximum distance pushed by 5 feet per additional point of burn accepted. You can’t use this infusion with a form infusion such as cloud that causes your kinetic blast to lack a clear direction to push.
