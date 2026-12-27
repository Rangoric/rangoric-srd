---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["water"]
talent-type: "utility"
talent-level: 1
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-slick
    name: "Slick"
    tags: [option-type/wild-talent, wild-talent-type/utility, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/water
        minimum: 1
        as-of: levels
---

# Slick

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Water Element|water]]
- **Type**: utility (Sp)
- **Level**: 1
- **Burn**: 0
- **Defense**: Reflex
- **Spell Resistance**: no

As a standard action, you call forth slippery water or ice, creating any of the effects of the _[[rangoric-srd/spells/Grease|grease]]_ spell for 1 round. You can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] at the start of your next turn to extend the duration to 1 minute per kineticist level you possess.
