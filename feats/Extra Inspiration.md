---
srd-type: "feat"
section: "Feats"
prerequisites: "Amateur Investigator or inspiration class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "You gain three extra uses per day of inspiration in your inspiration pool."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-inspiration
    name: "Extra Inspiration"
    tags: [feat]
    pick-tags: [inspiration-pool]
    prerequisites:
      - query: query-inspiration-pool
        minimum: 1
        as-of: levels
      - query: query-extra-inspiration-room
        minimum: 1
        as-of: levels
    on: Inspiration Uses
    type: untyped
    magnitude: 3
    for: pick
  - id: query-extra-inspiration-room
    name: "Extra Inspiration: Room for Another"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-card-by-id
        query-params:
          id: extra-inspiration
      - at-least: 0
      - add-query: query-class-levels
        query-params:
          class: class-level/investigator
---

# Extra Inspiration

_Feat_

- **Prerequisites** [[rangoric-srd/feats/Amateur Investigator|Amateur Investigator]] or [[rangoric-srd/classes/Investigator#^investigator-inspiration|inspiration]] class feature

You are more able to draw upon inspiration than most.

**Benefit**: You gain three extra uses per day of inspiration in your inspiration pool.

**Special**: If you have levels in the [[rangoric-srd/classes/Investigator|investigator]] class, you can take this feat multiple times. Each time you do, you gain three extra uses of inspiration per day.
