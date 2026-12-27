---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether", "earth", "water", "wood"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-kinetic-cover
    name: "Kinetic Cover"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-4
        query-params:
          first: kinetic-element/aether
          second: kinetic-element/earth
          third: kinetic-element/water
          fourth: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Kinetic Cover

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Elements**: [[rangoric-srd/class-options/elements/Aether Element|aether]], [[rangoric-srd/class-options/elements/Earth Element|earth]], [[rangoric-srd/class-options/elements/Water Element|water]], or [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 0

You call up elemental matter to defend yourself and your allies from attacks. As a standard action, you can select one face of a square within 30 feet of you and move elemental matter to block that face, providing total cover from that direction. The face you select must be supported by the ground, and the kinetic cover cannot support more than 5 pounds of weight. Water, ice, and telekinetic force are translucent, but earth, metal, mud, and the like are opaque and block line of sight. A creature who strikes the cover can easily destroy it. Regardless of its composition, the cover has hardness 0, AC 5, and 2 hit points per kineticist level you possess. You can have a number of kinetic covers in existence equal to your Constitution modifier + 1/2 your kineticist level.
