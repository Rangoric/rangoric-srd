---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
kind: "Social trait"
summary: "You gain a +1 trait bonus on that skill, and it is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-criminal
    name: "Criminal"
    tags: [trait, trait-type/social]
    pick-tags: [trait-skill/criminal]
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Criminal

_[[rangoric-srd/traits/Character Traits#Social Traits|Social trait]]_

You spent your early life robbing and stealing to get by. Select one of the following skills: [[rangoric-srd/skills/Engineering|Engineering]], [[rangoric-srd/skills/Intimidation|Intimidation]], or [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
