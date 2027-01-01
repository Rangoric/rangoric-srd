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
  - id: trait-vagabond-child
    name: "Vagabond Child"
    tags: [trait, trait-type/regional]
    pick-tags: [trait-skill/vagabond-child]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-urban
        count: 1
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Vagabond Child

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You grew up among the outcasts and outlaws of your society, learning to forage and survive in an urban environment. Select one of the following skills: [[rangoric-srd/skills/Engineering|Engineering]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], or [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
