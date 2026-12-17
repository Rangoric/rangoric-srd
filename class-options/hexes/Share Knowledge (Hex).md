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
  - id: share-knowledge-hex
    name: "Share Knowledge (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
---

# Share Knowledge

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Lore Spirit|lore spirit]]._

The shaman targets a single willing ally within 30 feet and shares her knowledge and experience with that target for a number of minutes equal to her Charisma modifier. During that time, the subject knows the languages that the shaman does and uses the shaman's skill modifier on all [[rangoric-srd/skills/Knowledge|Knowledge]] checks instead of its own. Once this duration ends, the creature cannot be the target of this hex again for 24 hours.
