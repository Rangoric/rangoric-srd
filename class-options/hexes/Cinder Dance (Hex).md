---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Flame"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: cinder-dance-hex
    name: "Cinder Dance (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        count: 1
---

# Cinder Dance

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Flame Spirit|flame spirit]]._

The shaman's base speed increases by 10 feet. At 5th level, the shaman receives [[rangoric-srd/feats/Nimble Moves|Nimble Moves]] as a bonus feat. At 10th level, the shaman receives [[rangoric-srd/feats/Acrobatic Steps|Acrobatic Steps]] as a bonus feat. The shaman doesn't need to meet the prerequisites of these feats.
