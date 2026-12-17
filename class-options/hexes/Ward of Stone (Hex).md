---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Stone"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: ward-of-stone-hex
    name: "Ward of Stone (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-spirit
        count: 1
---

# Ward of Stone

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Stone Spirit|stone spirit]]._

The shaman touches a willing creature (including herself) and grants a ward of stone. The next time the warded creature is struck with a melee attack, it is treated as if it has DR 5/adamantine. This ward lasts for 1 minute, after which it fades away if not already expended. At 8th and 16th levels, the ward lasts for one additional attack. Once this ward ends, the creature cannot be the target of this hex again for 24 hours.
