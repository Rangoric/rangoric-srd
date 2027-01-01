---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You gain a +1 trait bonus on damage dealt with a dagger and a +1 trait bonus on Athletics checks to swim. Athletics is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-river-rat
    name: "River Rat"
    tags: [trait, trait-type/regional]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-water
        count: 1
    on: Athletics to swim
    type: trait
    magnitude: 1
    decks:
      - id: trait-river-rat-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics]
---

# River Rat

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

You learned to swim right after you learned to walk. As a youth, a gang of river pirates put you to work swimming in nighttime rivers and canals with a dagger in your teeth so you could sever the anchor ropes of merchant vessels. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on damage dealt with a dagger and a +1 trait bonus on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim. Athletics is always a class skill for you.
