---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
kind: "Social trait"
summary: "You gain a +1 trait bonus on all Society checks and Persuasion checks. One of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-friend-in-every-town
    name: "Friend in Every Town"
    tags: [trait, trait-type/social]
    pick-tags: [trait-skill/friend-in-every-town]
    effects:
      - on: Society
        type: trait
        magnitude: 1
      - on: Persuasion
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Friend in Every Town

_[[rangoric-srd/traits/Character Traits#Social Traits|Social trait]]_

You have no problem making friends and learning information from them wherever you go. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on all [[rangoric-srd/skills/Society|Society]] checks and [[rangoric-srd/skills/Persuasion|Persuasion]] checks. One of these skills (your choice) is always a class skill for you.
