---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 7
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-spell-deflection
    name: "Spell Deflection"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/7, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
---

# Spell Deflection

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 7
- **Burn**: 0

You weave strands of aether around yourself in order to deflect targeted magic back at the caster. Until the beginning of your next turn, every time you are targeted by a spell that could be affected by _[[rangoric-srd/spells/Spell Turning|spell turning]]_, roll 1d10–1 and determine the effects of the spell as if you had spell turning with that many spell levels remaining. You can accept 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] to increase the duration to 10 minutes per kineticist level you possess, but in that case, it deflects only 10 spell levels in total (still rolled 1d10–1 at a time) before ending early.
