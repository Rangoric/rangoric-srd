---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Battle", "Life"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: curse-of-suffering-hex
    name: "Curse of Suffering (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: battle-spirit
          second: life-spirit
        minimum: 1
---

# Curse of Suffering

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Battle Spirit|battle]] and [[rangoric-srd/class-options/spirits/Life Spirit|life]] spirits._

The shaman causes a creature within 30 feet to take more damage from bleed effects and causes its wounds to heal at a slower rate. When the cursed creature takes bleed damage, it takes 1 additional point of bleed damage (even if the bleed is ability damage). Furthermore, when the target is subject to an effect that would restore its hit points, that effect restores only half the normal amount of hit points. This curse lasts for a number of rounds equal to the shaman's level. After the duration ends, the creature cannot be the target of this hex again for 24 hours.
