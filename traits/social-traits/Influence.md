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
  - id: trait-influence
    name: "Influence"
    tags: [trait, trait-type/social]
    pick-tags: [trait-skill/influence]
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Influence

_[[rangoric-srd/traits/Character Traits#Social Traits|Social trait]]_

Your position in society grants you special insight into others, and special consideration or outright awe from others. Choose one of the following skills: [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Intimidation|Intimidation]], or [[rangoric-srd/skills/Sense Motive|Sense Motive]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
