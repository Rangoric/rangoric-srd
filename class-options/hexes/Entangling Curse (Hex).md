---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Nature"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: entangling-curse-hex
    name: "Entangling Curse (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-spirit
        count: 1
---

# Entangling Curse

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Nature Spirit|nature spirit]]._

The shaman entangles a creature within 30 feet for a number of rounds equal to the shaman's Charisma modifier (minimum 1). It attacks Reflex, and a miss negates this effect. Whether it hits or misses, the creature cannot be the target of this hex again for 24 hours.
