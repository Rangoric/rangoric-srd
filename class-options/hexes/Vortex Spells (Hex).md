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
  - id: vortex-spells-hex
    name: "Vortex Spells (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: wind-spirit
        count: 1
---

# Vortex Spells

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Wind Spirit|wind spirit]]._

Whenever the shaman confirms a critical hit against an opponent with a spell, the target is staggered for 1 round. At 11th level, the duration increases to 1d4 rounds.
