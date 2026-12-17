---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Heavens"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: enveloping-void-hex
    name: "Enveloping Void (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        count: 1
---

# Enveloping Void

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Heavens Spirit|heavens spirit]]._

The shaman curses one creature with the dark void. As a standard action, the shaman can cause one enemy within 30 feet to treat the light level as two steps lower: bright light becomes dim light, normal light becomes darkness, and areas of dim light and darkness become supernaturally dark (like darkness, but even creatures with darkvision cannot see). This effect lasts for a number of rounds equal to the shaman's level. It attacks Will, and a miss negates this effect. Whether it hits or misses, the creature cannot be the target of this hex again for 24 hours.
