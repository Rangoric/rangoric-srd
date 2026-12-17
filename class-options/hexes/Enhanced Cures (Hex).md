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
  - id: enhanced-cures-hex
    name: "Enhanced Cures (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: life-spirit
        count: 1
---

# Enhanced Cures

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Life Spirit|life spirit]]._

When the shaman casts a cure spell, the maximum number of hit points healed is based on her shaman level, not the limit imposed by the spell. For example an 11th-level shaman with this hex can cast _[[rangoric-srd/spells/Cure Light Wounds|cure light wounds]]_ to heal 1d8+11 hit points instead of the normal 1d8+5 maximum.
