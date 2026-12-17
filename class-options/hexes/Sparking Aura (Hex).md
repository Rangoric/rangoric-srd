---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Wind"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: sparking-aura-hex
    name: "Sparking Aura (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-spirit
        count: 1
---

# Sparking Aura

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Wind Spirit|wind spirit]]._

The shaman causes a creature within 30 feet to spark and shimmer with electrical energy. Though this does not harm the creature, it does cause the creature to emit light like a torch, preventing it from gaining any benefit from concealment or invisibility. Furthermore, while the aura lasts, whenever the target is hit with a metal melee weapon, it also takes an amount of electricity damage equal to the shaman's Charisma modifier. The sparking aura lasts 1 round for every 2 shaman levels the shaman possesses. Once the aura ends, the creature cannot be the target of this hex again for 24 hours.
