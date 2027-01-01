---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You gain a +1 trait bonus on that skill, and it is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-savanna-child
    name: "Savanna Child"
    tags: [trait, trait-type/regional]
    pick-tags: [trait-skill/savanna-child]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-plains
        count: 1
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
      - on: pick
        type: flavor-class-skill # a Flavor skill is always a class skill, so granting one is +2
        magnitude: 2
---

# Savanna Child

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You were born and raised among rolling plains or savannas. You spent much of your youth exploring these vast reaches and know many of the savanna's secrets. Pick one of the following skills: [[rangoric-srd/skills/Animal Handling|Animal Handling]] or [[rangoric-srd/skills/Nature|Nature]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
