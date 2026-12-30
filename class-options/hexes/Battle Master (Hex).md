---
srd-type: "class-option"
section: "Class Options"
option-type: "hex"
hex-type: "hex"
class: ["Shaman"]
spirit: ["Battle"]
tags: [option-type/hex]
status: draft
pi-review: 2026-11-08
cards:
  - id: battle-master-hex
    name: "Battle Master (Hex)"
    tags: [option-type/hex, shaman-hex, unique]
    on: Attacks Of Opportunity # its Weapon Specialization and Greater Weapon Focus at 8th and 16th level aren't given
    type: untyped
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-spirit
        count: 1
---

# Battle Master

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Battle Spirit|battle spirit]]._

The shaman makes an extra attack of opportunity each round. This ability stacks with the attacks of opportunity granted by the [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]] feat. At 8th level, the shaman gains the [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]] feat in a weapon of her choice as a bonus feat. At 16th level, the shaman gains the [[rangoric-srd/feats/Greater Weapon Focus|Greater Weapon Focus]] feat as a bonus feat, for the same weapon chosen for Weapon Specialization. The shaman doesn't need to meet the prerequisites of these feats.
