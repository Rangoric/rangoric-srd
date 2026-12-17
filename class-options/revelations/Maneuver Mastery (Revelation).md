---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Battle"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-maneuver-mastery
    name: "Maneuver Mastery (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: battle-mystery
        count: 1
---

# Maneuver Mastery

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Ex) of the [[rangoric-srd/class-options/mysteries/Battle Mystery|battle]] mystery._

Select one type of combat maneuver. When performing the selected maneuver, you treat your oracle level as your base attack bonus (plus the BAB from other classes) when determining your CMB. At 7th level, you gain the Improved feat (such as [[rangoric-srd/feats/Improved Trip|Improved Trip]]) that grants you a bonus when performing that maneuver. At 11th level, you gain the Greater feat (such as [[rangoric-srd/feats/Greater Trip|Greater Trip]]) that grants you a bonus when performing that maneuver. You do not need to meet the prerequisites to receive these feats.
