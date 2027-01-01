---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "You receive a +1 trait bonus on Engineering and Society checks. One of these skills (your choice) is a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-guardian-of-the-forge
    name: "Guardian of the Forge"
    tags: [trait, trait-type/religion]
    pick-tags: [trait-skill/guardian-of-the-forge]
    prerequisites:
      - query: query-patron-deity
        count: 1
    effects:
      - on: Engineering
        type: trait
        magnitude: 1
      - on: Society
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Guardian of the Forge

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

Your god's sacred duties are to protect the faithful, take lessons from the great craftsmen and strategists of the past, and prepare against dark times. You receive a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Engineering|Engineering]] and [[rangoric-srd/skills/Society|Society]] checks. One of these skills (your choice) is a class skill for you.
