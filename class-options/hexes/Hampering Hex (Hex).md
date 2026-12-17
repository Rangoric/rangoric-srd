---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Battle"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: hampering-hex-hex
    name: "Hampering Hex (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-spirit
        count: 1
---

# Hampering Hex

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Battle Spirit|battle spirit]]._

The shaman causes a creature within 30 feet to take a –2 penalty to AC and CMD for a number of rounds equal to the shaman's level. It attacks Will, and a miss reduces this to just 1 round. At 8th level, the penalty becomes –4. Whether it hits or misses, a creature affected by a hampering hex cannot be the target of this hex again for 24 hours.
