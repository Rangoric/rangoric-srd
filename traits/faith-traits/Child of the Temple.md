---
srd-type: "trait"
section: "Traits"
trait-type: "faith"
tags: [trait-type/faith]
status: draft
pi-review: 2026-11-24
kind: "Faith trait"
summary: "You gain a +1 trait bonus on Society and Theology checks, and one of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-child-of-the-temple
    name: "Child of the Temple"
    tags: [trait, trait-type/faith]
    pick-tags: [trait-skill/child-of-the-temple]
    effects:
      - on: Society
        type: trait
        magnitude: 1
      - on: Theology
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Child of the Temple

_[[rangoric-srd/traits/Character Traits#Faith Traits|Faith trait]]_

You have long served at a temple in a city, and not only did you pick up on many of the nobility's customs, you spent much time in the temple libraries studying your faith. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Society|Society]] and [[rangoric-srd/skills/Theology|Theology]] checks, and one of these skills (your choice) is always a class skill for you.
