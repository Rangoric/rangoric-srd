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
  - id: ki-power-slow-fall
    name: "Slow Fall"
    tags: [option-type/ki-power, unique, action]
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
          - query: query-fall-near-wall # "he must be adjacent to a wall"
            minimum: 1
---

# Slow Fall

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

A monk within arm's reach of a wall can use it to slow his descent by expending 1 point from his ki pool. When he uses this ability, he takes no damage from the fall (as if using _[[rangoric-srd/spells/Feather Fall|feather fall]]_), but he must be adjacent to a wall for the length of the fall (although this can be used to reduce the damage from a fall if only part of it is adjacent to a wall).
