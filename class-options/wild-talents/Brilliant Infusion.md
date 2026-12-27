---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "substance infusion"
talent-level: 6
burn: "4"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-brilliant-infusion
    name: "Brilliant Infusion"
    tags: [option-type/wild-talent, wild-talent-type/infusion, wild-talent-level/6, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-flash-infusion
        count: 1
        as-of: levels
---

# Brilliant Infusion

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Infusion Wild Talents|substance infusion wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: substance infusion
- **Level**: 6
- **Burn**: 4
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Flash Infusion|flash infusion]]
- **Associated Blasts**: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame]], [[rangoric-srd/class-options/wild-talents/Fire Blast|fire]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma]]
- **Defense**: none

Your kinetic blast leaves an afterglow that banishes the darkness. Treat each square of the path of your ranged attack kinetic blast, the target square of your melee attack kinetic blast, or the area of your area of effect kinetic blast as the center of a _[[rangoric-srd/spells/Continual Flame|continual flame]]_ effect that lasts until the end of your next turn. This effect counts as a 6th-level spell with the light descriptor.
