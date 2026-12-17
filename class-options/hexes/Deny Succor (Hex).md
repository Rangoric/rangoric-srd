---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Life"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: deny-succor-hex
    name: "Deny Succor (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-spirit
        count: 1
---

# Deny Succor

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Life Spirit|life spirit]]._

The shaman can place this hex on a single creature within 30 feet. The target does not heal damage from cure spells and does not benefit from any spells or effects that remove conditions. This effect lasts for a number of rounds equal to 1/2 the shaman's level. It attacks Will, and a miss negates this effect. Whether it hits or misses, the creature cannot be the target of this hex again for 24 hours.
