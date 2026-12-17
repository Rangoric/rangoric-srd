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
  - id: stone-stability-hex
    name: "Stone Stability (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: stone-spirit
        count: 1
---

# Stone Stability

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Stone Spirit|stone spirit]]._

The shaman receives a +4 bonus to her CMD when resisting bull rush or trip attempts as long as she is standing on the ground. At 5th level, the shaman receives [[rangoric-srd/feats/Improved Trip|Improved Trip]] as a bonus feat. At 10th level, the shaman receives [[rangoric-srd/feats/Greater Trip|Greater Trip]] as a bonus feat. The shaman does not need to meet the prerequisites of these feats.
