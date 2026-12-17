---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Nature"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: erosion-curse-hex
    name: "Erosion Curse (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-spirit
        count: 1
---

# Erosion Curse

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Nature Spirit|nature spirit]]._

The shaman summons the powers of nature to erode a construct or object within 30 feet. This erosion deals 1d6 points of damage per 2 shaman levels, ignoring hardness and damage reduction. If used against a construct or an object in another creature's possession, it attacks the Reflex of the construct or the creature possessing the object, and a miss halves the damage. Once an object or a construct is damaged by this erosion, it cannot be the target of this hex again for 24 hours.
