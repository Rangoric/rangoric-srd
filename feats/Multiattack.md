---
srd-type: "feat"
section: "Feats"
prerequisites: "Three or more natural attacks."
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: multiattack
    name: "Multiattack"
    tags: [combat-style-level/natural-weapon-10, feat, unique]
    prerequisites:
      - query: query-natural-attacks
        minimum: 3
        as-of: levels
    effects:
      - on: Attack
        type: untyped
        magnitude: 3
        for-query: query-weapon-natural-secondary
  - id: query-multiattack
    name: "Has Multiattack"
    tags: [query]
    steps:
      - count-cards-by-template: multiattack
      - at-most: 1
---

# Multiattack

**Prerequisite**: Three or more natural attacks.

**Benefit**: The creature’s secondary attacks with natural weapons take only a –2 penalty.

**Normal**: Without this feat, the creature’s secondary attacks with natural weapons take a –5 penalty.
