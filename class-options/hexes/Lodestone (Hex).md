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
  - id: lodestone-hex
    name: "Lodestone (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-spirit
        count: 1
---

# Lodestone

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Stone Spirit|stone spirit]]._

The shaman causes one creature within 30 feet to become heavy and lethargic. The creature is treated as if it were carrying a medium load. If the creature is already carrying a medium load, it is instead treated as if it were carrying a heavy load. If the creature is carrying a heavy load, its maximum Dexterity bonus to AC is reduced to +0, it takes a –9 armor check penalty, and its movement is reduced to 5 feet. The effect lasts for a number of rounds equal to the shaman's level. It attacks Will, and a miss negates this effect. Whether it hits or misses, the creature cannot be the target of this hex again for 24 hours.
