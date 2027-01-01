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
    on: Attacks Of Opportunity
    type: untyped
    magnitude: 1
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-spirit
        count: 1
    decks:
      - id: battle-master-hex-feats
        name: "Bonus Feats"
        cards:
          - id: battle-master-weapon-specialization
            name: "Battle Master (8th level)"
            tags: [conditional-grant]
            applies-when-query: query-battle-master-8th-level
            decks:
              - id: battle-master-weapon-specialization-feat
                name: "Bonus Feat"
                granted: true
                cards: [weapon-specialization] # its pick is the shaman's weapon
          - id: battle-master-greater-weapon-focus # the feat's effects for the weapon Weapon Specialization picked, not its card, which would take a second pick
            name: "Battle Master (16th level)"
            tags: [conditional-grant]
            applies-when-query: query-battle-master-16th-level
            effects:
              - on: Attack
                type: greater-weapon-focus
                magnitude: 1
                for-query: query-battle-master-weapon
              - on: Greater Weapon Focus
                type: base
                magnitude: 1
                for-query: query-battle-master-weapon
  - id: query-battle-master-8th-level # 1 or more from shaman level 8
    name: "Battle Master at 8th Level"
    tags: [query]
    steps:
      - add-query: query-shaman-level
      - divide: 8
  - id: query-battle-master-16th-level # 1 or more from shaman level 16
    name: "Battle Master at 16th Level"
    tags: [query]
    steps:
      - add-query: query-shaman-level
      - divide: 16
  - id: query-battle-master-weapon-cards
    name: "Battle Master: 8th Level"
    tags: [query]
    include-carried: true # its feat is found while switched off as already held
    find:
      - cards-by-template: battle-master-weapon-specialization
  - id: query-battle-master-weapon # 1 for the weapon the hex's own Weapon Specialization picked; asked about an attack
    name: "Battle Master Weapon"
    tags: [query]
    within: query-battle-master-weapon-cards
    steps:
      - add-value: Weapon Specialization
        best-of: [base]
---

# Battle Master

_A [[rangoric-srd/classes/Shaman#^shaman-hex|shaman hex]] (Ex) of the [[rangoric-srd/class-options/spirits/Battle Spirit|battle spirit]]._

The shaman makes an extra attack of opportunity each round. This ability stacks with the attacks of opportunity granted by the [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]] feat. At 8th level, the shaman gains the [[rangoric-srd/feats/Weapon Specialization|Weapon Specialization]] feat in a weapon of her choice as a bonus feat. At 16th level, the shaman gains the [[rangoric-srd/feats/Greater Weapon Focus|Greater Weapon Focus]] feat as a bonus feat, for the same weapon chosen for Weapon Specialization. The shaman doesn't need to meet the prerequisites of these feats.
