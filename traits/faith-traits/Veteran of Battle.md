---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "You gain a +1 trait bonus on Initiative checks, and if you are able to act during a surprise round, you may draw a weapon (but not a potion or magic item) as a free action during that round."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-veteran-of-battle
    name: "Veteran of Battle"
    tags: [trait, trait-type/religion]
    prerequisites:
      - query: query-patron-deity
        count: 1
    on: Initiative
    type: trait
    magnitude: 1
---

# Veteran of Battle

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

You have fought in several battles, and each time felt the presence of your god guiding your sword-arm, making you ready to act at a moment’s notice. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on Initiative checks, and if you are able to act during a [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Surprise|surprise round]], you may draw a weapon (but not a potion or magic item) as a free action during that round.
