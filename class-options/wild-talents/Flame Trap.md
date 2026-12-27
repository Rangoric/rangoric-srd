---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["fire"]
talent-type: "utility"
talent-level: 2
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-flame-trap
    name: "Flame Trap"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/2, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/fire
        minimum: 1
        as-of: levels
---

# Flame Trap

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Fire Element|fire]]
- **Type**: utility (Sp)
- **Level**: 2
- **Burn**: 0

You lay a fiery trap on a container, ensuring the destruction of sensitive documents while punishing those who would steal your secrets. In order to weave the trap, you must spend 10 minutes in contact with the container you wish to trap. At the end of that time, the container is trapped until the next time you use this wild talent or until it triggers. Any creature other than you who opens the container takes damage as from your [[rangoric-srd/class-options/wild-talents/Fire Blast|fire blast]] (or [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame blast]], if you have it). The damage affects the creature automatically if it is touching the container, but if it opens the container from within 30 feet, the damage attacks its Reflex (a miss negates it), and if it opens the container from farther still, it takes no damage.

Whether or not the creature that opened the container takes damage, your kinetic blast damage also affects any items within the container that you choose, as well as the container, if you wish it, and leaves all other items undamaged.

This counts as a magical trap with an [[rangoric-srd/skills/Investigation|Investigation]] and [[rangoric-srd/skills/Engineering|Engineering]] DC equal to 10 + your kineticist level + your Dexterity modifier. You can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] when using flame trap to make a new trap without dismissing any previous traps. If you do, the trap lasts until the next time you recover burn.
