---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Waves"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: water-sight-hex
    name: "Water Sight (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: waves-spirit
        count: 1
---

# Water Sight

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Waves Spirit|waves spirit]]._

The shaman sees through fog and mist without penalty as long as there is enough light to otherwise allow her to see normally. At 7th level, she can use _[[rangoric-srd/spells/Scrying|scrying]]_, using any calm pool of water that's at least 1 foot in diameter as the sole focus. At 15th level, this functions as _[[rangoric-srd/spells/Scrying, Greater|greater scrying]]_. She can use these abilities for a number of rounds per day equal to her shaman level, but these rounds do not need to be consecutive.
