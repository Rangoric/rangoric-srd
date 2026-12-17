---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Lore"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: benefit-of-wisdom-hex
    name: "Benefit of Wisdom (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
---

# Benefit of Wisdom

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Lore Spirit|lore spirit]]._

The shaman relies on wisdom rather than intellect to gain and retain knowledge. She can use her Wisdom modifier instead of her Intelligence modifier on all Intelligence-based skill checks.
