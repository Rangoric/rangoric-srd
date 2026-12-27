---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 3
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-touchsight
    name: "Touchsight"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/3, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
---

# Touchsight

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Su)
- **Level**: 3
- **Burn**: 0

You attach strands of aether to everything your telekinesis touches. Any time you damage a creature using your [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinetic blast]], as long as that creature doesn’t use a teleportation effect, you can see that creature at any distance as if using [[rangoric-srd/rules/Special Abilities and Conditions#Blindsight and Blindsense|blindsight]] until the end of your next turn. Immediately after damaging a creature, you can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to strengthen the strands of aether attached to that creature, increasing the duration of the touchsight on that creature to 1 round per kineticist level.
