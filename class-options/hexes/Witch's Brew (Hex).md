---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "major hex"
class: ["Witch"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-07
cards:
  - id: witchs-brew-hex
    name: "Witch's Brew (Hex)"
    tags: [option-type/hex, witch-hex, witch-hex/major, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: cauldron-hex
        count: 1
        as-of: levels
---

# Witch's Brew

_A [[rangoric-srd/classes/Witch#^witch-major-hex|major hex]] (Ex)._

When the witch uses her cauldron to brew a potion, she may spend double the cost to create 2 identical potions that day instead of just 1. At 15th level, she may spend triple the cost to create 3 identical potions that day. The witch must have the [[rangoric-srd/class-options/hexes/Cauldron (Hex)|cauldron hex]] to select this hex.
