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
  - id: lure-of-the-heavens-hex
    name: "Lure of the Heavens (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        count: 1
---

# Lure of the Heavens

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Heavens Spirit|heavens spirit]]._

The shaman's connection to the skies above is so strong that her feet barely touch the ground. At 1st level, she no longer leaves tracks. At 5th level, she can hover up to 6 inches above the ground or liquid surfaces. At 10th level, the shaman gains the ability to _[[rangoric-srd/spells/Fly|fly]]_ (as the spell) for a number of minutes per day equal to her shaman level—the duration does not need to be consecutive, but it must be used in 1-minute increments.
