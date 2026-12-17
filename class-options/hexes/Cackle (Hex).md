---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Witch"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: cackle-hex
    name: "Cackle (Hex)"
    tags: [option-type/hex, witch-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: chant-hex
        maximum: 0
---

# Cackle

_A [[rangoric-srd/classes/Witch#^witch-hex|hex]] (Su)._

A witch can cackle madly as a move action. Any creature that is within 30 feet that is under the effects of an [[rangoric-srd/class-options/hexes/Agony (Hex)|agony hex]], [[rangoric-srd/class-options/hexes/Charm (Hex)|charm hex]], [[rangoric-srd/class-options/hexes/Evil Eye (Hex)|evil eye hex]], [[rangoric-srd/class-options/hexes/Fortune (Hex)|fortune hex]], or [[rangoric-srd/class-options/hexes/Misfortune (Hex)|misfortune hex]] caused by the witch has the duration of that hex extended by 1 round.

A character can't have both this hex and the shaman's [[rangoric-srd/class-options/hexes/Chant (Hex)|chant]] hex.
