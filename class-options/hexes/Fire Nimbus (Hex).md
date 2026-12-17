---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Flame"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: fire-nimbus-hex
    name: "Fire Nimbus (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        count: 1
---

# Fire Nimbus

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Flame Spirit|flame spirit]]._

The shaman causes a creature within 30 feet to gain a nimbus of fire. Though this doesn't harm the creature, it does cause the creature to emit light like a torch, preventing it from gaining any benefit from concealment or invisibility. The target also takes a –2 penalty on defenses against spells or effects that deal fire damage. The fire nimbus lasts for a number of rounds equal to the shaman's level. It attacks Will, and a miss negates this effect. Whether it hits or misses, the creature cannot be the target of this hex again for 24 hours.
