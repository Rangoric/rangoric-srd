---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 4
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-spying-touchsight
    name: "Spying Touchsight"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/4, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: wild-talent-touchsight
        count: 1
        as-of: levels
---

# Spying Touchsight

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 4
- **Burn**: 0
- **Prerequisite**: [[rangoric-srd/class-options/wild-talents/Touchsight (Wild Talent)|touchsight]]

You attach a sticky strand of invisible aether to a target and then project your senses along the strand, allowing you to spy on that target. Attaching the strand of aether requires a ranged touch attack, but if you activate this ability while your target is under the effect of your [[rangoric-srd/class-options/wild-talents/Touchsight (Wild Talent)|touchsight]], you can use the strands from your touchsight instead.

Once you have activated spying touchsight, you can concentrate on it to spy on your target with any of your five senses (though your own body no longer benefits from the senses you project); the strand lasts as long you concentrate, though you can switch which senses you are projecting each round. A creature using _[[rangoric-srd/spells/See Invisibility|see invisibility]]_ or a similar effect can notice the trailing strand of aether and follow it back to you.

A creature can break your spying touchsight by dispelling it, but otherwise, the only way to break the strand is if one of you uses a teleportation effect, moves more than 1 mile from the other, or is completely blocked from the other in all directions (such as if one of you were inside a _[[rangoric-srd/spells/Telekinetic Sphere|telekinetic sphere]]_).
