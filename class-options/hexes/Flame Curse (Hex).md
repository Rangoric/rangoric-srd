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
  - id: flame-curse-hex
    name: "Flame Curse (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: flame-spirit
        count: 1
---

# Flame Curse

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Flame Spirit|flame spirit]]._

The shaman causes a creature within 30 feet to become vulnerable to fire until the end of the shaman's next turn. If the creature is already vulnerable to fire, this hex has no effect. Fire immunity and resistances apply as normal, and a miss by the effect that caused the damage reduces it as normal. At 8th and 16th levels, the duration of this hex is extended by 1 round. After the vulnerability ends, the creature cannot be the target of this hex again for 24 hours.
