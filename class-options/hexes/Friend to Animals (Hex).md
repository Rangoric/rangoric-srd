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
  - id: friend-to-animals-hex
    name: "Friend to Animals (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-spirit
        count: 1
---

# Friend to Animals

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Nature Spirit|nature spirit]]._

The shaman can spontaneously cast _[[rangoric-srd/spells/Summon Nature’s Ally I|summon nature's ally]]_ spells as a [[rangoric-srd/classes/Druid|druid]]. In addition, all animals within 30 feet of the shaman receive a sacred bonus on all defenses equal to the shaman's Charisma modifier.
