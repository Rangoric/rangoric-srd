---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Witch"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-07
cards:
  - id: poison-steep-hex
    name: "Poison Steep (Hex)"
    tags: [option-type/hex, witch-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: cauldron-hex
        count: 1
        as-of: levels
---

# Poison Steep

_A [[rangoric-srd/classes/Witch#^witch-hex|hex]] (Sp)._

The witch can use her cauldron to brew a foul toxin in which she can steep fruits and other delicious edibles, transforming them so that when eaten, they have the same effect as a _[[rangoric-srd/spells/Poison|poison]]_ spell. Brewing the toxin and then steeping the food takes 1 hour in total; steeping can affect up to 1 pound of food. The food is poisoned for 24 hours, and the poison cannot be transferred to other objects. The food tastes normal, but magic detects it as poisonous. The witch must have the [[rangoric-srd/class-options/hexes/Cauldron (Hex)|cauldron hex]] to select this hex.
