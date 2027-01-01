---
srd-type: "feat"
section: "Feats"
prerequisites: "Acrobatics 5 ranks or slow fall ki power."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "When you are within arm’s reach of a wall, you can slow your descent, as long as you are not in heavy armor. You take damage as if the fall were 10 feet shorter than it actually is. This ability stacks with the slow fall ki power."
cssclasses: [srd-card, srd-feat]
cards:
  - id: slow-faller
    name: "Slow Faller"
    tags: [feat]
    prerequisites:
      - query: query-slow-faller-prerequisite
        minimum: 1
        as-of: levels
    on: Fall Distance # "as if the fall were 10 feet shorter"; it stacks with itself
    type: untyped
    magnitude: -10
    conditional-when-query: query-slow-faller
  - id: query-slow-faller-prerequisite # Acrobatics 5 ranks, or the slow fall ki power
    name: "Slow Faller Prerequisite"
    tags: [query]
    steps:
      - add-value: Acrobatics
        sum-of: [ranks]
      - divide: 5 # below 5 ranks a fraction, rounded down to 0 at the end
      - at-most: 1
      - count-cards-by-template: ki-power-slow-fall
      - at-most: 1
  - id: query-slow-faller # near a wall and not in heavy armor
    name: "Slow Faller"
    tags: [query]
    steps:
      - add-query: query-fall-near-wall
      - multiply-query: query-no-heavy-armor
---

# Slow Faller

_Feat_

- **Prerequisites** [[rangoric-srd/skills/Acrobatics|Acrobatics]] 5 ranks or [[rangoric-srd/class-options/ki-powers/Slow Fall (Ki Power)|slow fall]] ki power

You can reduce the amount of falling damage you take when you are close to a wall.

**Benefit**: When you are within arm’s reach of a wall, you can slow your descent, as long as you are not in heavy armor. You take damage as if the fall were 10 feet shorter than it actually is. This ability stacks with the [[rangoric-srd/class-options/ki-powers/Slow Fall (Ki Power)|slow fall]] ki power.

**Special**: You can take this feat multiple times. Each time you do, you take damage as if the fall were an additional 10 feet shorter.
