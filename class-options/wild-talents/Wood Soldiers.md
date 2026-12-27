---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["wood"]
talent-type: "utility"
talent-level: 8
burn: "1"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-wood-soldiers
    name: "Wood Soldiers"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/8, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/wood
        minimum: 1
        as-of: levels
---

# Wood Soldiers

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Wood Element|wood]]
- **Type**: utility (Su)
- **Level**: 8
- **Burn**: 1

Your presence animates surrounding plant life and causes it to fight by your side. Each time you recover [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you automatically use this ability once and ignore the burn cost. This functions as _[[rangoric-srd/spells/Wooden Phalanx|wooden phalanx]]_, except you always animate four golems, and the duration lasts until the next time you recover burn.

If you have [[rangoric-srd/class-options/wild-talents/Spring Blast|spring blast]], one of your golems gains a 30-foot fly speed (average maneuverability).

If you have [[rangoric-srd/class-options/wild-talents/Summer Blast|summer blast]], one of your golems is healed by fire damage, is vulnerable to cold, and deals 1d6 extra points of fire damage on slam attacks and when splintering.

If you have [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn blast]], one of your golems gains a 20-foot burrow speed.

If you have [[rangoric-srd/class-options/wild-talents/Winter Blast|winter blast]], one of your golems deals 1d6 extra points of cold damage on its slam attacks and when splintering. Each of the above modifications must apply to a different golem.
