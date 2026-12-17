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
  - id: mists-shroud-hex
    name: "Mist's Shroud (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: waves-spirit
        count: 1
---

# Mist's Shroud

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Su) of the [[rangoric-srd/class-options/spirits/Waves Spirit|waves spirit]]._

The shaman touches a willing creature (including herself) and enshrouds that creature in mist. This grants the creature concealment as the _[[rangoric-srd/spells/Blur|blur]]_ spell. The mist dissipates after it causes an attack to miss because of concealment or after 1 minute, whichever comes first. At 8th and 16th levels, the mist lasts for one additional attack. Once this mist around it dissipates, the creature cannot be the target of this hex again for 24 hours.
