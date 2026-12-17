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
  - id: confusion-curse-hex
    name: "Confusion Curse (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
---

# Confusion Curse

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Lore Spirit|lore spirit]]._

The shaman's command of lore can cause weaker minds to become mired in confusion. The shaman chooses a single intelligent target within 30 feet. It attacks that creature’s Will, and on a hit the creature becomes confused for a number of rounds equal to the shaman's Charisma modifier (minimum 1). Once affected by this hex, the creature cannot be the target of this hex again for 24 hours.
