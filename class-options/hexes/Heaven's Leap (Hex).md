---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Heavens"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: heavens-leap-hex
    name: "Heaven's Leap (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        count: 1
---

# Heaven's Leap

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Heavens Spirit|heavens spirit]]._

The shaman is adept at creating tiny tears in the fabric of space, and temporarily stitching them together to reach other locations through a limited, one-way wormhole. As a standard action, the shaman can designate herself or a single ally that she can see who is within 30 feet of her. She can move that creature as if it were subject to _[[rangoric-srd/spells/Jester’s Jaunt|jester's jaunt]]_. Once targeted by this hex, the ally cannot be the target of this hex again for 24 hours.
