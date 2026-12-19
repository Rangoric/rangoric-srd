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
  - id: ninja-trick-feather-fall
    name: "Feather Fall"
    tags: [option-type/ninja-trick, unique, action]
    action-type: immediate
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
      - add-card: feather-falling
        deck: buffs
        prerequisites:
          - query: query-card-by-id # only while falling
            query-params:
              id: falling
            count: 1
---

# Feather Fall

_A [[rangoric-srd/classes/Ninja#^ninja-tricks|ninja trick]] (Su)._

As an immediate action, the ninja can slow her descent as if using _[[rangoric-srd/spells/Feather Fall|feather fall]]_. This ability uses her ninja level as the caster level. Each use of this ability uses up 1 ki point.
