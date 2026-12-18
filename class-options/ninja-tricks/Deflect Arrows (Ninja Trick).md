---
srd-type: "class-option"
section: "Class Options"
option-type: "ninja-trick"
class: ["Ninja"]
master: false
sneak-attack: false
level: 2
tags: [option-type/ninja-trick]
status: draft
pi-review: 2026-11-08
cards:
  - id: ninja-trick-deflect-arrows
    name: "Deflect Arrows"
    tags: [option-type/ninja-trick, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: improved-unarmed-strike
        count: 1
        as-of: levels
    decks:
      - id: ninja-trick-deflect-arrows-feat
        name: "Bonus Feat"
        granted: true
        cards: [deflect-arrows]
---

# Deflect Arrows

_A [[rangoric-srd/classes/Ninja#^ninja-tricks|ninja trick]]._

A ninja who selects this ninja trick gains the [[rangoric-srd/feats/Deflect Arrows|Deflect Arrows]] feat as a bonus feat. The ninja must have the [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] combat feat before taking this trick.
