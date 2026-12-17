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
  - id: guiding-star-hex
    name: "Guiding Star (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: heavens-spirit
        count: 1
---

# Guiding Star

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Heavens Spirit|heavens spirit]]._

Whenever the shaman can see the open sky at night, she can determine her precise location and can add her Wisdom modifier to her Charisma modifier on all Charisma-based skill checks. In addition, once per night while outdoors, she can cast one spell as if it were modified by the [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], or [[rangoric-srd/feats/Still Spell|Still Spell]] feat without increasing the spell's casting time or level. The shaman doesn't need to possess the feat to use this ability.
