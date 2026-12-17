---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: witch-hex-hex
    name: "Witch Hex (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    decks:
      - id: witch-hex-hex-choice
        name: "Witch Hex"
        capacity:
          - tag: witch-hex
            value: 1
          - tag: shaman-hex
            value: 0
          - tag: witch-hex/major
            value: 0
          - tag: witch-hex/grand
            value: 0
---

# Witch Hex

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]]._

The shaman selects any one hex normally available through the [[rangoric-srd/classes/Witch#^witch-hex|witch's hex]] class feature (see the [[rangoric-srd/class-options/hexes/Hexes#^witch-hexes|witch's hexes]]). She treats her shaman level as her witch level when determining the powers and abilities of the hex. She uses her Wisdom modifier in place of her Intelligence modifier for the hex. She cannot select major hexes or grand hexes using this ability. The shaman cannot select a witch hex that has the same name as a shaman hex.
