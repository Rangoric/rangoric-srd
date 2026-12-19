---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 4
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-empty-body
    name: "Empty Body"
    tags: [option-type/ki-power, unique, action]
    action-type: move
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
        amount: 3
---

# Empty Body

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

A monk with this ki power gains the ability to assume an ethereal state for 1 minute as though using the spell _[[rangoric-srd/spells/Etherealness|etherealness]]_, using his monk level as his caster level. Using this ability is a move action that consumes 3 points from the monk's ki pool. This ability affects only the monk and cannot be used to make other creatures ethereal.
